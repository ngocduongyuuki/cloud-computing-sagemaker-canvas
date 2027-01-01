# Báo cáo tổng kết đồ án: Building a No-Code ML Model with SageMaker Canvas (`W4-04`)

> **Ghi chú:** Đây là bản tổng hợp đầy đủ các phần theo đúng cấu trúc gợi ý của GVHD trong [`docs/01-RUBRIC_SELF_CHECK.md`](../01-RUBRIC_SELF_CHECK.md) để nhóm rà soát, xuất PDF/DOCX (15–30 trang khi chèn đầy đủ hình ảnh minh chứng) và nộp gói cuối.

---

## 1. Giới thiệu

- **Đề tài:** Building a No-Code ML Model with SageMaker Canvas.
- **Nhóm thực hiện:** Dương Thị Như Ngọc (`24110038` — Nhóm trưởng, Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Thành viên, Vai trò B).
- **GVHD:** Huỳnh Xuân Phụng.
- **Mục tiêu:** Thực hành xây dựng mô hình Machine Learning không cần viết mã (No-Code AutoML) bằng **Amazon SageMaker Canvas** cho bài toán phân loại nhị phân dự đoán khách hàng rời bỏ dịch vụ viễn thông (**Telco Customer Churn**), sau đó đối chiếu khách quan với mô hình tự viết trong **SageMaker Studio Notebook** (`LogisticRegression`, `XGBoost`, `RandomForest`) về độ chính xác, thời gian triển khai, công sức, bảo mật, giám sát và chi phí trên môi trường **AWS Academy Learner Lab** (`us-east-1`).
- **Bộ dữ liệu:** `WA_Fn-UseC_-Telco-Customer-Churn.csv` (`7,043` dòng × `21` cột, cột mục tiêu `Churn`: `No` `73.46%` / `Yes` `26.54%`), tách stratified 80/20 bằng `scripts/split_dataset.py` với `seed = 42`:
  - `train.csv`: `5,634` dòng × `21` cột.
  - `test.csv`: `1,409` dòng × `21` cột.
  - `test_features.csv`: `1,409` dòng × `20` cột (bỏ cột `Churn` phục vụ Batch prediction).

---

## 2. Kiến trúc hệ thống & lựa chọn dịch vụ

### 2.1. Luồng kiến trúc triển khai thực tế

```mermaid
flowchart LR
  D["Dataset CSV<br/>train.csv (5,634) + test.csv (1,409)"] --> S3[("Amazon S3 (us-east-1)<br/>Block Public Access, SSE-S3 AES256<br/>Tag: Project, Owner")]
  VPC["Default VPC (us-east-1)<br/>Public internet access + LabRole"] --> DOM["SageMaker Domain + User Profile"]
  DOM --> CV["SageMaker Canvas<br/>Import train.csv -> Quick build (540s)<br/>Batch prediction (test_features.csv)"]
  DOM --> ST["SageMaker Studio (ml.t3.medium)<br/>custom_model_comparison.ipynb<br/>LogReg / XGBoost / RandomForest"]
  S3 --> CV
  S3 --> ST
  CV --> CMP["Đối chiếu kết quả & Feature Importance"]
  ST --> CMP
  CFN["CloudFormation (infra/s3-bucket.yaml)<br/>Kiểm chứng CREATE_COMPLETE -> DELETE_COMPLETE"] -.-> S3
  CW["CloudWatch / Observability<br/>(Ghi nhận giới hạn 403 trên Learner Lab)"] -.-> CV
  CE["VocLabs Budget ($21.3/$50)<br/>& Cost Explorer ($0.00)"] -.-> CMP
```

### 2.2. Lý do chọn dịch vụ và giới hạn Learner Lab

Chi tiết bảng 8 dịch vụ (Amazon S3, IAM `LabRole`, VPC mặc định, SageMaker Domain & User Profile, SageMaker Canvas, SageMaker Studio, CloudWatch, Cost Explorer & Tag) được trình bày đầy đủ tại [`docs/06-DICH_VU_VA_LY_DO.md`](../06-DICH_VU_VA_LY_DO.md). Điểm chốt quan trọng trong Learner Lab:
- Bắt buộc chạy ở `us-east-1` (ưu tiên) và dùng `LabRole` có sẵn, không tạo IAM user/role mới.
- Phải cấu hình Domain ở chế độ **`Public internet access`** trên Default VPC (vì chế độ `VPC only` không có NAT Gateway/VPC Endpoint gây lỗi `502 Bad Gateway` khi mở Canvas và chặn truy cập S3/GitHub từ Studio).

---

## 3. Quá trình triển khai trên AWS & Tự động hoá (IaC)

1. **Chuẩn bị & tách dữ liệu (`W1-04`):** Chạy `scripts/split_dataset.py` (`seed = 42`), xuất `data/train.csv`, `data/test.csv`, `data/test_features.csv` và `data/split_report.json`. Phát hiện `11` dòng chứa chuỗi khoảng trắng `" "` ở `TotalCharges` (`8` dòng ở `train.csv`, `3` dòng ở `test.csv`).
2. **Lưu trữ S3 (`W1-07`):** Tạo bucket ở `us-east-1` (`sagemaker-canvas-telco-24110065` cho `24110065` và `sagemaker-canvas-24110038-w2` cho `24110038`) với đủ 4 cờ Block Public Access, SSE-S3 `AES256`, tag `Project=sagemaker-canvas-ml` và `Owner`.
3. **Tự động hoá IaC (`W3-05`):** Xây dựng template CloudFormation [`infra/s3-bucket.yaml`](../../infra/s3-bucket.yaml) và script [`scripts/w1_07_setup_s3.ps1`](../../scripts/w1_07_setup_s3.ps1). Đã triển khai kiểm chứng thành công stack `sagemaker-canvas-s3-w3-24110065` (`CREATE_COMPLETE`) trên AWS Console `us-east-1` và xoá sạch (`DELETE_COMPLETE`).
4. **SageMaker Canvas (`W2-01` → `W2-05`):**
   - Import `train.csv` (`telco_train_1812`), chọn mục tiêu `Churn` (`Yes` là positive class).
   - **Quick build** (`Model_20261218_062850 Version 1`): chạy `9–10 phút` (`540s` billable), đạt `Accuracy = 75.067%`, `F1 = 0.631`, `Precision = 51.948%`, `Recall = 80.268%`, `AUC-ROC = 0.838` trên validation nội bộ (`1,127` dòng).
   - **Standard build** (`Version 2`): khởi tạo lúc `13:48` ngày `18/12/2026` (dự kiến 2–4 giờ) nhưng không kịp hoàn tất trước khi End Lab lúc `13:54`.
   - **Batch prediction:** chạy xong job `batchInfer-...-1797576384` trên `1,409` dòng `test_features.csv`.
5. **SageMaker Studio Notebook (`W2-06` → `W2-07`):** Chạy [`notebooks/custom_model_comparison.ipynb`](../../notebooks/custom_model_comparison.ipynb) trên `ml.t3.medium`, đọc trực tiếp từ S3, loại `customerID`, ép số `TotalCharges` (`errors="coerce"`), mã hoá `Churn` (`0/1`) và đánh giá trên `test.csv` (`1,409` dòng):
   - `LogisticRegression`: `Accuracy = 80.55%`, `F1 = 0.604`, `AUC-ROC = 0.8419` (`0.1s`).
   - `XGBoost`: `Accuracy = 78.64%`, `F1 = 0.5657`, `AUC-ROC = 0.831` (`0.335s`).
   - `RandomForest`: `Accuracy = 77.57%`, `F1 = 0.5241`, `AUC-ROC = 0.8186` (`1.253s`).

---

## 4. Bảo mật & Tuân thủ quy định Lab (`W3-03`)

- **S3 Security:** Bật đủ 4 cờ Block Public Access (`Block all public access: On`), `Object Ownership: Bucket owner enforced` (tắt ACL), bật mã hoá mặc định SSE-S3 (`AES256`), không có bucket policy mở public.
- **IAM & Least Privilege:** Tuân thủ tuyệt đối việc dùng `LabRole` (`arn:aws:iam::682864848789:role/LabRole`), không tạo IAM user/role mới. **Điểm yếu ghi nhận:** `LabRole` là role dùng chung quyền rộng của AWS Academy (kèm policy quản lý EKS/ECR/SSM và `VocLabPolicy1`), không thể tách role least-privilege riêng cho từng tác vụ; do đó kiểm soát bảo mật dữ liệu phải đặt trọng tâm ở mức bucket S3 và mạng.
- **Quản lý bí mật & Repo:** Đã rà soát toàn bộ repo, không chứa Access Key, Secret Key, Session Token hay `.pem/.ppk`. Các ảnh từ Tuần 2 trở đi lưu nguyên bản không cắt/sửa theo đúng rubric.

---

## 5. Kiểm thử, Giám sát & Phân tích kết quả (`W3-01`, `W3-02`, `W3-04`, `W4-01`)

- **Kiểm thử TC01–TC12:** Đạt `11/12` PASS hoàn toàn (bao gồm `TC12` Cleanup cuối cùng đã hoàn tất trên tài khoản `24110065`), `1` PARTIAL do giới hạn thời gian phiên Lab 4 giờ (`TC05` Standard build trên `24110065`; đã chạy hoàn tất `1.096,1 s` trên `24110038`). Chi tiết tại [`w4-test-matrix-and-cost.md`](w4-test-matrix-and-cost.md).
- **Giám sát CloudWatch (`W3-04`):** Training job Quick build do Canvas tạo mặc định tắt `SageMaker metrics time series` / detailed observability; khi mở `Log Groups` trên CloudWatch Console trong Learner Lab gặp lỗi `403` (giới hạn quyền truy cập tài nguyên giám sát).
- **So sánh & Đặc trưng quan trọng (`W3-01`, `W3-02`):**
  - Top 4 đặc trưng ảnh hưởng mạnh nhất theo Canvas: `Contract` (`26.861%`), `tenure` (`14.145%`), `InternetService` (`8.84%`), `PaymentMethod` (`7.2%`), tương đồng với các hệ số `|coef_|` lớn nhất trong `LogisticRegression`.
  - Canvas Quick build ưu tiên **Recall (`80.268%`)** (ít bỏ sót khách hàng churn) nhưng Precision thấp hơn (`51.948%`), phù hợp bài toán giữ chân khách hàng; `LogisticRegression` trong Studio đạt **Accuracy (`80.55%`)** và **AUC-ROC (`0.8419`)** cao nhất với thời gian train `0.1s`.

---

## 6. Chi phí & Dọn dẹp (`W4-02`, `W4-03`)

- **Tổng chi phí ghi nhận trên VocLabs (`24110065`):** **`$21.3` / `$50`** tại thời điểm `01/01/2027 13:26 (+07:00)` (còn lại `$28.7`).
- **Đối chiếu Cost Explorer:** Cost Explorer tháng `12/2026` hiển thị `$0.00` và không cho phép kích hoạt `Cost Allocation Tags`; do đó VocLabs là kênh theo dõi ngân sách chính xác nhất trong Learner Lab.
- **Dọn dẹp:** Sau mỗi phiên đều Log out Canvas (`No apps`), dừng JupyterLab space (`Stopped`), xoá stack thử nghiệm CloudFormation (`DELETE_COMPLETE`). Domain `myDomain` và S3 bucket `sagemaker-canvas-telco-24110065` được dọn sạch hoàn toàn sau khi hoàn tất quay video demo (`W4-05`).

---

## 7. Vấn đề gặp phải & Bài học kinh nghiệm

1. **Lỗi `502 Bad Gateway` do `VPC only`:** Khi tạo Domain ở chế độ `VPC only` trên Default VPC không có NAT Gateway, Canvas và Studio không kết nối được ra ngoài → chuyển sang `Public internet access` giải quyết triệt để.
2. **Dữ liệu bẩn `TotalCharges = " "` và nhãn chuỗi ở `XGBoost`:** `11` dòng khoảng trắng khiến `TotalCharges` bị hiểu thành chuỗi; nhãn `"No"/"Yes"` gây `ValueError` ở `XGBoost` → xử lý bằng `pd.to_numeric(..., errors="coerce")`, `SimpleImputer(median)` fit trên `train.csv` và ánh xạ nhãn `0/1`.
3. **Standard build (2–4 giờ) vs phiên Lab 4 giờ:** Cần khởi tạo Standard build ngay đầu phiên Lab thay vì cuối phiên.
4. **Lỗi UTF-8 trên Windows AWS CLI khi validate YAML:** Comment tiếng Việt ở dòng 1 của `infra/s3-bucket.yaml` gây lỗi mã hoá trên Windows CLI → kiểm chứng thành công qua `boto3` và triển khai trực tiếp trên CloudFormation Console.

---

## 8. Đóng góp thành viên & Khai báo sử dụng AI

- **Worklog 4 tuần:** [`week-01.md`](../../week-01.md), [`week-02.md`](../../week-02.md), [`week-03.md`](../../week-03.md), [`week-04.md`](../../week-04.md).
- **Khai báo sử dụng AI:** [`docs/10-AI_USAGE_DECLARATION.md`](../10-AI_USAGE_DECLARATION.md).

---

## 9. Tài liệu tham khảo

1. AWS Documentation — *Amazon SageMaker Canvas Developer Guide & FAQs*: https://aws.amazon.com/sagemaker/canvas/faqs/
2. AWS Documentation — *Activating user-defined cost allocation tags*: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/activating-tags.html
3. Kaggle / IBM Sample Dataset — *Telco Customer Churn (`WA_Fn-UseC_-Telco-Customer-Churn.csv`)*.
