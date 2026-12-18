# AI Usage Declaration (theo Phụ lục B của GVHD)

Khai báo **mọi lần dùng AI đáng kể**. Nếu không dùng AI thì ghi "No AI used". Cập nhật mỗi tuần, không để dồn cuối kỳ.

| Thành viên | Phần công việc | Công cụ AI | Phiên bản/model | Prompt đã dùng | Nội dung AI tạo | Phần sinh viên kiểm tra và sửa |
|---|---|---|---|---|---|---|
| Dương Thị Như Ngọc (24110038) | Bộ tài liệu khung của repo (README, docs/*) | Claude (claude.ai) | Claude Sonnet 5.5 | Yêu cầu khởi tạo các file tài liệu khung ban đầu | Soạn bản nháp cấu trúc repo, roadmap, task breakdown, worklog template dựa trên đề tài và rubric | Đã đọc lại, xoá file nháp thừa (`AGENTS.md`, `docs/GIAO_VIEC_VAN_TUAN_1.md`), cập nhật quy tắc Lab, kiến thức nền, roadmap, task breakdown và hướng dẫn khai báo AI (commits `5a5cbc1`, `ae0740d`, `31d8ed5`, `e2a79c7`, `a8f0bb7`, `810238c`, `ce21d81`). |
| Dương Thị Như Ngọc (24110038) | Kế hoạch tag (`docs/05-TAG_PLAN.md`), template S3 (`infra/s3-bucket.yaml`), script tách dữ liệu (`scripts/split_dataset.py`) | Claude (claude.ai) | Claude Sonnet 5.5 | Yêu cầu soạn kế hoạch gắn tag, template CloudFormation S3 và script tách train/test | Soạn bản nháp kế hoạch gắn tag Project/Owner, template S3 bucket và script tách CSV | Đã rà soát và đưa vào repo ở commit `ce21d81` (chờ triển khai và kiểm tra thực tế trên Lab ở tuần sau). |
| Nguyễn Thị Thuý Vân (24110065) | Bảng dịch vụ (`docs/06-DICH_VU_VA_LY_DO.md`) | Claude (claude.ai) | `<điền: phiên bản/model Claude>` | Yêu cầu soạn bản nháp bảng 8 dịch vụ AWS với 5 cột cho đồ án SageMaker Canvas (`<điền: prompt gốc nếu còn lưu>`) | Soạn bản nháp bảng 8 dịch vụ với 5 cột | Đọc lại từng ô, tự viết lại bằng lời của mình, thêm phần "thay bằng gì", sửa lỗi trình bày, giữ các mục [XÁC MINH] vì chưa kiểm tra trên Lab |
| Nguyễn Thị Thuý Vân (24110065) | Sơ đồ kiến trúc v1 | Claude (claude.ai) | `<điền: phiên bản/model Claude>` | Yêu cầu tạo bản nháp sơ đồ kiến trúc v1 (`.drawio`) gồm S3, Domain, Canvas, Studio, CloudWatch, Cost Explorer, VPC (`<điền: prompt gốc nếu còn lưu>`) | Soạn bản nháp sơ đồ (.drawio và .png) theo yêu cầu của việc 1, gồm các khối S3, Domain, Canvas, Studio, CloudWatch, Cost Explorer, VPC | Mở file trong draw.io, kiểm tra và thay icon AWS, xuất lại PNG, kiểm tra mũi tên và nhãn, giải thích được từng khối và từng mũi tên |
| Nguyễn Thị Thuý Vân (24110065) | Khung worklog | Claude (claude.ai) | `<điền: phiên bản/model Claude>` | Yêu cầu tạo khung worklog và checklist các bước thực hiện W1-06, W1-07, W1-08 (`<điền: prompt gốc nếu còn lưu>`) | Tạo khung worklog và checklist các bước W1-06, W1-07, W1-08 | Tự điền giờ, minh chứng, lỗi gặp; tự thao tác trên AWS Console, không dùng AI để chạy lệnh AWS |
| Nguyễn Thị Thuý Vân (24110065) | Ghi chú kiến thức & xử lý lỗi Lab (W1-02, W1-06, W1-08) | Gemini | `<điền: phiên bản/model Gemini>` | Yêu cầu tóm tắt cấu trúc ghi chú SageMaker Canvas; hỏi hướng xử lý lỗi 502 Bad Gateway khi log out Canvas và quy cách che ảnh minh chứng (`<điền: prompt gốc nếu còn lưu>`) | Tóm tắt cấu trúc ghi chú kiến thức SageMaker Canvas; hỗ trợ hướng xử lý lỗi 502 Bad Gateway khi log out Canvas và quy cách che ảnh bằng chứng | Tự đối chiếu từng con số (số dòng, số cột, ngưỡng 5 GB/30 GB) với tài liệu AWS `canvas-build-model.html`; tự vào User profile xóa thủ công app Canvas và che Account ID trên ảnh trước khi đưa vào repo |
<<<<<<< HEAD
| Dương Thị Như Ngọc (24110038) | Tuần 2 (17–18/12/2026 — W1-04, W1-07, W2-08): Lập kế hoạch xử lý tồn đọng Tuần 2, rà soát quy ước minh chứng và cấu trúc báo cáo | Gemini | `Gemini (web)` | Lập kế hoạch xử lý tồn đọng Tuần 2, rà soát quy ước minh chứng và cấu trúc báo cáo | Đề xuất kế hoạch hoàn tất công việc tồn đọng trước hạn nộp Tuần 2 (18/12/2026 15:00) và rà soát cấu trúc báo cáo | Đối chiếu với rubric, ảnh AWS Console gốc và điều chỉnh nội dung theo thực tế repo. |
=======
| Nguyễn Thị Thuý Vân (24110065) | Kiểm kê repo, tiền xử lý notebook (`notebooks/custom_model_comparison.ipynb`), chạy thử baseline local, script S3 (`scripts/w1_07_setup_s3.ps1`) & khung `week-02.md` (Tuần 2) | Antigravity | Gemini | Kiểm kê hiện trạng repo, bổ sung xử lý `customerID`/`TotalCharges` trong notebook, chạy thử baseline local (`LOCAL_DRY_RUN`) và tạo khung điền `week-02.md` (theo cho phép của GVHD để chuẩn bị bản hoàn chỉnh trước khi sinh viên tự thao tác & quay video) | Soát cấu trúc dữ liệu `split_report.json` (`01-w1-04-split-check.txt`), cập nhật code tiền xử lý notebook, xuất `outputs_notebook/local_baseline_metrics.json`, tạo script PowerShell mẫu và dựng khung bảng `week-02.md` | Tự kiểm tra cú pháp notebook & số liệu `LOCAL_DRY_RUN`, trực tiếp thao tác lại trên AWS Console/Canvas/Studio để quay video và tự điền giờ làm, chỉ số AWS thật |
>>>>>>> 230e064839a5860a85dcbcc60a077ba692614a2e

## Đóng góp của từng thành viên

| Sinh viên | Trách nhiệm chính | Tổng giờ (4 tuần) | Chữ ký |
|---|---|---:|---|
| Student 1: Dương Thị Như Ngọc — 24110038 | | | |
| Student 2: Nguyễn Thị Thuý Vân — 24110065 | | | |

We declare that this project is our own work, carried out in our AWS Learner Lab account, and that all AI assistance and external sources are acknowledged above.
