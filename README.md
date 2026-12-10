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

> Giải thích chi tiết từng khái niệm xem [docs/KIEN_THUC_NEN.md](docs/KIEN_THUC_NEN.md).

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

![Kiến trúc v1](docs/diagrams/architecture-v1.png)

Điểm thiết kế quan trọng: tách sẵn `test.csv` trước khi đưa vào Canvas, để Canvas và notebook được chấm trên cùng một tập kiểm tra thì so sánh mới công bằng.

## 3. Tài liệu trong repo

| File | Mục đích |
|---|---|
| [docs/PROJECT_REQUIREMENTS.md](docs/PROJECT_REQUIREMENTS.md) | Yêu cầu đề bài và checklist nghiệm thu |
| [docs/RUBRIC_SELF_CHECK.md](docs/RUBRIC_SELF_CHECK.md) | Tóm tắt rubric 100 điểm, gói nộp, vấn đáp, checklist trước khi nộp |
| [docs/AWS_LAB_RULES.md](docs/AWS_LAB_RULES.md) | Giới hạn Learner Lab, chi phí, bảo mật, cleanup |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Kế hoạch 4 tuần theo mốc báo cáo |
| [docs/TASK_BREAKDOWN.md](docs/TASK_BREAKDOWN.md) | Danh sách task, phân công, test matrix |
| [docs/TAG_PLAN.md](docs/TAG_PLAN.md) | Kế hoạch gắn tag Project và Owner cho tài nguyên AWS |
| [docs/WORKLOG_TEMPLATE.md](docs/WORKLOG_TEMPLATE.md) | Mẫu worklog hằng tuần (theo Phụ lục A của GVHD) |
| [docs/BAO_CAO_TUAN_TEMPLATE.md](docs/BAO_CAO_TUAN_TEMPLATE.md) | Mẫu nội dung báo cáo tuần nộp trên hệ thống |
| [docs/AI_USAGE_DECLARATION.md](docs/AI_USAGE_DECLARATION.md) | Khai báo dùng AI (theo Phụ lục B của GVHD) |
| [docs/KIEN_THUC_NEN.md](docs/KIEN_THUC_NEN.md) | Giải thích khái niệm để chuẩn bị vấn đáp |
| [scripts/README.md](scripts/README.md) | Hướng dẫn chạy script tách tập train/test |
| [infra/README.md](infra/README.md) | Hướng dẫn template CloudFormation tạo S3 bucket |

## 4. Trạng thái

Đang chuẩn bị. Chưa triển khai AWS, chưa có kết quả build hay số liệu nào. Mọi tham số kỹ thuật trong tài liệu là đề xuất, sẽ xác nhận trong tuần 1.

Repo dùng dữ liệu công khai/giả lập, không chứa credentials. Bằng chứng gốc (có Account ID, Region, thời gian) lưu riêng để nộp; xem [docs/AWS_LAB_RULES.md](docs/AWS_LAB_RULES.md).
