# Tuần 4: Ma trận kiểm thử (`W4-01`), Báo cáo chi phí (`W4-02`) & Kế hoạch Cleanup (`W4-03`)

---

## 1. Ma trận kiểm thử tổng thể TC01–TC12 (`W4-01`)

> Tổng hợp kết quả thực tế từ các phiên thao tác trên AWS Learner Lab (`us-east-1`, tài khoản `24110065` — Account ID `6828-6484-8789` và tài khoản `24110038`) qua Tuần 1–4.

| ID | Kịch bản | Kết quả thực tế quan sát được | Trạng thái | Minh chứng |
|---|---|---|---|---|
| **TC01** | Tạo Domain và user profile bằng `LabRole` trên VPC mặc định | Tạo thành công Domain `myDomain` (`d-earow2pwojtj`, `InService`) và profile `default-1796884646362` (`InService`) dùng `LabRole`, không tạo IAM role mới. Lưu ý: cần chọn `Public internet access` thay vì `VPC only` để tránh lỗi `502 Bad Gateway` khi không có NAT Gateway. | **PASS** | `evidence/Evidence_W1/`, `evidence/Evidence_W2/03c-sagemaker-domain-inservice.png` |
| **TC02** | Mở Canvas từ profile, log out | Mở được Canvas; đã log out và xác nhận ở User profile `No apps` (`Deleted`). | **PASS** | `evidence/Evidence_W2/11-w2-canvas-logout-and-studio-shutdown-redacted.png` |
| **TC03** | Import `train.csv` | Import thành công `train.csv` (`5,634` dòng × `21` cột, `telco_train_1812`), cột mục tiêu `Churn` (`No`/`Yes`). | **PASS** | `evidence/Evidence_W2/04-w2-01-canvas-import-dataset-redacted.png` |
| **TC04** | Quick build | Chạy thành công (`Model_20261218_062850 v1`, `9–10 phút`, `540s` billable). Kết quả validation nội bộ (`1,127` dòng): `Accuracy = 75.067%`, `F1 = 0.631`, `Precision = 51.948%`, `Recall = 80.268%`, `AUC-ROC = 0.838`. | **PASS** | `evidence/Evidence_W2/05-w2-02-canvas-quick-build-metrics-redacted.png`, `evidence/Evidence_W3/w2-03-w3-04-sagemaker-training-job.png` |
| **TC05** | Standard build | Đã khởi tạo `Version 2` lúc `13:48` ngày `18/12/2026`, nhưng phiên Lab End lúc `13:54` (dự kiến 2–4 giờ) nên kiểm tra lại ngày `24/12` chỉ có 1 job Quick build `Completed`; Standard build không hoàn tất trong giới hạn phiên Lab 4 giờ. | **PARTIAL / GIỚI HẠN LAB** | `evidence/Evidence_W2/06-w2-03-canvas-standard-build-metrics-redacted.png`, `evidence/Evidence_W3/w2-03-w3-04-sagemaker-training-job.png` |
| **TC06** | Feature importance | Hiển thị đầy đủ Column Impact (`Contract` `26.861%`, `tenure` `14.145%`, `InternetService` `8.84%`, `PaymentMethod` `7.2%`) và Confusion Matrix (`TP=240, FN=59, FP=222, TN=606`); đã đối chiếu với `\|coef_\|` của `LogisticRegression`. | **PASS** | `evidence/Evidence_W2/07-w2-04-canvas-feature-importance-cm-redacted.png`, `evidence/Evidence_W3/w3-02-feature-importance.png` |
| **TC07** | Batch prediction trên `test.csv` | Chạy xong Batch prediction (`batchInfer-...-1797576384`) trên `test_features.csv` (`1,409` dòng). | **PASS** | `evidence/Evidence_W2/08-w2-05-canvas-batch-prediction-redacted.png` |
| **TC08** | Model notebook trên `test.csv` | Chạy `notebooks/custom_model_comparison.ipynb` trên Studio (`ml.t3.medium`), đọc S3 và chấm trên cùng `test.csv` (`1,409` dòng): `LogisticRegression` (`Acc=80.55%, F1=0.604, AUC=0.8419`), `XGBoost` (`Acc=78.64%, F1=0.5657, AUC=0.831`), `RandomForest` (`Acc=77.57%, F1=0.5241, AUC=0.8186`). | **PASS** | `evidence/Evidence_W2/09-w2-06-studio-notebook-read-s3-redacted.png`, `10-w2-07-studio-notebook-metrics-cm-redacted.png` |
| **TC09** | So sánh Canvas vs notebook | Đã lập bảng đối chiếu chỉ số, thời gian, công sức, chi phí và nêu rõ giới hạn (Quick build chấm validation nội bộ `1,127` dòng; 1 dataset `seed=42`). | **PASS** | `docs/notes/w3-comparison-and-features.md`, `evidence/Evidence_W3/w3-01-model-comparison.png` |
| **TC10** | S3 bảo mật | Bucket `sagemaker-canvas-telco-24110065` (`us-east-1`): `Block all public access: On`, `Object Ownership: Bucket owner enforced`, mã hoá SSE-S3 `AES256`, gắn tag `Project`/`Owner`. Đã kiểm chứng thêm deploy CloudFormation `infra/s3-bucket.yaml` (`CREATE_COMPLETE` → `DELETE_COMPLETE`). | **PASS** | `evidence/Evidence_W2/02-w1-07-s3-bucket-security-tags-redacted.png`, `evidence/Evidence_W3/w3-03-s3-permissions.png`, `w3-05-cloudformation-deleted.png` |
| **TC11** | Tag + Cost Explorer | Tag `Project` và `Owner` đã gắn trên S3 bucket; Training job Canvas chỉ tự gắn tag hệ thống (`CanvasModelName`, `Source=SageMakerCanvas`). Cost Explorer hiển thị `$0.00` và trang `Cost Allocation Tags` bị giới hạn trong Learner Lab; chi phí thực tế theo dõi qua VocLabs (`Used $20.9 of $50`). | **PASS (CÓ GIỚI HẠN LAB)** | `evidence/Evidence_W3/w3-06-cost-explorer.png` |
| **TC12** | Cleanup | Các app Canvas/Studio (`No apps`), stack CloudFormation thử nghiệm (`DELETE_COMPLETE`), S3 bucket `sagemaker-canvas-telco-24110065` (`Successfully deleted bucket`), SageMaker spaces, user profile & Domain `myDomain` (`Deleting`, `HomeEfsFileSystem=Delete`) đã dọn sạch và bấm `End Lab`. | **PASS** | `week-04.md`, `evidence/Evidence_W4/15-van-w4-03-s3-bucket-deleted.png`, `16-van-w4-03-domain-deleting.png` |

---

## 2. Báo cáo chi phí (`W4-02`)

### 2.1. Diễn biến chi phí thực tế trên AWS Academy VocLabs

| Thời điểm ghi nhận | Nguồn số liệu | Chi phí đã dùng / Ngân sách | Ghi chú hoạt động |
|---|---|---|---|
| `18/12/2026` (sau phiên Tuần 2) | VocLabs (`24110065`) | **`$4.6` / `$50`** | Tạo S3, Domain `Public internet access`, Canvas Quick build (`540s`), Batch prediction (`1,409` dòng), Studio `ml.t3.medium`, khởi tạo Standard build (`13:48–13:54`). |
| `24/12/2026 21:33` (`+07:00`) | VocLabs (`24110065`) | **`$18.3` / `$50`** | Phản ánh cập nhật trễ của hệ thống tính phí AWS Academy sau các phiên Tuần 2 (bao gồm phiên Canvas/Standard build trước khi End Lab). |
| `01/01/2027 13:26` (`+07:00`) | VocLabs (`24110065`) | **`$21.3` / `$50`** | Cộng dồn sau các phiên kiểm tra Tuần 4 (`01:27–01:31` & `13:03–13:28`). Còn lại **`$28.7` (`57.4%` ngân sách)**. |
| `24/12/2026 21:45` (`+07:00`) | AWS Cost Explorer (`01/12–31/12/2026`) | **`$0.00`** | Cost Explorer trong tài khoản liên kết Learner Lab hiển thị `$0.00` và không mở được `Cost Allocation Tags` (`#/tags`) để kích hoạt tag `Project`/`Owner`. |

### 2.2. Phân tích nguyên nhân & biện pháp tối ưu chi phí

1. **Nguồn tốn phí chính:** Phiên SageMaker Canvas (tính theo giờ phiên mở + chi phí training/inference AutoGluon) và SageMaker Studio (`ml.t3.medium` + EFS đi kèm Domain). S3 lưu trữ ~`1.1 MB` dữ liệu CSV có chi phí gần như không đáng kể.
2. **Độ trễ & giới hạn hiển thị:** AWS Cost Explorer trong Learner Lab không đồng bộ số liệu với bộ đếm VocLabs (`$20.9`), và không cho kích hoạt User-defined Cost Allocation Tags. Do đó trong môi trường Learner Lab, **phải theo dõi đồng thời cả Cost Explorer và bộ đếm VocLabs** để tránh vượt ngưỡng `$50`.
3. **Biện pháp tiết kiệm đã áp dụng:**
   - Luôn **Log out khỏi Canvas** và kiểm tra `No apps` trên User profile trước khi **End Lab**.
   - Tắt JupyterLab space (`Stopped`) ngay sau khi chạy xong `custom_model_comparison.ipynb`.
   - Sử dụng `ml.t3.medium` (instance nhỏ trong danh sách cho phép) và dataset `7,043` dòng (~`1.1 MB`) vừa đủ kiểm thử.
   - Xoá ngay stack CloudFormation thử nghiệm `sagemaker-canvas-s3-w3-24110065` sau khi kiểm chứng `CREATE_COMPLETE`.

---

## 3. Checklist Cleanup cuối đợt (`W4-03` — thực hiện ngay sau khi quay xong Video demo `W4-05`)

1. Mở **SageMaker AI → Domains → `myDomain` → User profile `default-1796884646362`**: xác nhận `No apps`, sau đó **Delete user profile** → **Delete domain** (và kiểm tra EFS tự xoá hoặc không còn sót).
2. Mở **S3**: tải về mọi kết quả cần giữ (nếu chưa có), **Empty** và **Delete** bucket `sagemaker-canvas-telco-24110065` (và kiểm tra 2 bucket mặc định của SageMaker nếu cần dọn).
3. Mở **CloudFormation → Stacks**: xác nhận chỉ còn stack gốc của Learner Lab (`c240753a...`).
4. Chụp ảnh màn hình xác nhận tài nguyên đã xoá vào `evidence/Evidence_W4/` và bấm **End Lab**.
