# Worklog & Báo cáo Tuần 2

- **Tuần:** 2 (từ 11/12 đến 18/12/2026 — hạn nộp 18/12/2026 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)
- **Thư mục minh chứng:** [evidence/Evidence_W2/](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/tree/main/evidence/Evidence_W2)

## Checklist tồn đọng Tuần 1 (hoàn tất trước khi chạy W2-01 và W2-06)

- [x] **W1-04:** Đã chốt dataset `WA_Fn-UseC_-Telco-Customer-Churn.csv` (7.043 dòng × 21 cột, mục tiêu `Churn`: `No` 73,46% / `Yes` 26,54%), chạy `scripts/split_dataset.py` tách `train.csv` (5.634 dòng), `test.csv` (1.409 dòng) và `test_features.csv` (20 cột) với `seed = 42`, stratified split; lưu log kiểm tra tại [`evidence/Evidence_W2/01-w1-04-split-check.txt`](evidence/Evidence_W2/01-w1-04-split-check.txt).
- [x] **W1-07:** Đã tạo S3 bucket `sagemaker-canvas-24110038-w2` ở `us-east-1` với đủ 4 cờ Block Public Access (`true`), mã hoá SSE-S3 (`AES256`, `BucketKeyEnabled: true`), tag `Project=sagemaker-canvas-ml`, `Owner=24110038` và upload 3 file (`train.csv`, `test.csv`, `test_features.csv`) vào prefix `data/` lúc 17/12/2026 20:43:50–20:43:52 (UTC+07:00) ([`02-w1-07-s3-cli-audit.txt`](evidence/Evidence_W2/02-w1-07-s3-cli-audit.txt), [`03-w1-07-s3-upload-train-test.jpg`](evidence/Evidence_W2/03-w1-07-s3-upload-train-test.jpg), [`03b-w1-07-s3-upload-succeeded.png`](evidence/Evidence_W2/03b-w1-07-s3-upload-succeeded.png)). *(Tuỳ chọn: bổ sung thêm ảnh Console `02-w1-07-s3-bucket-security-tags.png` nếu cần.)*

<!-- Gợi ý Task ID tuần 2 theo docs/04-TASK_BREAKDOWN.md:
- Ngọc (A) dẫn: W2-01 (Import train.csv vào Canvas), W2-02 (Quick build), W2-05 (Batch prediction trên test.csv)
- Vân (B) dẫn: W2-03 (Standard build), W2-04 (Feature importance, confusion matrix), W2-06 (Studio notebook: thiết lập, đọc dữ liệu từ S3)
- Làm chung (A+B): W2-07 (Huấn luyện model tự viết & đánh giá cùng test.csv), W2-08 (Test, commit, evidence, worklog, báo cáo tuần 2), W2-09 (Review chéo)
-->

---

## Phần 1: Dương Thị Như Ngọc — MSSV: 24110038 (Vai trò A)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 12/12–17/12 | Tìm hiểu SageMaker Canvas & AWS Lab (đọc quy định Lab, `sagemaker-canvas-notes.md`, `02-AWS_LAB_RULES.md`, `01-RUBRIC_SELF_CHECK`, phân biệt Quick/Standard build, quy tắc Log out Canvas, tag & giới hạn `LabRole`) | `3 giờ` | Tài liệu AWS / Canvas | Không chụp riêng; áp dụng vào [`docs/05-TAG_PLAN.md`](docs/05-TAG_PLAN.md), [`docs/06-DICH_VU_VA_LY_DO.md`](docs/06-DICH_VU_VA_LY_DO.md) và cấu hình S3/Domain | Đối chiếu giới hạn Learner Lab (`us-east-1`, `LabRole`, tối đa 2 app SageMaker, log out sau phiên). |
| 13/12–18/12 | Rà soát repo GitHub & tài liệu dự án nhiều lượt (xem lại yêu cầu Tuần 1–2, góp ý duyệt, kiểm tra cấu trúc nhánh/file, đối chiếu rubric và quy ước đặt tên/minh chứng) | `1,5 giờ` | GitHub, tài liệu repo | Không chụp riêng; lịch sử xem & đối chiếu trực tiếp trên repo | Chuẩn hoá quy tắc ảnh gốc nguyên bản (không che/không cắt) từ Tuần 2 theo rubric. |
| 13/12 | W1-04, W2-06, W2-08: Soạn khung Tuần 2 (`scripts/split_dataset.py`, `notebooks/custom_model_comparison.ipynb`, `evidence/Evidence_W2/README.md`, `week-02.md`) (`commit 248c06b` lúc `16:09:22 +07:00`) | `0,5 giờ` | Git, GitHub | [commit `248c06b`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/248c06b) | Chưa có vấn đề kỹ thuật. |
| 17/12 | W1-04: Thêm dataset `raw/WA_Fn-UseC_-Telco-Customer-Churn.csv` (7.043×21), tách `train.csv`/`test.csv`/`test_features.csv` (seed `42`), kiểm tra `.gitignore`, phát hiện 11 dòng `" "` ở `TotalCharges` (`commit 14a4298` lúc `13:39:57`, tách `data/*` lúc `20:05:08 +07:00`) | `1 giờ` | Local Python, Git | [commit `14a4298`](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/commit/14a4298); [`01-w1-04-split-check.txt`](evidence/Evidence_W2/01-w1-04-split-check.txt) | Phát hiện 11 dòng chứa chuỗi khoảng trắng `" "` ở `TotalCharges` (8 dòng ở `train`, 3 dòng ở `test`) → ghi chú để xử lý trong notebook. |
| 17/12 | W1-07 (Phiên AWS tối): Tạo S3 bucket `sagemaker-canvas-24110038-w2` ở `us-east-1` (Block Public Access, SSE-S3, tag `Project`/`Owner`) và upload `train.csv`, `test.csv`, `test_features.csv` vào prefix `data/` (`20:30–20:44 +07:00`) | `1 giờ` | Amazon S3 (`us-east-1`) | [`03-w1-07-s3-upload-train-test.jpg`](evidence/Evidence_W2/03-w1-07-s3-upload-train-test.jpg), [`03b-w1-07-s3-upload-succeeded.png`](evidence/Evidence_W2/03b-w1-07-s3-upload-succeeded.png) | Đã upload thành công 3 file (1.1 MB) và lưu ảnh gốc nguyên bản không cắt/sửa đúng rubric. |
| 17–18/12 | W2-06, W2-07, W2-08 (local): Cài Python packages, cấu hình AWS CLI, sửa `split_dataset.py` & `custom_model_comparison.ipynb`, chạy `LOCAL DRY-RUN`, kiểm tra lỗi UTF-8 `validate-template` | `khoảng 1,5 giờ` | Local Python, AWS CLI, Git | [`notebooks/custom_model_comparison.ipynb`](notebooks/custom_model_comparison.ipynb), [`scripts/split_dataset.py`](scripts/split_dataset.py), `outputs_notebook/local_baseline_metrics.json` *(LOCAL DRY-RUN)* | Notebook ban đầu chưa xử lý `customerID`, `TotalCharges` có `" "` và nhãn chuỗi cho XGBoost → đã sửa và xác minh bằng `LOCAL DRY-RUN` (không phải output AWS). |
| 18/12 | W1-07, W1-08, W2-08 (Phiên AWS trưa & hoàn thiện nộp): Audit S3/VPC/`LabRole`/CW/CE, tạo Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService`) & Profile `user-24110038` (`InService`), chụp `03c-sagemaker-domain-inservice.png` (`12:37–12:52`), mở thử màn hình Home Canvas `default` lúc `13:27:45` (chưa import/build model) rồi Log out sạch (`Deleted` lúc `13:45:24`), khôi phục ảnh sạch, dọn `git diff`/quét credentials & hoàn thiện báo cáo Tuần 2 | `khoảng 1 giờ` | AWS CLI & SageMaker (`us-east-1`) | [`02-w1-07-s3-cli-audit.txt`](evidence/Evidence_W2/02-w1-07-s3-cli-audit.txt), [`03-aws-infra-check.txt`](evidence/Evidence_W2/03-aws-infra-check.txt), [`03c-sagemaker-domain-inservice.png`](evidence/Evidence_W2/03c-sagemaker-domain-inservice.png), [`03d-canvas-home-opened.png`](evidence/Evidence_W2/03d-canvas-home-opened.png), [`03e-canvas-default-deleted.png`](evidence/Evidence_W2/03e-canvas-default-deleted.png) | Xác nhận S3 đủ 4 cờ Block Public Access, SSE-S3 `AES256`, đúng 2 tag; CloudWatch Logs & Cost Explorer đều **Có quyền**; `aws cloudformation validate-template` qua CLI `file://` trên Windows lỗi mã hoá UTF-8 ở comment dòng 1 (xác thực qua `boto3` UTF-8 hợp lệ); mở thử Canvas Home (chỉ số banner là minh họa Amazon Q của AWS, không phải kết quả model) rồi Log out sạch, Console & `list-apps` xác nhận `Deleted`. |
| **Tổng (Ngọc)** | *(gồm giờ thực hành có log/commit và giờ tự nghiên cứu/rà soát tài liệu ước tính)* | **`9,5 giờ`** | | | |

> **Lưu ý tiến độ thao tác giao diện:** Các bước `W2-01` → `W2-07` trên giao diện SageMaker Canvas và SageMaker Studio chưa thực hiện trong đợt này; nhóm sẽ triển khai tiếp và bổ sung giờ thực tế sau.

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| Chưa cập nhật (sẽ đối chiếu và bổ sung sau khi Vân chạy Studio/Canvas trên tài khoản 24110065) | — | — | — | — | — |
| **Tổng (Vân)** | | **Chưa cập nhật** | | | |

---

## Phần AI hỗ trợ trong tuần (tóm tắt, bản đầy đủ ở `docs/10-AI_USAGE_DECLARATION.md`)

| Thành viên | Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|---|
| Dương Thị Như Ngọc (`24110038`) | Gemini | `Gemini (web)` | W1-04, W1-07, W2-08 (17–18/12): Lập kế hoạch xử lý tồn đọng Tuần 2, rà soát quy ước minh chứng và cấu trúc báo cáo | Lập kế hoạch xử lý tồn đọng Tuần 2, rà soát quy ước minh chứng và cấu trúc báo cáo | Đối chiếu với rubric, ảnh AWS Console gốc và điều chỉnh nội dung theo thực tế repo. |
| Nguyễn Thị Thuý Vân (`24110065`) | Chưa cập nhật | — | — | — | — |

## Phiên AWS trong tuần

### Phiên AWS — Dương Thị Như Ngọc (`24110038`)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas / tắt Studio? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| `17/12/2026: 20:30 – 20:44+` *(khởi tạo `LabRole`/stack `20:16:58`, tạo bucket `20:35:14`, tạo `data/` `20:39:21`, upload 3 CSV `20:43:50–20:43:52` +07:00; nguồn: `02-w1-07-s3-cli-audit.txt`, `03-w1-07-s3-upload-train-test.jpg`; End Lab: Không ghi nhận chính xác — sau 20:44, chưa mở Domain/app)* | `us-east-1` | W1-07: Tạo S3 bucket `sagemaker-canvas-24110038-w2` (Block Public Access, SSE-S3 `AES256`, tag `Project`/`Owner`) và upload `train.csv`, `test.csv`, `test_features.csv` vào prefix `data/` | Không lưu lại cuối phiên 17/12 | Không tạo Domain hay mở Canvas/Studio trong phiên này (xác nhận lại qua `list-domains` đầu phiên 18/12); End Lab sau 20:44. |
| `18/12/2026: ~12:20 – ~13:55` *(tab `Launch AWS` lúc `~13:54` còn `02:26` trên phiên Lab 4 giờ; CLI `12:37:52`, tạo Domain `12:44:47` / `05:44 UTC`, Domain `InService` `12:49:56`, User Profile `InService` `12:51:30`, chụp `03c` `12:52:31`, mở Canvas `default` `13:27:45`, chụp Home `03d` `13:33:21`, Log out & xác nhận `Deleted` lúc `13:45:24` trên Console `03e` + CLI `list-apps`; nguồn: `02-w1-07-s3-cli-audit.txt`, `03-aws-infra-check.txt`, `03c`, `03d`, `03e`)* | `us-east-1` | W1-07, W1-08, W2-08: Chạy AWS CLI kiểm tra S3, CloudFormation, Default VPC/subnets, `LabRole`, CloudWatch Logs (**Có quyền**), Cost Explorer (**Có quyền**), tạo SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService`) và User Profile `user-24110038` (`InService`); mở thử màn hình Home Canvas `default` (chưa import/build model) rồi Log out | `Used $0 of $50` *(ghi nhận lúc `~13:54` ngày `18/12/2026` trên tab `Launch AWS`, lưu ý Learner Lab có thể cập nhật chi phí trễ; Cost Explorer 11–18/12/2026 hiển thị `0 USD`, `Estimated: true` lúc `12:44:22 +07:00`)* | Đã Log out bên trong Canvas; xác nhận trên Console (`03e-canvas-default-deleted.png` lúc `13:45:24`) và `aws sagemaker list-apps` cuối phiên rằng app `Canvas/default` ở trạng thái **`Deleted`** (0 app `InService`/`Pending`); giữ S3 bucket `sagemaker-canvas-24110038-w2`, Domain `myDomain-24110038` và User Profile `user-24110038` cho bước `W2-01` → `W2-07`. |

### Phiên AWS — Nguyễn Thị Thuý Vân (`24110065`)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas / tắt Studio? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| Chưa cập nhật (sẽ đối chiếu và bổ sung sau khi Vân chạy Studio/Canvas trên tài khoản 24110065) | — | — | — | — |

## Blocker và kế hoạch tuần sau (chung)

- **Vấn đề và nguyên nhân đã xác minh:**
  - Bộ dữ liệu Telco Customer Churn có 11 dòng chứa chuỗi khoảng trắng `" "` ở cột `TotalCharges` (8 dòng trong `train.csv`, 3 dòng trong `test.csv`) và cột định danh `customerID`; nếu đưa trực tiếp vào pipeline scikit-learn sẽ bị phân loại sai thành biến categorical.
  - Lệnh `aws cloudformation validate-template --template-body file://infra/s3-bucket.yaml` trên Windows AWS CLI báo lỗi giải mã do comment tiếng Việt UTF-8 ở dòng 1 của `infra/s3-bucket.yaml` (đã xác minh template hợp lệ khi gọi API CloudFormation với nội dung UTF-8 qua `boto3`).
  - Tính đến trưa 18/12/2026, đã hoàn tất phần S3 (`W1-07`), tạo xong SageMaker Domain `myDomain-24110038` + User Profile `user-24110038` (`InService`), mở thử thành công màn hình Home SageMaker Canvas (`default` lúc `13:27:45`, chưa import/build model) và đã Log out sạch (`Deleted` lúc `13:45:24`, không còn app chạy nền), kiểm tra quyền CloudWatch Logs & Cost Explorer (**Có quyền**), và chạy kiểm thử pipeline ở máy local (`LOCAL DRY-RUN`, **chưa phải kết quả chạy trên AWS SageMaker Studio/Canvas**).
  - Các tác vụ giao diện chính trên SageMaker Canvas (`W2-01` → `W2-05`) và SageMaker Studio (`W2-06` → `W2-07`) **chưa chạy trên AWS** — đang chờ thực hiện thủ công kết hợp quay video demo.
- **Đã thử gì, kết quả:**
  - Đã kiểm tra S3 bằng CLI (`02-w1-07-s3-cli-audit.txt`): xác nhận bucket `sagemaker-canvas-24110038-w2` (`us-east-1`) bật đủ 4 cờ Block Public Access, mã hoá SSE-S3 `AES256`, gắn tag `Project=sagemaker-canvas-ml` & `Owner=24110038` và có đủ 3 file CSV trong `data/`.
  - Đã tạo thành công SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService` lúc `12:49:56 +07:00`) và User Profile `user-24110038` (`InService` lúc `12:51:30 +07:00`) dùng `LabRole`, Default VPC `vpc-019932f0a7c16b4b9` và 3 subnets `us-east-1a/b/c`; đã chụp ảnh Console [`03c-sagemaker-domain-inservice.png`](evidence/Evidence_W2/03c-sagemaker-domain-inservice.png), mở thử Canvas Home ([`03d-canvas-home-opened.png`](evidence/Evidence_W2/03d-canvas-home-opened.png)) và Log out sạch xác nhận trạng thái `Deleted` ([`03e-canvas-default-deleted.png`](evidence/Evidence_W2/03e-canvas-default-deleted.png) và `aws sagemaker list-apps` cuối phiên).
  - Đã sửa `notebooks/custom_model_comparison.ipynb` (drop `customerID`, ép số `TotalCharges` với `errors="coerce"`, mã hoá `Churn` `{"No": 0, "Yes": 1}`, hỗ trợ `coef_` khi `LogisticRegression` thắng F1) và chạy kiểm thử thành công ở máy local (`outputs_notebook/local_dry_run.py` → `outputs_notebook/local_baseline_metrics.json`, gắn nhãn `LOCAL DRY-RUN`).
  - Đã kiểm tra cú pháp `scripts/split_dataset.py` (`py_compile`), kiểm tra JSON/AST notebook (chưa chạy cell nào trên Studio), và khôi phục ảnh gốc nguyên bản (không cắt/không che) vào `evidence/Evidence_W2/`.
- **Task tiếp theo:**
  - Thực hiện thủ công trên giao diện AWS Lab (kết hợp quay video demo) các bước Tuần 2 còn thiếu: `W2-01` (Import `train.csv` vào Canvas), `W2-02` (Quick build), `W2-03` (Standard build), `W2-04` (Feature importance & confusion matrix), `W2-05` (Batch prediction trên `test.csv` / `test_features.csv`), `W2-06` & `W2-07` (chạy `custom_model_comparison.ipynb` trên SageMaker Studio).
  - Bổ sung đầy đủ giờ làm, ngân sách Lab, phần công việc của Vân (`24110065`), cập nhật chi tiết `docs/10-AI_USAGE_DECLARATION.md` và hoàn thiện review chéo (`W2-08`, `W2-09`).
- **Kiến thức giải thích khi vấn đáp:**
  - Lý do tách sẵn `train.csv` / `test.csv` (seed `42`, stratified) trước khi import vào Canvas, và lý do tạo thêm `test_features.csv` (không chứa cột `Churn`) để Batch prediction và Studio notebook cùng dự đoán công bằng trên 1.409 dòng kiểm tra.
  - Cách xử lý tiền xử lý chống data leakage (`fit` imputer/scaler/encoder chỉ trên `train.csv`) và xử lý thực tế cột `TotalCharges` (11 chuỗi `" "`) cùng cột định danh `customerID`.
