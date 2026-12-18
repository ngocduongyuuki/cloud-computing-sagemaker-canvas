# Worklog & Báo cáo Tuần 2

- **Tuần:** 2 (từ 11/12 đến 18/12/2026 — hạn nộp 18/12/2026 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)
- **Thư mục minh chứng:** [evidence/Evidence_W2/](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/tree/main/evidence/Evidence_W2)

## Checklist tồn đọng Tuần 1 (hoàn tất trước khi chạy W2-01 và W2-06)

- [x] **W1-04:** Đã chốt dataset `WA_Fn-UseC_-Telco-Customer-Churn.csv` (7.043 dòng × 21 cột, mục tiêu `Churn`: `No` 73,46% / `Yes` 26,54%), chạy `scripts/split_dataset.py` tách `train.csv` (5.634 dòng), `test.csv` (1.409 dòng) và `test_features.csv` (20 cột) với `seed = 42`, stratified split; lưu log & ảnh kiểm tra tại [`evidence/Evidence_W2/01-w1-04-split-check.txt`](evidence/Evidence_W2/01-w1-04-split-check.txt) và [`evidence/Evidence_W2/01-w1-04-split-dataset-output-redacted.png`](evidence/Evidence_W2/01-w1-04-split-dataset-output-redacted.png).
- [x] **W1-07:**
  - Tài khoản `24110038` (Ngọc): Đã tạo S3 bucket `sagemaker-canvas-24110038-w2` ở `us-east-1` với đủ 4 cờ Block Public Access (`true`), mã hoá SSE-S3 (`AES256`, `BucketKeyEnabled: true`), tag `Project=sagemaker-canvas-ml`, `Owner=24110038` và upload 3 file (`train.csv`, `test.csv`, `test_features.csv`) vào prefix `data/` lúc 17/12/2026 20:43:50–20:43:52 (UTC+07:00) ([`02-w1-07-s3-cli-audit.txt`](evidence/Evidence_W2/02-w1-07-s3-cli-audit.txt), [`03-w1-07-s3-upload-train-test.jpg`](evidence/Evidence_W2/03-w1-07-s3-upload-train-test.jpg), [`03b-w1-07-s3-upload-succeeded.png`](evidence/Evidence_W2/03b-w1-07-s3-upload-succeeded.png)).
  - Tài khoản `24110065` (Vân): Đã tạo S3 bucket ở `us-east-1` đủ 4 cờ Block Public Access, mã hoá SSE-S3 (`AES256`), gắn tag `Project=sagemaker-canvas-ml`, `Owner=24110065` và upload `train.csv`, `test.csv`, `test_features.csv` vào `data/` ([`02-w1-07-s3-bucket-security-tags-redacted.png`](evidence/Evidence_W2/02-w1-07-s3-bucket-security-tags-redacted.png), [`03-w1-07-s3-upload-train-test-redacted.png`](evidence/Evidence_W2/03-w1-07-s3-upload-train-test-redacted.png)).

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

> **Lưu ý tiến độ thao tác giao diện (tài khoản `24110038`):** Các bước `W2-01` → `W2-07` trên tài khoản `24110038` chưa thực hiện trong đợt này (đã được Vân chạy trên tài khoản `24110065` ở Phần 2); nhóm sẽ đối chiếu và hoàn thiện tiếp ở Tuần 3.

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 18/12 | W1-04: kiểm tra `split_report.json` & các file `data/*.csv`, cập nhật tiền xử lý `notebooks/custom_model_comparison.ipynb` (`Churn`, bỏ `customerID`, ép kiểu `TotalCharges`, `LabelEncoder`) | _(điền giờ thật)_ | — | `evidence/Evidence_W2/01-w1-04-split-dataset-output-redacted.png`, `01-w1-04-split-check.txt`; commit `3ee1a67` | Phát hiện `TotalCharges` có 8 dòng trống ở `train.csv` và 3 dòng trống ở `test.csv`, đã bổ sung `pd.to_numeric(..., errors="coerce")` và `LabelEncoder` cho `XGBoost`. |
| 18/12 | W1-07: tạo S3 bucket mới ở `us-east-1` (Block all public access, SSE-S3, tag `Project=sagemaker-canvas-ml`, `Owner=24110065`), upload `train.csv`, `test.csv`, `test_features.csv` vào `data/` | _(điền giờ thật)_ | Amazon S3 | `evidence/Evidence_W2/02-w1-07-s3-bucket-security-tags-redacted.png`, `03-w1-07-s3-upload-train-test-redacted.png` | Upload đủ 3 file CSV (`758.6 KB`, `190.1 KB`, `185.6 KB`) vào `data/`. |
| 18/12 | W2-01 & W2-02: sửa lỗi `502 Bad Gateway` bằng cách xoá app Canvas cũ và chuyển Domain `myDomain` từ `VPC only` sang `Public internet access`; import `train.csv` (`telco_train_1812`), chọn target `Churn`, chạy Quick build (`Model_20261218_062850 Version 1`) | _(điền giờ thật)_ | SageMaker Domain, Canvas | `evidence/Evidence_W2/04-w2-01-canvas-import-dataset-redacted.png`, `05-w2-02-canvas-quick-build-metrics-redacted.png` | Quick build chạy từ `13:31` → `13:41` (~10 phút). Kết quả: `Accuracy = 75.067%`, `F1 = 0.631` (`63.075%`), `Precision = 51.948%`, `Recall = 80.268%`, `AUC-ROC = 0.838` (Positive class: `Yes`). |
| 18/12 | W2-03: khởi tạo Standard build (`Model_20261218_062850 Version 2`) lúc `13:48` | _(điền giờ thật)_ | SageMaker Canvas | `evidence/Evidence_W2/06-w2-03-canvas-standard-build-metrics-redacted.png` | Standard build dự kiến mất 2–4 giờ nên đang ở trạng thái chạy nền (`Not started` / `In progress`) tại thời điểm chốt báo cáo 13:49; kết quả hoàn tất sẽ cập nhật ở Tuần 3. |
| 18/12 | W2-04 & W2-05: xem Feature importance (Column impact), Confusion matrix và chạy Batch prediction trên `test_features.csv` (`1,409` dòng) | _(điền giờ thật)_ | SageMaker Canvas | `evidence/Evidence_W2/07-w2-04-canvas-feature-importance-cm-redacted.png`, `08-w2-05-canvas-batch-prediction-redacted.png` | Top cột ảnh hưởng: `Contract` (`26.861%`), `tenure` (`14.145%`), `InternetService` (`8.84%`), `PaymentMethod` (`7.2%`). Confusion Matrix: `TP=240, FN=59, FP=222, TN=606`. Batch job `batchInfer-...-1797576384` chạy xong trên `1,409` dòng. |
| 18/12 | W2-06 & W2-07: mở SageMaker Studio (`quickstart-default-0v77w5`, `ml.t3.medium`), chạy `custom_model_comparison.ipynb` đọc S3 và đánh giá `LogisticRegression`, `RandomForest`, `XGBoost` trên `test.csv` | _(điền giờ thật)_ | SageMaker Studio | `evidence/Evidence_W2/09-w2-06-studio-notebook-read-s3-redacted.png`, `10-w2-07-studio-notebook-metrics-cm-redacted.png`, `notebooks/custom_model_comparison.ipynb` | Kết quả trên `test.csv`: `LogisticRegression` (`acc=0.8055, F1=0.604, AUC=0.8419, 0.1s`), `XGBoost` (`acc=0.7864, F1=0.5657, AUC=0.831, 0.335s`), `RandomForest` (`acc=0.7757, F1=0.5241, AUC=0.8186, 1.253s`). |
| 18/12 | W2-08: dừng JupyterLab space `quickstart-default-0v77w5` (`Stopped`), tổng hợp minh chứng & worklog Tuần 2 | _(điền giờ thật)_ | SageMaker Studio | `evidence/Evidence_W2/11-w2-canvas-logout-and-studio-shutdown-redacted.png` | Đã tắt JupyterLab space; lưu ý kiểm tra/xóa app `Canvas` trước khi bấm End Lab nếu không tiếp tục chờ Standard build. |
| **Tổng (Vân)** | | **_(tổng giờ thật)_** | | | |

---

## Phần AI hỗ trợ trong tuần (tóm tắt, bản đầy đủ ở `docs/10-AI_USAGE_DECLARATION.md`)

| Thành viên | Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|---|
| Dương Thị Như Ngọc (`24110038`) | Gemini | `Gemini (web)` | W1-04, W1-07, W2-08 (17–18/12): Lập kế hoạch xử lý tồn đọng Tuần 2, rà soát quy ước minh chứng và cấu trúc báo cáo | Lập kế hoạch xử lý tồn đọng Tuần 2, rà soát quy ước minh chứng và cấu trúc báo cáo | Đối chiếu với rubric, ảnh AWS Console gốc và điều chỉnh nội dung theo thực tế repo. |

## Phiên AWS trong tuần

### Phiên AWS — Dương Thị Như Ngọc (`24110038`)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas / tắt Studio? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| `17/12/2026: 20:30 – 20:44+` *(khởi tạo `LabRole`/stack `20:16:58`, tạo bucket `20:35:14`, tạo `data/` `20:39:21`, upload 3 CSV `20:43:50–20:43:52` +07:00; nguồn: `02-w1-07-s3-cli-audit.txt`, `03-w1-07-s3-upload-train-test.jpg`; End Lab: Không ghi nhận chính xác — sau 20:44, chưa mở Domain/app)* | `us-east-1` | W1-07: Tạo S3 bucket `sagemaker-canvas-24110038-w2` (Block Public Access, SSE-S3 `AES256`, tag `Project`/`Owner`) và upload `train.csv`, `test.csv`, `test_features.csv` vào prefix `data/` | Không lưu lại cuối phiên 17/12 | Không tạo Domain hay mở Canvas/Studio trong phiên này (xác nhận lại qua `list-domains` đầu phiên 18/12); End Lab sau 20:44. |
| `18/12/2026: ~12:20 – ~13:55` *(tab `Launch AWS` lúc `~13:54` còn `02:26` trên phiên Lab 4 giờ; CLI `12:37:52`, tạo Domain `12:44:47` / `05:44 UTC`, Domain `InService` `12:49:56`, User Profile `InService` `12:51:30`, chụp `03c` `12:52:31`, mở Canvas `default` `13:27:45`, chụp Home `03d` `13:33:21`, Log out & xác nhận `Deleted` lúc `13:45:24` trên Console `03e` + CLI `list-apps`; nguồn: `02-w1-07-s3-cli-audit.txt`, `03-aws-infra-check.txt`, `03c`, `03d`, `03e`)* | `us-east-1` | W1-07, W1-08, W2-08: Chạy AWS CLI kiểm tra S3, CloudFormation, Default VPC/subnets, `LabRole`, CloudWatch Logs (**Có quyền**), Cost Explorer (**Có quyền**), tạo SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService`) và User Profile `user-24110038` (`InService`); mở thử màn hình Home Canvas `default` (chưa import/build model) rồi Log out | `Used $0 of $50` *(ghi nhận lúc `~13:54` ngày `18/12/2026` trên tab `Launch AWS`, lưu ý Learner Lab có thể cập nhật chi phí trễ; Cost Explorer 11–18/12/2026 hiển thị `0 USD`, `Estimated: true` lúc `12:44:22 +07:00`)* | Đã Log out bên trong Canvas; xác nhận trên Console (`03e-canvas-default-deleted.png` lúc `13:45:24`) và `aws sagemaker list-apps` cuối phiên rằng app `Canvas/default` ở trạng thái **`Deleted`** (0 app `InService`/`Pending`); giữ S3 bucket `sagemaker-canvas-24110038-w2`, Domain `myDomain-24110038` và User Profile `user-24110038` cho bước `W2-01` → `W2-07`. |

### Phiên AWS — Nguyễn Thị Thuý Vân (`24110065`)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas / tắt Studio? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| `18/12/2026 12:25–13:54` | `us-east-1` | W1-07, W2-01..W2-07 (S3, Domain `Public internet access`, Canvas Quick/Standard build, Batch prediction, Studio notebook) | Đã dùng 4,6$ (ghi nhận sau phiên `18/12/2026`) | Đã dừng JupyterLab space `quickstart-default-0v77w5` (`Stopped`) và xoá app `Canvas` (`Deleted`) trước khi bấm End Lab. |

## Blocker và kế hoạch tuần sau (chung)

- **Vấn đề và nguyên nhân đã xác minh:**
  - Bộ dữ liệu Telco Customer Churn có 11 dòng chứa chuỗi khoảng trắng `" "` ở cột `TotalCharges` (8 dòng trong `train.csv`, 3 dòng trong `test.csv`) và cột định danh `customerID`; nếu đưa trực tiếp vào pipeline scikit-learn sẽ bị phân loại sai thành biến categorical.
  - Lệnh `aws cloudformation validate-template --template-body file://infra/s3-bucket.yaml` trên Windows AWS CLI báo lỗi giải mã do comment tiếng Việt UTF-8 ở dòng 1 của `infra/s3-bucket.yaml` (đã xác minh template hợp lệ khi gọi API CloudFormation với nội dung UTF-8 qua `boto3`).
  - Domain `myDomain` (`24110065`) ban đầu ở chế độ `VPC only` không có NAT Gateway/VPC Endpoint nên Canvas báo `502 Bad Gateway` và Studio không truy cập được S3/GitHub; đồng thời `XGBoost` trong Studio báo `ValueError` do nhãn `Churn` dạng chuỗi (`No`/`Yes`).
- **Đã thử gì, kết quả:**
  - Đã kiểm tra S3 bằng CLI (`02-w1-07-s3-cli-audit.txt`): xác nhận bucket `sagemaker-canvas-24110038-w2` (`us-east-1`) bật đủ 4 cờ Block Public Access, mã hoá SSE-S3 `AES256`, gắn tag `Project=sagemaker-canvas-ml` & `Owner=24110038` và có đủ 3 file CSV trong `data/`.
  - Tài khoản `24110038` (Ngọc): tạo xong SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService` lúc `12:49:56 +07:00`) và User Profile `user-24110038` (`InService` lúc `12:51:30 +07:00`) dùng `LabRole`, Default VPC `vpc-019932f0a7c16b4b9`; mở thử Canvas Home ([`03d-canvas-home-opened.png`](evidence/Evidence_W2/03d-canvas-home-opened.png)) và Log out sạch xác nhận `Deleted` ([`03e-canvas-default-deleted.png`](evidence/Evidence_W2/03e-canvas-default-deleted.png) và `aws sagemaker list-apps`).
  - Tài khoản `24110065` (Vân): dừng app đang chạy, chuyển `myDomain` sang `Public internet access` → Canvas Quick build (`Accuracy = 75.067%`, `F1 = 0.631`, `AUC-ROC = 0.838`), Batch prediction (`1,409` dòng) và Studio notebook (`LogisticRegression` `acc=0.8055, F1=0.604, AUC=0.8419`; `XGBoost` `acc=0.7864, F1=0.5657, AUC=0.831`; `RandomForest` `acc=0.7757, F1=0.5241, AUC=0.8186`) đều chạy thành công; đã khởi tạo Standard build (`Model_20261218_062850 Version 2`) lúc `13:48` và dọn app/space sạch cuối phiên.
  - Đã sửa `notebooks/custom_model_comparison.ipynb` (drop `customerID`, ép số `TotalCharges` với `errors="coerce"`, `LabelEncoder` cho `Churn`, hỗ trợ `coef_` khi `LogisticRegression` thắng F1) và kiểm tra cú pháp `scripts/split_dataset.py` (`py_compile`).
- **Task tiếp theo:**
  - Tuần 3 (`W3-01` → `W3-08`): kiểm tra kết quả Standard build (nếu hoàn tất), hoàn thiện đối chiếu Canvas vs Studio notebook trên cùng `test.csv`, kiểm tra CloudWatch & Cost Explorer, rà soát bảo mật.
  - Bổ sung đầy đủ giờ làm thật của Vân (`24110065`) và hoàn thiện review chéo (`W2-08`, `W2-09`).
- **Kiến thức giải thích khi vấn đáp:**
  - Lý do tách sẵn `train.csv` / `test.csv` (seed `42`, stratified) trước khi import vào Canvas, và lý do tạo thêm `test_features.csv` (không chứa cột `Churn`) để Batch prediction và Studio notebook cùng dự đoán công bằng trên `1.409` dòng kiểm tra.
  - Nguyên nhân lỗi `VPC only` vs `Public internet access`; cách xử lý `customerID`, `TotalCharges` (`coerce`) và `LabelEncoder` tránh data leakage (`fit` chỉ trên `train.csv`); so sánh Quick build (`Accuracy 75.067%`, `F1 0.631`) với `LogisticRegression`/`XGBoost`/`RandomForest` trên Studio.
