# Worklog & Báo cáo Tuần 1

- **Tuần:** 1 (từ 04/12 đến 11/12/2026 — hạn nộp 11/12/2026 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)

> Ghi đúng giờ thật, minh chứng thật, lỗi gặp và cách xử lý. Mỗi thành viên cần tối thiểu 8,0 giờ/tuần.

---

## Phần 1: Dương Thị Như Ngọc — MSSV: 24110038 (Vai trò A)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 09/12 | W1-01: Đọc đề và rubric, chốt phân công nhóm, tạo repo GitHub, khởi tạo bộ tài liệu khung ban đầu (`README.md`, `PROJECT_REQUIREMENTS`, `RUBRIC_SELF_CHECK`, `ROADMAP`, `TASK_BREAKDOWN`, `AWS_LAB_RULES`, `KIEN_THUC_NEN`, `WORKLOG_TEMPLATE`, `AI_USAGE_DECLARATION`) | 150p | Git, GitHub | [commit `bbda0df`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/bbda0df) | Tài liệu khung nhiều mục cần đồng bộ giữa đề tài và rubric → chia thành từng file chuyên biệt trong `docs/` để dễ theo dõi. |
| 09/12 | W1-01, W1-09: Soạn đề mục công việc tuần 1, thiết lập mẫu báo cáo tuần (`09-BAO_CAO_TUAN_TEMPLATE.md`) và các mốc deadline 4 tuần | 90p | Git, GitHub | [commit `615dc00`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/615dc00) | Không có vấn đề gì. |
| 10/12 | W1-01: Rà soát cấu trúc repo, dọn dẹp các file không sử dụng (`AGENTS.md`, `docs/GIAO_VIEC_VAN_TUAN_1.md`) và đính kèm sơ đồ kiến trúc vào tài liệu | 60p | Git, GitHub | [commit `5a5cbc1`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/5a5cbc1), [`ae0740d`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/ae0740d), [`31d8ed5`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/31d8ed5) | Có một số file nháp thừa dễ gây nhầm lẫn → đã xoá và gắn sơ đồ vào `README.md` và bảng dịch vụ. |
| 10/12 | W1-02, W1-09: Cập nhật quy tắc AWS Learner Lab (`02-AWS_LAB_RULES.md`), chỉnh sửa tài liệu kiến thức nền (`07-KIEN_THUC_NEN.md`) và làm rõ hướng dẫn khai báo AI (`10-AI_USAGE_DECLARATION.md`) | 120p | Git, GitHub | [commit `e2a79c7`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/e2a79c7), [`a8f0bb7`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/a8f0bb7), [`810238c`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/810238c) | Cần nhấn mạnh quy tắc không lộ Account ID, credentials và yêu cầu tự kiểm tra lại kết quả AI. |
| 10/12 | W1-03, W1-04, W1-05: Cập nhật `03-ROADMAP.md`, `04-TASK_BREAKDOWN.md`, quy tắc hệ thống; soạn kế hoạch gắn tag (`05-TAG_PLAN.md`), template CloudFormation (`infra/s3-bucket.yaml`) và script tách dữ liệu (`scripts/split_dataset.py`) | 120p | Git, GitHub, CloudFormation (template), Python | [commit `ce21d81`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/ce21d81); [`infra/s3-bucket.yaml`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/infra/s3-bucket.yaml), [`scripts/split_dataset.py`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/scripts/split_dataset.py), [`docs/05-TAG_PLAN.md`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/05-TAG_PLAN.md) | Thiết kế sẵn template S3 bật Block Public Access, SSE-S3 và tag `Project`/`Owner` để tuần sau triển khai và kiểm tra trên Lab. |
| 10/12 | W1-09: Rà soát chéo minh chứng tuần 1 của nhóm, kiểm tra repo không lộ bí mật/Account ID và tổng hợp worklog tuần 1 | 60p | Git, GitHub | [`week-01.md`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/week-01.md), [`docs/10-AI_USAGE_DECLARATION.md`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/10-AI_USAGE_DECLARATION.md) | Phát hiện một số file chưa đồng bộ tên thư mục `evidence/Evidence_W1` và thiếu worklog tổng hợp → đã sắp xếp và gom lại. |
| **Tổng (Ngọc)** | | **600p (10,0 giờ)** | | | |

### Phần AI hỗ trợ trong tuần (Ngọc)

| Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|
| Claude (claude.ai) | Claude Sonnet 5.5 | W1-01, W1-03, W1-04, W1-09: Khởi tạo các file tài liệu khung ban đầu (`README.md`, `docs/*`, `infra/s3-bucket.yaml`, `scripts/split_dataset.py`) | Yêu cầu khởi tạo các file tài liệu khung ban đầu cho đồ án | Đã đọc lại, xoá các file nháp thừa (`AGENTS.md`, `docs/GIAO_VIEC_VAN_TUAN_1.md`), cập nhật quy tắc Lab, kiến thức nền, roadmap, task breakdown và làm rõ hướng dẫn khai báo AI qua các commit `5a5cbc1`, `ae0740d`, `31d8ed5`, `e2a79c7`, `a8f0bb7`, `810238c`, `ce21d81`. |

### Phiên AWS trong tuần (Ngọc)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| `<điền: nếu có>` | | | | |

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 09/12 | W1-01: đọc đề và rubric, chốt phân công, clone repo, có commit đầu tiên (làm chung) | 120p | Git, GitHub | [commit `bedac92`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/bedac92) (commit đầu tiên) | Không có vấn đề gì |
| 09/12 | W1-05: mở sơ đồ trong draw.io, kiểm tra/thay icon AWS, xuất lại PNG | 50p | draw.io | [`architecture-v1.drawio`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/diagrams/architecture-v1.drawio), [`architecture-v1.png`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/diagrams/architecture-v1.png); [commit `bedac92`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/bedac92) | Ban đầu bản nháp chỉ có ô màu chữ viết tắt; đã mở draw.io thay bằng icon AWS Architecture chính thức và xuất lại PNG. |
| 10/12 | W1-05: viết lại bảng dịch vụ (`06-DICH_VU_VA_LY_DO.md`) từ bản nháp AI; với mỗi dịch vụ trả lời 3 câu: nằm ở bước nào trong sơ đồ, thay bằng gì, có tính phí theo thời gian không | 120p | — | [`docs/06-DICH_VU_VA_LY_DO.md`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/06-DICH_VU_VA_LY_DO.md); [commit `bce5f46`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/bce5f46) | Chưa có vấn đề kỹ thuật. Một số thông tin về giới hạn Learner Lab và chi phí chưa xác minh nên giữ ghi chú [XÁC MINH], kiểm tra khi làm W1-08. |
| 10/12 | W1-02: đọc ghi chú kiến thức, đối chiếu nguồn AWS, rút gọn và viết lại | 50p | — | [`docs/notes/sagemaker-canvas-notes.md`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/notes/sagemaker-canvas-notes.md); [commit `5da894a`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/5da894a) | Đã đối chiếu trực tiếp toàn bộ số liệu với tài liệu AWS `canvas-build-model.html`. Sửa lại nguồn trích dẫn cho các giới hạn số dòng/cột sang nguồn [1] |
| 10/12 | W1-06: Xem hướng dẫn chạy lab, Start Lab, xác nhận Account ID/Region, mở SageMaker, ghi quyền và ngân sách (làm chung) | 50p | Learner Lab, SageMaker | [`01-vpc-us-east-1-redacted.png`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/evidence/Evidence_W1/01-vpc-us-east-1-redacted.png), [`02-vpc-subnet-us-east-1-redacted.png`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/evidence/Evidence_W1/02-vpc-subnet-us-east-1-redacted.png) | Xác nhận Region us-east-1 (N. Virginia), dùng sẵn role LabRole (không tạo role mới theo hạn chế IAM của Learner Lab), theo dõi ngân sách Lab. |
| 10/12 | W1-08: kiểm tra VPC mặc định, tạo Domain và user profile bằng LabRole, mở Canvas, log out (hoặc BLOCKED kèm ảnh lỗi) | 30p | SageMaker Domain, Canvas, VPC | [`03-domain-inservice-redacted.png`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/evidence/Evidence_W1/03-domain-inservice-redacted.png), [`04-sagemaker-canvas-opened-redacted.png`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/evidence/Evidence_W1/04-sagemaker-canvas-opened-redacted.png), [`05-canvas-logout-502-and-app-deleted-redacted.png`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/evidence/Evidence_W1/05-canvas-logout-502-and-app-deleted-redacted.png) | Ở bước tạo Domain gặp thông báo lỗi liên quan đến subnet/HyperPod khi chưa điền đủ subnet và bước cấu hình ứng dụng/mạng; đã chọn Default VPC (`us-east-1`) cùng các subnet ở us-east-1a, us-east-1b, us-east-1c và gắn LabRole. Khi bấm Log out Canvas gặp lỗi 502 Bad Gateway; đã đóng tab lỗi, vào User profile xóa thủ công app Canvas để tránh tốn ngân sách rồi End Lab (không bấm Reset). |
| 10/12 | W1-05: Rà soát lại sơ đồ kiến trúc, đối chiếu các dịch vụ AWS với luồng xử lý, kiểm tra tên và icon | 30p | draw.io, AWS Architecture Icons | [`architecture-v1.drawio`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/diagrams/architecture-v1.drawio) | Đối chiếu lại với bảng dịch vụ, kiểm tra tên và icon các dịch vụ AWS trên sơ đồ. |
| 10/12 | W1-08: Sắp xếp và kiểm tra các ảnh minh chứng triển khai SageMaker, bổ sung mô tả trạng thái triển khai và lỗi gặp phải | 30p | SageMaker, Learner Lab | [Thư mục `evidence/Evidence_W1`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/tree/main/evidence/Evidence_W1) | Đảm bảo ảnh minh chứng không chứa Account ID hoặc thông tin nhạy cảm. |
| **Tổng (Vân)** | | **480p (8,0 giờ)** | | | |

### Phần AI hỗ trợ trong tuần (Vân)

| Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|
| Claude (claude.ai) | Claude Sonnet 5.5 | W1-01, W1-05, W1-06, W1-07, W1-08: Nháp khung repo (README, docs/*), bảng dịch vụ (`06-DICH_VU_VA_LY_DO.md`), sơ đồ kiến trúc v1, khung worklog | Yêu cầu soạn bản nháp bảng dịch vụ AWS (8 dịch vụ, 5 cột), bản nháp sơ đồ kiến trúc v1 (`.drawio`) và khung worklog theo yêu cầu đồ án | Kiểm tra dịch vụ mô hình, kiểm thử và xác định yêu cầu |
| Gemini | `Hydrogen` | W1-02: Tóm tắt cấu trúc ghi chú kiến thức SageMaker Canvas | Yêu cầu tóm tắt cấu trúc ghi chú kiến thức về Amazon SageMaker Canvas, các giới hạn dữ liệu và chế độ build  | Tự đọc và đối chiếu từng con số (số dòng, số cột, ngưỡng dung lượng 5 GB/30 GB) với tài liệu gốc `canvas-build-model.html` của AWS, sửa lại nguồn trích dẫn cho chính xác. |
| Gemini | `Hydrogen` | W1-06, W1-08: Xử lý lỗi 502 Bad Gateway khi log out Canvas và quy cách che ảnh bằng chứng | Hỏi hướng xử lý khi bấm Log out SageMaker Canvas bị lỗi 502 Bad Gateway trong Learner Lab và cách che thông tin nhạy cảm trên ảnh minh chứng  | Vào User profile xóa thủ công app Canvas sau khi gặp lỗi 502 Bad Gateway để tránh tốn ngân sách, và tô đen che ảnh có chứa Account ID trước khi đưa vào repo. |

### Phiên AWS trong tuần (Vân)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| Bắt đầu: 10/12 vào 1:08 - Kết thúc: 10/12 vào 2:00 | us-east-1 (N. Virginia) | Start Lab, kiểm tra Default VPC (`us-east-1`) và subnet, tạo SageMaker Domain (myDomain) với LabRole, tạo User profile, mở SageMaker Canvas, xử lý log out (502 Bad Gateway), xóa app Canvas và End Lab. | 50 | Đã bấm Log out Canvas (gặp 502 Bad Gateway), đã vào User profile xóa thủ công app Canvas đang chạy để tránh tiêu tốn ngân sách và đã bấm End Lab (không bấm Reset). Không còn app Canvas hoạt động; cấu hình Domain myDomain, VPC và User profile vẫn được giữ lại cho phiên sau. |

---

## Blocker và kế hoạch tuần sau (chung)

- **Vấn đề và nguyên nhân đã xác minh:**
  - Khi tạo SageMaker Domain trên AWS Console gặp lỗi liên quan đến subnet/HyperPod do chưa chọn đủ subnet và cấu hình ứng dụng/mạng.
  - Khi bấm Log out SageMaker Canvas gặp lỗi `502 Bad Gateway` (app Canvas chưa tự dừng qua nút log out).
  - Phần chọn/tách dataset (`W1-04`), tạo S3 bucket (`W1-07`) và gắn tag (`W1-03`) mới hoàn tất template/script/kế hoạch (`docs/05-TAG_PLAN.md`, `infra/s3-bucket.yaml`, `scripts/split_dataset.py`), chưa triển khai thực tế lên AWS.
- **Đã thử gì, kết quả:**
  - Chọn Default VPC (`us-east-1`) cùng các subnet ở `us-east-1a`, `us-east-1b`, `us-east-1c` và gắn `LabRole` → tạo thành công SageMaker Domain `myDomain` và user profile (`InService`), mở được SageMaker Canvas.
  - Sau lỗi `502 Bad Gateway`, đã đóng tab lỗi, vào User profile xoá thủ công app Canvas đang chạy rồi bấm End Lab (không bấm Reset) → dừng được app để tránh tốn ngân sách nhưng vẫn giữ lại Domain cho tuần sau.
- **Task tiếp theo (Tuần 2 — hạn 18/12/2026 15:00):**
  - Hoàn tất phần triển khai còn lại từ Tuần 1: chốt dataset, chạy `scripts/split_dataset.py` tách `train.csv` và `test.csv` (`W1-04`), tạo S3 bucket (chặn public, mã hoá SSE-S3, gắn tag `Project`/`Owner`) và upload `train.csv` (`W1-07`).
  - Triển khai các task Tuần 2 theo `docs/04-TASK_BREAKDOWN.md`: import `train.csv` vào Canvas (`W2-01`), chạy Quick build (`W2-02`) và Standard build (`W2-03`), xem Feature importance & confusion matrix (`W2-04`), chạy Batch prediction trên `test.csv` (`W2-05`), dựng mô hình tự viết trong Studio notebook đánh giá trên cùng `test.csv` (`W2-06`, `W2-07`), kiểm thử và review chéo (`W2-08`, `W2-09`).
- **Kiến thức giải thích khi vấn đáp:**
  - Lý do tách sẵn `train.csv`/`test.csv` với random seed cố định trước khi đưa vào Canvas (đảm bảo Canvas và notebook chấm trên cùng tập kiểm tra).
  - Giới hạn của AWS Learner Lab (`LabRole`, Region `us-east-1`, cách xử lý log out Canvas khi gặp 502 và End Lab không Reset).
  - Kiến thức nền về AutoML trên SageMaker Canvas (Quick build vs Standard build, giới hạn số dòng/cột và ngưỡng dữ liệu theo tài liệu AWS).

