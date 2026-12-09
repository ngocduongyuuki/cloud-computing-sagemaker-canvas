# Giao việc tuần 1 cho Nguyễn Thị Thuý Vân

Hạn báo cáo tuần 1: **thứ Sáu 11/12/2026, 15:00**. Hạn nội bộ để Ngọc review: **trước tối thứ Năm 10/12**.

Vân làm các việc dưới đây và **tự commit lên repo** (lịch sử Git của cả hai được chấm). Làm xong phải **giải thích được từng phần** khi vấn đáp, kể cả phần có AI hỗ trợ (nhớ ghi vào [AI_USAGE_DECLARATION.md](AI_USAGE_DECLARATION.md)).

## Việc 1: Sơ đồ kiến trúc v1 (task W1-05)

**Công cụ:** draw.io (diagrams.net) hoặc Lucidchart, dùng **icon AWS chính thức** (trong draw.io bật thư viện *AWS Architecture 2021/AWS19*; tìm icon S3, SageMaker, CloudWatch, IAM...).

**Nội dung sơ đồ phải có** (sơ đồ nháp Mermaid trong [README.md](../README.md) chỉ là gợi ý, Vân vẽ lại bằng icon AWS):

1. Nguồn dữ liệu (dataset CSV) và bước **tách `train.csv`/`test.csv`** trên máy.
2. **S3 bucket** chứa dataset và kết quả (ghi chú: Block Public Access, mã hoá, tag).
3. **SageMaker Domain** và **user profile** (dùng **LabRole**), nằm trong region **us-east-1**.
4. **SageMaker Canvas**: import dữ liệu → **Quick build** → **Standard build** → feature importance → **batch prediction** trên `test.csv`.
5. **SageMaker Studio notebook**: đọc `train/test` từ S3, huấn luyện mô hình tự viết, dự đoán trên **cùng** `test.csv`.
6. Bước **so sánh Canvas vs notebook** (cùng test set, cùng chỉ số).
7. **CloudWatch** (log/metric) và **Cost Explorer** (chi phí theo dịch vụ/tag), đặt ở vị trí phù hợp.
8. Người dùng (sinh viên) truy cập qua Console; ghi **Git repo** là nơi lưu code/template.

**Quy tắc:**
- Mũi tên có nhãn ngắn (upload, read, build, predict...).
- Phần chưa chắc (chưa xác minh trên Lab) đánh dấu **"dự kiến"**. Sơ đồ nộp cuối phải **khớp đúng hệ thống đã triển khai** nên sẽ cập nhật ở tuần 2–4.
- **Không ghi Account ID, tên bucket thật, ARN** trong sơ đồ.
- Ghi chú một khung nhỏ "Giới hạn Lab": us-east-1, LabRole, tối đa 2 notebook/app SageMaker.

**Nộp:** lưu file nguồn `docs/diagrams/architecture-v1.drawio` **và** bản xuất `docs/diagrams/architecture-v1.png` (hoặc PDF). Commit cả hai. Xoá/sửa sơ đồ Mermaid trong README sau khi có ảnh thật nếu muốn hiển thị ảnh thay thế.

## Việc 2: Bảng "dịch vụ nào, vì sao" (hạn báo cáo tuần 1 yêu cầu)

Tạo file `docs/DICH_VU_VA_LY_DO.md` với bảng sau, **tự viết nội dung bằng lời của mình** (đây là phần vấn đáp hay hỏi):

| Dịch vụ | Dùng để làm gì trong đề tài | Vì sao chọn (so với phương án khác) | Giới hạn Lab / chi phí cần lưu ý |
|---|---|---|---|
| Amazon S3 | | | |
| SageMaker Domain + user profile | | | |
| SageMaker Canvas | | | |
| SageMaker Studio (notebook) | | | |
| IAM LabRole | | | |
| CloudWatch | | | |
| Cost Explorer / tag | | | |
| (Dịch vụ khác nếu có, ví dụ VPC) | | | |

Gợi ý cách trả lời mỗi ô: "dịch vụ này nằm ở bước nào trong sơ đồ?", "nếu không dùng thì thay bằng gì, vì sao không chọn?", "có tốn tiền theo thời gian không?". Tham khảo [KIEN_THUC_NEN.md](KIEN_THUC_NEN.md) và tài liệu AWS chính thức, rồi viết lại bằng ý của mình.

## Việc 3: Ghi chú kiến thức (task W1-02)

Viết ngắn (1–2 trang) vào `docs/notes/sagemaker-canvas-notes.md`: AutoML là gì, Domain/user profile/Canvas/Studio khác nhau thế nào, Quick build vs Standard build, các chỉ số (accuracy, precision, recall, F1, AUC). Kiểm tra lại các chỗ ghi **[XÁC MINH]** trong `KIEN_THUC_NEN.md` bằng tài liệu AWS rồi ghi nguồn.

## Việc 4: Tạo Domain + user profile (task W1-08, sau khi Ngọc và Vân cùng xong W1-06)

Theo hướng dẫn Learner Lab trong khoá học. Chụp ảnh từng bước (có Account ID, Region, giờ). **Mở Canvas thử rồi log out.** Nếu lỗi quyền: chụp ảnh lỗi, ghi BLOCKED, báo Ngọc để hỏi thầy Phụng. Ảnh gốc lưu **riêng**, bản che mới đưa vào `evidence/w1/`.

## Việc 5: Worklog tuần 1 của Vân

Tạo `docs/worklogs/week-01-24110065.md` theo [WORKLOG_TEMPLATE.md](WORKLOG_TEMPLATE.md). Ghi **giờ thật** sau mỗi buổi, kèm lỗi gặp và cách xử lý. Mỗi tuần cần ≥ 8 giờ.

## Checklist Vân

- [ ] Nhận lời mời repo, clone về máy
- [ ] Việc 1: sơ đồ (.drawio + .png) đã commit
- [ ] Việc 2: bảng dịch vụ đã commit
- [ ] Việc 3: ghi chú kiến thức đã commit
- [ ] Việc 4: Domain + profile (hoặc BLOCKED có ảnh lỗi)
- [ ] Việc 5: worklog tuần 1
- [ ] Khai báo AI nếu dùng AI
- [ ] Đọc `RUBRIC_SELF_CHECK.md` và `TASK_BREAKDOWN.md`

## Ngọc làm song song (để Vân không bị thiếu)

- W1-06 (Start Lab, ảnh có Account ID/Region/giờ), W1-03 (ghi chú S3/LabRole/tag + kế hoạch tag), W1-04 (dataset), W1-07 (S3 bucket + upload), hỏi thầy **số đề tài**, nộp báo cáo tuần 1 trên hệ thống.
