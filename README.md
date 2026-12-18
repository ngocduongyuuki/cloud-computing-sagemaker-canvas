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
| [week-02.md](week-02.md) | Báo cáo & worklog chung Tuần 2 (chờ điền) |
| [week-03.md](week-03.md) | Báo cáo & worklog chung Tuần 3 (chờ điền) |
| [week-04.md](week-04.md) | Báo cáo & worklog chung Tuần 4 (chờ điền) |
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
| [docs/notes/sagemaker-canvas-notes.md](docs/notes/sagemaker-canvas-notes.md) | Ghi chú đối chiếu tài liệu AWS về SageMaker Canvas |
| [docs/diagrams/architecture-v1.drawio](docs/diagrams/architecture-v1.drawio) | Sơ đồ kiến trúc v1 (file nguồn draw.io) |
| [docs/diagrams/architecture-v1.png](docs/diagrams/architecture-v1.png) | Ảnh sơ đồ kiến trúc v1 (cần xuất lại từ `.drawio` cho khớp bản mới) |
| [notebooks/custom_model_comparison.ipynb](notebooks/custom_model_comparison.ipynb) | Notebook mô hình tự viết trong SageMaker Studio để so sánh với Canvas |
| [evidence/README.md](evidence/README.md) | Quy tắc lưu ảnh minh chứng công khai đã che thông tin nhạy cảm |
| [scripts/README.md](scripts/README.md) | Hướng dẫn chạy script tách tập train/test |
| [infra/README.md](infra/README.md) | Hướng dẫn template CloudFormation tạo S3 bucket |

## 4. Trạng thái

Tuần 1 đã kiểm tra Default VPC (`us-east-1`), tạo SageMaker Domain `myDomain` và user profile bằng `LabRole` (`InService`) trên tài khoản thành viên `24110065`, mở được SageMaker Canvas, và đã xử lý log out (gặp lỗi 502 Bad Gateway, đã vào User profile xoá thủ công app Canvas và End Lab). Ở local đã thêm dataset `raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`, chạy `scripts/split_dataset.py` tách sẵn `train.csv`, `test.csv`, `test_features.csv` (seed `42`), và chạy kiểm thử pipeline `LOCAL DRY-RUN` (chưa chạy trên AWS). Trên AWS (`us-east-1`, tài khoản `24110038`) đã hoàn tất `W1-07`: tạo S3 bucket `sagemaker-canvas-24110038-w2` (đủ 4 cờ Block Public Access, SSE-S3 `AES256`, tag `Project`/`Owner`), upload 3 file CSV vào prefix `data/` ngày 17/12/2026, đồng thời đã kiểm tra hạ tầng qua AWS CLI (`evidence/Evidence_W2/02-w1-07-s3-cli-audit.txt`, `03-aws-infra-check.txt`), xác nhận có quyền CloudWatch Logs & Cost Explorer, tạo sẵn SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService`) + User Profile `user-24110038` (`InService`), mở thử màn hình Home Canvas `default` và Log out sạch về trạng thái `Deleted` ([`03c-sagemaker-domain-inservice.png`](evidence/Evidence_W2/03c-sagemaker-domain-inservice.png), [`03d-canvas-home-opened.png`](evidence/Evidence_W2/03d-canvas-home-opened.png), [`03e-canvas-default-deleted.png`](evidence/Evidence_W2/03e-canvas-default-deleted.png) — không còn app chạy nền). Các bước `W2-01` → `W2-07` trên giao diện Canvas/Studio đang chờ thực hiện thủ công và quay video demo.

Repo dùng dữ liệu công khai, không chứa credentials. Ảnh minh chứng từ Tuần 2 trở đi lưu nguyên bản không che/không cắt để thấy rõ Account ID, Region, ngày giờ theo rubric; xem [evidence/README.md](evidence/README.md) và [docs/02-AWS_LAB_RULES.md](docs/02-AWS_LAB_RULES.md).
