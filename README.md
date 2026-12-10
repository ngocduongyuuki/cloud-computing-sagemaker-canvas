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
| [docs/08-WORKLOG_TEMPLATE.md](docs/08-WORKLOG_TEMPLATE.md) | Mẫu worklog hằng tuần (theo Phụ lục A của GVHD) |
| [docs/09-BAO_CAO_TUAN_TEMPLATE.md](docs/09-BAO_CAO_TUAN_TEMPLATE.md) | Mẫu nội dung báo cáo tuần nộp trên hệ thống |
| [docs/10-AI_USAGE_DECLARATION.md](docs/10-AI_USAGE_DECLARATION.md) | Khai báo dùng AI (theo Phụ lục B của GVHD) |
| [docs/07-KIEN_THUC_NEN.md](docs/07-KIEN_THUC_NEN.md) | Giải thích khái niệm để chuẩn bị vấn đáp |
| [scripts/README.md](scripts/README.md) | Hướng dẫn chạy script tách tập train/test |
| [infra/README.md](infra/README.md) | Hướng dẫn template CloudFormation tạo S3 bucket |

## 4. Trạng thái

Tuần 1 (đang hoàn thiện): đã kiểm tra Default VPC (`us-east-1`), tạo SageMaker Domain `myDomain` và user profile bằng `LabRole` (`InService`), mở được SageMaker Canvas, và đã xử lý log out (gặp lỗi 502 Bad Gateway, đã vào User profile xoá thủ công app Canvas và End Lab). Phần S3 / dataset / tag đã soạn template/script/kế hoạch (`infra/s3-bucket.yaml`, `scripts/split_dataset.py`, `docs/05-TAG_PLAN.md`), chưa xác nhận triển khai trên AWS. Chưa có kết quả build hay số liệu mô hình nào.

Repo dùng dữ liệu công khai/giả lập, không chứa credentials. Bằng chứng gốc (có Account ID, Region, thời gian) lưu riêng để nộp; xem [docs/02-AWS_LAB_RULES.md](docs/02-AWS_LAB_RULES.md).
