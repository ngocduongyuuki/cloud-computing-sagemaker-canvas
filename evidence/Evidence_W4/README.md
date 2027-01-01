# Minh chứng Tuần 4 (`evidence/Evidence_W4/`)

Tất cả ảnh chụp và log của **Dương Thị Như Ngọc (`24110038`, Account ID `920570286709`, Region `us-east-1`)** ngày **`30/12/2026`** được lưu nguyên bản (không cắt, không che Account ID/Region/thời gian) theo quy ước tại [`evidence/README.md`](../README.md). Tuyệt đối không chứa AWS credentials (`aws_access_key_id`, `aws_secret_access_key`, `aws_session_token`).

## Danh mục minh chứng — Dương Thị Như Ngọc (`24110038`)

| File | Thời gian (GMT+7) | Dung lượng | Nội dung xác thực |
|---|---|---:|---|
| [`00-ngoc-w4-preflight-cli.txt`](00-ngoc-w4-preflight-cli.txt) | `2026-12-30 20:04:47` | `3.180 B` | Output CLI preflight: `sts get-caller-identity` (`920570286709`), `list-domains`/`describe-domain` (`d-vvsnvltoxhkh`, `PublicInternetOnly`), `user-24110038` `InService`, `list-apps: []`, S3 đủ `train.csv` / `test.csv` / `test_features.csv`. Timer mở phiên `03:55`, `Used $6.4 of $50`. |
| [`01-ngoc-w4-canvas-open.png`](01-ngoc-w4-canvas-open.png) | `2026-12-30 20:24:04` *(đồng hồ taskbar `8:24 PM`)* | `390.281 B` | Giao diện SageMaker Canvas Home (`default`) đã mở thành công (`us-east-1`). |
| [`02-ngoc-w4-standard-config.png`](02-ngoc-w4-standard-config.png) | `2026-12-30 20:25:55` *(đồng hồ taskbar `8:25 PM`)* | `141.265 B` | Cấu hình `telco_churn_24110038 Version 2` (clone từ V1): dataset `telco_train_24110038` (`5.634` dòng, `20` cột đã bỏ `customerID`), target `Churn` (`2 category prediction`), chọn chế độ **`Standard build`**. |
| [`02c-ngoc-w4-automl-job-summary.json`](02c-ngoc-w4-automl-job-summary.json) | `2026-12-30 20:52:55` | `7.014 B` | Output `aws sagemaker describe-auto-ml-job-v2` cho `Canvas1798637191074` (`Mode: ENSEMBLING`, `MaxCandidates: 100`, `Objective: Maximize F1`): `Completed` (`20:26:31 → 20:44:47`, **`1.096,1 s`**), `BestCandidate: WeightedEnsemble-L2-FULL-t10...`. |
| [`02d-ngoc-w4-versions-v1-v2-ready.png`](02d-ngoc-w4-versions-v1-v2-ready.png) | `2026-12-30 20:55:51` | `176.933 B` | Bảng Versions của `telco_churn_24110038`: `V2 Standard Ready (76.752%)` đặt cạnh `V1 Quick Ready (75.067%)`. |
| [`03-ngoc-w4-standard-metrics.png`](03-ngoc-w4-standard-metrics.png) | `2026-12-30 20:57:55` | `229.351 B` | Tab `Analyze → Advanced metrics` (validation nội bộ `1.127` dòng, Positive Class `Yes`): `F1 64.208%`, `Accuracy 76.752%`, `Precision 54.273%`, `Recall 78.595%`, `AUC-ROC 0.847`. |
| [`04-ngoc-w4-standard-confusion-matrix.png`](04-ngoc-w4-standard-confusion-matrix.png) | `2026-12-30 20:58:54` | `247.346 B` | Ma trận nhầm lẫn V2 (validation nội bộ `1.127` dòng): `TP=235 (20.9%)`, `FN=64 (5.7%)`, `FP=198 (17.6%)`, `TN=630 (55.9%)`. |
| [`05-ngoc-w4-standard-feature-importance.png`](05-ngoc-w4-standard-feature-importance.png) | `2026-12-30 20:56:55` | `280.696 B` | Column impact V2: `#1 tenure (23.921%)`, `#2 Contract (17.629%)`, `#3 InternetService (12.699%)`, `#4 TotalCharges (6.043%)`, `#5 TechSupport (4.808%)`. |
| [`06-ngoc-w4-standard-batch-done.png`](06-ngoc-w4-standard-batch-done.png) | `2026-12-30 21:03:07` | `223.477 B` | Batch prediction V2 hoàn tất (`Ready`) trên `telco_test_features_24110038` (`1.409` dòng): `batchInfer-telco_churn_24110038-telco_test_features_24110038-1798639247`. |
| [`07-ngoc-w4-metrics-comparison.json`](07-ngoc-w4-metrics-comparison.json) | `2026-12-30 21:03:38` | `5.544 B` | Kết quả chấm công bằng JSON trên đúng `1.409` dòng `data/test.csv` (`seed=42`, `CM sum=1.409`, `TP+FN=374`) giữa Quick V1, Standard V2, `LogisticRegression`, `RandomForest` (kèm tham chiếu Studio W2 của Vân và validation nội bộ `1.127` dòng). |
| [`07-ngoc-w4-metrics-comparison.txt`](07-ngoc-w4-metrics-comparison.txt) | `2026-12-30 21:03:38` | `1.973 B` | Bản tóm tắt dạng bảng của kết quả so sánh công bằng trên `test.csv` (`1.409` dòng). |
| [`07b-ngoc-w4-model-comparison-chart.png`](07b-ngoc-w4-model-comparison-chart.png) | `2026-12-30 21:03:39` | `194.341 B` | Biểu đồ cột 5 chỉ số & đường cong ROC trên `test.csv` (`1.409` dòng): Standard V2 đạt `AUC-ROC = 0.8431` cao nhất. |
| [`08-ngoc-w4-budget-after.png`](08-ngoc-w4-budget-after.png) | `2026-12-30 21:05:59` | `180.267 B` | Tab Learner Lab trước khi tắt: `AWS Status: Ready`, timer `02:51`, `Used $6.4 of $50` (trễ cập nhật AWS Budgets `8–12` giờ). |
| [`09-ngoc-w4-cost-cli.txt`](09-ngoc-w4-cost-cli.txt) | `2026-12-30 21:04:03` | `8.331 B` | Cost Explorer CLI (gọi 1 lần, `01–31/12/2026`, tổng `~$6.3510 USD`), CloudWatch log groups (`/aws/sagemaker/ProcessingJobs`, `/TrainingJobs`, `/studio`) và audit S3 (4/4 BPA `true`, `AES256`, tag `Project`/`Owner`, 3 CSV còn nguyên). |
| [`10-ngoc-w4-canvas-deleted.png`](10-ngoc-w4-canvas-deleted.png) | `2026-12-30 21:09:23` | `194.378 B` | Console `User details: user-24110038` (`9205-7028-6709`, `us-east-1`): `Spaces and Apps` hiển thị `default | Deleted | Canvas`. |
| [`10b-ngoc-w4-list-apps.txt`](10b-ngoc-w4-list-apps.txt) | `2026-12-30 21:07:31` | `749 B` | Output `aws sagemaker list-apps --region us-east-1` xác nhận `Canvas/default` ở trạng thái **`Deleted`** (`0` app chạy). |
| [`11-ngoc-w4-end-lab.png`](11-ngoc-w4-end-lab.png) | `2026-12-30 21:12:31` | `180.148 B` | Tab Learner Lab sau khi bấm **`End Lab`** (không bấm `Reset`): `AWS` đỏ, timer `00:00`, `Used $6.4 of $50`. |

*(Ghi chú: ảnh gốc chưa xóa `02b-ngoc-w4-standard-failed.png` do lỗi hiển thị frontend tạm lúc `20:40` đã được loại bỏ sau khi xác minh backend `Canvas1798637191074` hoàn tất `Completed`.)*

## Danh mục minh chứng — Nguyễn Thị Thuý Vân (`24110065`, Account ID `6828-6484-8789`) & Video demo chung

| File | Thời gian (GMT+7) | Dung lượng | Nội dung xác thực |
|---|---|---:|---|
| [`12-van-w4-02-voclabs-budget.png`](12-van-w4-02-voclabs-budget.png) | `2027-01-01` | `83.641 B` | Bộ đếm ngân sách VocLabs tài khoản `6828-6484-8789` (phiên kiểm tra Tuần 4: `Used $20.9` → `$21.3 of $50`). |
| [`13-van-w4-02-cost-explorer-final.png`](13-van-w4-02-cost-explorer-final.png) | `2027-01-01` | `136.657 B` | AWS Cost Explorer tài khoản `6828-6484-8789` kỳ `01/12/2026–01/01/2027` (hiển thị `$0.00` do giới hạn đồng bộ Learner Lab). |
| [`14-van-w4-03-sagemaker-no-apps.png`](14-van-w4-03-sagemaker-no-apps.png) | `2027-01-01` | `143.067 B` | Trang User profile `default-1796884646362` (`myDomain`) xác nhận `No apps` trước khi dọn cuối. |
| [`15-van-w4-03-s3-bucket-deleted.png`](15-van-w4-03-s3-bucket-deleted.png) | `2027-01-01` | `193.567 B` | Xác nhận đã Empty & xoá sạch S3 bucket `sagemaker-canvas-telco-24110065` (`us-east-1`). |
| [`16-van-w4-03-domain-deleting.png`](16-van-w4-03-domain-deleting.png) | `2027-01-01` | `163.946 B` | Xác nhận đã xoá space, user profile và gửi lệnh xoá Domain `myDomain` (`d-earow2pwojtj`, `Status: Deleting`, `HomeEfsFileSystem=Delete`). |
| [`demo_aws_full_vi.mp4`](demo_aws_full_vi.mp4) | `2027-01-01` | `11.247.587 B` (`10.73 MB`) | Video demo thực tế (`07:31`, `1920×1200`, `25 fps`, H.264) quay trên AWS Console & SageMaker Canvas tài khoản `9205-7028-6709` (`us-east-1`), đã che thanh tab Chrome/taskbar Windows và kèm 29 dòng Vietsub. |
