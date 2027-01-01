# Building a No-Code ML Model with SageMaker Canvas

Đồ án môn Cloud Computing, đợt 2, HK1 2026–2027 · Nhóm AI/ML

| Mục | Nội dung |
|---|---|
| Đề tài | Building a No-Code ML Model with SageMaker Canvas |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm trưởng | Dương Thị Như Ngọc — 24110038 |
| Thành viên | Nguyễn Thị Thuý Vân — 24110065 |
| Thời gian | 4 tuần, bắt đầu 04/12/2026; hạn báo cáo tuần: 11/12, 18/12, 25/12, 01/01 (15:00); hội đồng 12/01/2027 |
| Khối lượng | Mỗi sinh viên 8 giờ mỗi tuần theo kế hoạch (tối thiểu theo đề) |
| Region | `us-east-1` (ưu tiên) hoặc `us-west-2` |
| Số đề tài | _(điền theo danh sách đề tài; dùng để đặt tên thư mục nộp `P<Số>_24110038_24110065`)_ |
| Tag bắt buộc | `Project = sagemaker-canvas-ml`, `Owner = <mã sinh viên>` |

## 1. Đề tài này làm gì (giải thích ngắn)

Chúng ta thực hành AutoML bằng Amazon SageMaker Canvas, một công cụ cho phép xây dựng mô hình máy học bằng giao diện, không cần viết code, trên một bài toán phân loại (ví dụ: dự đoán sinh viên bỏ học, hoặc khách hàng rời bỏ dịch vụ).

Sau đó so sánh mô hình do Canvas tạo ra với một mô hình tự viết trong notebook (SageMaker Studio), để rút ra nhận xét: Canvas tiện ở đâu, kết quả khác gì, tốn bao nhiêu thời gian và chi phí.

Sản phẩm dự kiến theo đề:

1. SageMaker Domain + user profile (dùng `LabRole`).
2. Dataset lưu trên S3.
3. Mô hình Quick build và Standard build.
4. Phân tích feature importance (đặc trưng nào ảnh hưởng nhiều nhất đến dự đoán).
5. So sánh với mô hình tự viết trong notebook.

> Giải thích chi tiết từng khái niệm xem [docs/07-KIEN_THUC_NEN.md](docs/07-KIEN_THUC_NEN.md).

## 2. Kiến trúc đề xuất

```mermaid
flowchart LR
  D["Dataset CSV<br/>train.csv + test.csv"] --> S3[("S3 bucket<br/>có tag, mã hoá, chặn public")]
  S3 --> CV["SageMaker Canvas<br/>Domain + user profile (LabRole)"]
  CV --> QB["Quick build"]
  CV --> SB["Standard build"]
  QB --> M["Chỉ số + Feature importance"]
  SB --> M
  CV --> BP["Batch prediction<br/>trên test.csv"]
  S3 --> ST["SageMaker Studio<br/>notebook: model tự viết"]
  ST --> NP["Dự đoán trên test.csv"]
  BP --> CMP["So sánh Canvas vs Notebook<br/>cùng test set, cùng chỉ số"]
  NP --> CMP
  CMP --> R["Báo cáo + video demo"]
```


Điểm thiết kế quan trọng: tách sẵn `test.csv` trước khi đưa vào Canvas, để Canvas và notebook được chấm trên cùng một tập kiểm tra thì so sánh mới công bằng.

## 2b. Dataset đang sử dụng (đã tách cục bộ)

- **Nguồn dữ liệu:** `raw/WA_Fn-UseC_-Telco-Customer-Churn.csv` (Telco Customer Churn, 7.043 dòng × 21 cột).
- **Bài toán & cột mục tiêu:** Phân loại nhị phân trên cột `Churn` (`No`: 73,46% / `Yes`: 26,54%).
- **Cách tách (`scripts/split_dataset.py`, `seed = 42`, stratified 80/20):**
  - `data/train.csv`: 5.634 dòng × 21 cột (`No`: 4.139 / `Yes`: 1.495).
  - `data/test.csv`: 1.409 dòng × 21 cột (`No`: 1.035 / `Yes`: 374).
  - `data/test_features.csv`: 1.409 dòng × 20 cột (đã bỏ cột `Churn`, dùng khi Batch prediction yêu cầu đầu vào không nhãn).
- **Lưu ý làm sạch dữ liệu:** Cột `TotalCharges` có 11 dòng chứa chuỗi khoảng trắng `" "` ở tập gốc (cần ép kiểu số với `errors="coerce"` trong notebook), và cột định danh `customerID` cần bỏ khi huấn luyện.

## 3. Tài liệu & Báo cáo tuần trong repo

| File | Mục đích |
|---|---|
| [week-01.md](week-01.md) | Báo cáo & worklog chung Tuần 1 (Ngọc + Vân) |
| [week-02.md](week-02.md) | Báo cáo & worklog chung Tuần 2 (Ngọc + Vân) |
| [week-03.md](week-03.md) | Báo cáo & worklog chung Tuần 3 (Ngọc + Vân) |
| [week-04.md](week-04.md) | Báo cáo & worklog chung Tuần 4 (Ngọc + Vân) |
| [docs/00-PROJECT_REQUIREMENTS.md](docs/00-PROJECT_REQUIREMENTS.md) | Yêu cầu đề bài và checklist nghiệm thu |
| [docs/01-RUBRIC_SELF_CHECK.md](docs/01-RUBRIC_SELF_CHECK.md) | Tóm tắt rubric 100 điểm, gói nộp, vấn đáp, checklist trước khi nộp |
| [docs/02-AWS_LAB_RULES.md](docs/02-AWS_LAB_RULES.md) | Giới hạn Learner Lab, chi phí, bảo mật, cleanup |
| [docs/03-ROADMAP.md](docs/03-ROADMAP.md) | Kế hoạch 4 tuần theo mốc báo cáo |
| [docs/04-TASK_BREAKDOWN.md](docs/04-TASK_BREAKDOWN.md) | Danh sách task, phân công, test matrix |
| [docs/05-TAG_PLAN.md](docs/05-TAG_PLAN.md) | Kế hoạch gắn tag Project và Owner cho tài nguyên AWS |
| [docs/06-DICH_VU_VA_LY_DO.md](docs/06-DICH_VU_VA_LY_DO.md) | Bảng dịch vụ AWS sử dụng, lý do chọn, giới hạn Lab và chi phí |
| [docs/07-KIEN_THUC_NEN.md](docs/07-KIEN_THUC_NEN.md) | Giải thích khái niệm để chuẩn bị vấn đáp |
| [docs/08-WORKLOG_TEMPLATE.md](docs/08-WORKLOG_TEMPLATE.md) | Mẫu worklog hằng tuần (theo Phụ lục A của GVHD) |
| [docs/09-BAO_CAO_TUAN_TEMPLATE.md](docs/09-BAO_CAO_TUAN_TEMPLATE.md) | Mẫu nội dung báo cáo tuần nộp trên hệ thống |
| [docs/10-AI_USAGE_DECLARATION.md](docs/10-AI_USAGE_DECLARATION.md) | Khai báo dùng AI (theo Phụ lục B của GVHD) |
| [docs/BAO_CAO_CUOI_KY_HCMUTE.pdf](docs/BAO_CAO_CUOI_KY_HCMUTE.pdf) | Báo cáo cuối kỳ chính thức chuẩn form HCM-UTE (23 trang) |
| [evidence/Evidence_W4/demo_aws_full_vi.mp4](evidence/Evidence_W4/demo_aws_full_vi.mp4) | Video demo thực tế trên AWS Console & SageMaker Canvas (`07:31`, `10.73 MB`) |
| [docs/notes/sagemaker-canvas-notes.md](docs/notes/sagemaker-canvas-notes.md) | Ghi chú đối chiếu tài liệu AWS về SageMaker Canvas |
| [docs/diagrams/architecture-v1.drawio](docs/diagrams/architecture-v1.drawio) | Sơ đồ kiến trúc v1 (file nguồn draw.io) |
| [docs/diagrams/architecture-v1.png](docs/diagrams/architecture-v1.png) | Ảnh sơ đồ kiến trúc v1 (cần xuất lại từ `.drawio` cho khớp bản mới) |
| [notebooks/custom_model_comparison.ipynb](notebooks/custom_model_comparison.ipynb) | Notebook mô hình tự viết trong SageMaker Studio để so sánh với Canvas |
| [evidence/README.md](evidence/README.md) | Quy ước lưu ảnh minh chứng (từ Tuần 2 lưu nguyên bản theo rubric) |
| [scripts/README.md](scripts/README.md) | Hướng dẫn chạy script tách tập train/test |
| [infra/README.md](infra/README.md) | Hướng dẫn template CloudFormation tạo S3 bucket |

## 4. Trạng thái

Nhóm đã hoàn thành đầy đủ lộ trình 4 tuần trên AWS Academy Learner Lab (`us-east-1`) cho cả hai tài khoản thành viên (`24110038` — Ngọc và `24110065` — Vân):

- **Tuần 1 & 2 (`week-01.md`, `week-02.md`):** Kiểm tra Default VPC (`us-east-1`), tạo S3 bucket bảo mật (Block Public Access, SSE-S3 `AES256`, tag `Project`/`Owner`), tách dữ liệu `WA_Fn-UseC_-Telco-Customer-Churn.csv` (`7.043` dòng, `seed = 42`), tạo SageMaker Domain (`Public internet access`, `LabRole`), chạy Canvas Quick build (`V1`) + Batch prediction (`1.409` dòng) và chạy Studio notebook `notebooks/custom_model_comparison.ipynb` (`LogisticRegression`, `XGBoost`, `RandomForest`).
- **Tuần 3 (`week-03.md`):** Đối chiếu Canvas vs Studio notebook, phân tích Feature Importance, kiểm tra CloudWatch & Cost Explorer, kiểm chứng template CloudFormation `infra/s3-bucket.yaml` (`CREATE_COMPLETE` → `DELETE_COMPLETE`), lưu biểu đồ và ảnh minh chứng tại `evidence/Evidence_W3/`.
- **Tuần 4 (`week-04.md`):** Hoàn tất Standard build (`V2`, `18m 16s`, `AUC-ROC = 0.8431` trên `1.409` dòng `test.csv`), tổng hợp ma trận kiểm thử `TC01–TC12` và báo cáo chi phí (`docs/notes/w4-test-matrix-and-cost.md`), hoàn thiện bản nháp báo cáo cuối (`docs/notes/w4-final-report-draft.md`), quay video demo (`W4-05`), và thực hiện cleanup cuối (`W4-03`, xoá S3 bucket & SageMaker Domain trên `24110065`, `End Lab`).

Repo dùng dữ liệu công khai, không chứa credentials. Ảnh minh chứng từ Tuần 2 trở đi lưu nguyên bản không che/không cắt để thấy rõ Account ID, Region, ngày giờ theo rubric; xem [evidence/README.md](evidence/README.md) và [docs/02-AWS_LAB_RULES.md](docs/02-AWS_LAB_RULES.md).
