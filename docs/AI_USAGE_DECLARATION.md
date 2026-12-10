# AI Usage Declaration (theo Phụ lục B của GVHD)

Khai báo **mọi lần dùng AI đáng kể**. Nếu không dùng AI thì ghi "No AI used". Cập nhật mỗi tuần, không để dồn cuối kỳ.

| Phần công việc | Công cụ AI | Bạn hỏi / dùng AI để làm gì | Bạn kiểm tra và điều chỉnh kết quả thế nào |
|---|---|---|---|
| Bộ tài liệu khung của repo (README, docs/*) | Claude (claude.ai) | Soạn bản nháp cấu trúc repo, roadmap, task breakdown, worklog template dựa trên đề tài và rubric | _(điền: đã đọc lại từng file, sửa gì, phần nào đổi khác nháp, có giải thích được không)_ |
| Bảng dịch vụ (docs/DICH_VU_VA_LY_DO.md) | Claude (claude.ai) | Soạn bản nháp bảng 8 dịch vụ với 5 cột | Đọc lại từng ô, tự viết lại bằng lời của mình, thêm phần "thay bằng gì", sửa lỗi trình bày, giữ các mục [XÁC MINH] vì chưa kiểm tra trên Lab |
| Sơ đồ kiến trúc v1 | Claude (claude.ai) | Soạn bản nháp sơ đồ (.drawio và .png) theo yêu cầu của việc 1, gồm các khối S3, Domain, Canvas, Studio, CloudWatch, Cost Explorer, VPC | Mở file trong draw.io, kiểm tra và thay icon AWS, xuất lại PNG, kiểm tra mũi tên và nhãn, giải thích được từng khối và từng mũi tên |
| Khung worklog (docs/worklogs/) | Claude (claude.ai) | Tạo khung worklog và checklist các bước W1-06, W1-07, W1-08 | Tự điền giờ, minh chứng, lỗi gặp; tự thao tác trên AWS Console, không dùng AI để chạy lệnh AWS |
| Ghi chú kiến thức & xử lý lỗi Lab (W1-02, W1-06, W1-08) | Gemini | Tóm tắt cấu trúc ghi chú kiến thức SageMaker Canvas; hỗ trợ hướng xử lý lỗi 502 Bad Gateway khi log out Canvas và quy cách che ảnh bằng chứng | Tự đối chiếu từng con số (số dòng, số cột, ngưỡng 5 GB/30 GB) với tài liệu AWS `canvas-build-model.html`; tự vào User profile xóa thủ công app Canvas và che Account ID trên ảnh trước khi đưa vào repo |

## Đóng góp của từng thành viên

| Sinh viên | Trách nhiệm chính | Tổng giờ (4 tuần) | Chữ ký |
|---|---|---:|---|
| Student 1: Dương Thị Như Ngọc — 24110038 | | | |
| Student 2: Nguyễn Thị Thuý Vân — 24110065 | | | |

We declare that this project is our own work, carried out in our AWS Learner Lab account, and that all AI assistance and external sources are acknowledged above.
