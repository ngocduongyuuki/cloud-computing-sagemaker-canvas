# Minh chứng Tuần 3 (`evidence/Evidence_W3/`)

Thư mục lưu ảnh chụp màn hình gốc (không che, không cắt, không chỉnh sửa) và log CLI minh chứng cho Tuần 3 (`W2-01` → `W2-07`, `W3-01` → `W3-08`).

## Quy tắc chụp và lưu ảnh (theo rubric)
- Chụp toàn màn hình hoặc khung cửa sổ rõ nét, giữ nguyên bản **không cắt (crop), không vẽ che, không chỉnh sửa**, thấy rõ **Account ID (`920570286709`), Region (`us-east-1`), ngày/giờ, tên bucket/model và trạng thái**.
- **Tuyệt đối không** chụp màn hình hoặc lưu bất kỳ credentials, `aws_access_key_id`, `aws_secret_access_key`, `aws_session_token`, file `.pem`/`.ppk`, mật khẩu hoặc presigned URL vào thư mục này.
- Gắn link trực tiếp tới từng ảnh/log trong `evidence/Evidence_W3/` vào `week-03.md`.

## Danh sách ảnh & log minh chứng — Dương Thị Như Ngọc (`24110038`)

| # | Tên file | Mốc giờ (GMT+7, 24/12/2026) | Nội dung minh chứng |
|---:|---|---|---|
| 0 | `00-ngoc-preflight-cli.txt` | `20:15` | Log CLI preflight: `sts get-caller-identity` (`920570286709`), `list-domains`, `describe-domain` (`d-vvsnvltoxhkh`, `InService`, **`AppNetworkAccessType: PublicInternetOnly`**), `list-user-profiles` (`user-24110038`), `list-apps` (`[]`). |
| 1 | `01-ngoc-domain-inservice.png` | `20:17` | AWS Console `Domains (1)` (`us-east-1`) xác nhận `myDomain-24110038` (`d-vvsnvltoxhkh`) đạt `InService`. |
| 2 | `02-ngoc-canvas-home.png` | `20:25` | Màn hình Home Amazon SageMaker Canvas (`us-east-1`, app `default`). |
| 3 | `03-ngoc-canvas-import-train.png` | `20:30` | `W2-01`: Import preview `train.csv` từ `s3://sagemaker-canvas-24110038-w2/data/` vào dataset `telco_train_24110038`. |
| 3b | `03b-ngoc-canvas-dataset-ready.png` | `20:31` | `W2-01`: Danh sách Datasets xác nhận `telco_train_24110038` V1 (`21 x 5,634`, `118,314 cells`, `Ready`). |
| 4 | `04-ngoc-quick-build-config.png` | `20:35` | `W2-02`: Cấu hình `telco_churn_24110038` V1 — target `Churn` (`2 category prediction`), `Model recipe: Drop column customerID` (`20 cols x 5,634 rows`), chọn `Quick build`. |
| 5 | `05-ngoc-quick-build-metrics.png` | `20:47` | `W2-02`: Tab Overview sau `Quick build` (`Ready`, ~10,5 phút): Accuracy `75.067%`, F1 `0.631` (validation nội bộ `1.127` dòng) + biểu đồ Column impact. |
| 6 | `06-ngoc-quick-build-confusion-matrix.png` | `20:51` | `W2-04`: Tab Advanced metrics & Confusion Matrix (Positive Class: `Yes`): F1 `63.075%`, Accuracy `75.067%`, Precision `51.948%`, Recall `80.268%`, AUC-ROC `0.838`; `TP=240, FN=59, FP=222, TN=606` (`1.127` dòng validation nội bộ). |
| 7 | `07-ngoc-quick-build-feature-importance.png` | `20:47` | `W2-04`: Full-screen Column impact (19 feature sau khi bỏ `customerID`): top `Contract` (`27.021%`), `tenure` (`14.136%`), `InternetService` (`9.282%`), `PaymentMethod` (`7.111%`), `MonthlyCharges` (`6.286%`), `TotalCharges` (`5.661%`). |
| 8 | `08-ngoc-batch-prediction-done.png` | `20:55` | `W2-05`: Job Batch prediction `batchInfer-telco_churn_24110038-telco_test_features_24110038-1798120423` trên `1,409` dòng `test_features.csv` đạt `Ready`. |
| 9 | `09-ngoc-model-comparison.png` | `20:58` | `W2-07` / `W3-01`: Biểu đồ cột & ROC curve so sánh Canvas Quick build (Ngọc V1) với `LogisticRegression` và `RandomForestClassifier` (Local Python) trên cùng `1.409` dòng `test.csv`. |
| 10 | `10-ngoc-metrics-comparison.txt` | `20:58` | `W2-07` / `W3-01`: Bảng text tổng hợp chỉ số trên `test.csv` (`1.409` dòng), phân biệt validation nội bộ `1.127` dòng & đối chiếu Studio W2 của Vân; ghi `Chờ dữ liệu từ Vân` cho Standard build V2. |
| 10b | `10-ngoc-metrics-comparison.json` | `20:58` | `W2-07` / `W3-01`: Dữ liệu JSON chuẩn hoá của bảng so sánh & top 10 Column impact. |
| 11 | `11-ngoc-s3-security-tags.png` | `20:19` | `W3-03`: AWS Console S3 `sagemaker-canvas-24110038-w2` tab Permissions (`Block all public access` ON). |
| 11b | `11b-ngoc-s3-properties-encryption-tags.png` | `20:21` | `W3-03`: Ảnh full-page S3 tab Properties (Default encryption SSE-S3 `AES256`, Tags `Project`/`Owner`). |
| 12 | `12-ngoc-security-audit-cli.txt` | `20:16` | `W3-03`: Log CLI kiểm tra S3 BPA (4 cờ `true`), SSE-S3 (`AES256`, `BucketKeyEnabled: true`), tagging (`Project=sagemaker-canvas-ml`, `Owner=24110038`), `s3 ls data/`, `LabRole`, và `iam list-users` (`[]`). |
| 13 | `13-ngoc-cloudwatch-metrics-logs.png` | `20:25` | `W3-04`: AWS Console CloudWatch Log groups (`us-east-1`). |
| 13b | `13b-ngoc-cloudwatch-cli.txt` | `20:20` | `W3-04`: Log CLI CloudWatch — có `/aws/sagemaker/studio` (`144,602 bytes`) và 3 log group Lambda mặc định; `AWS/SageMaker` metrics `[]`, alarms `[]`. |
| 14 | `14-ngoc-cost-explorer.png` | `20:37` | `W3-06`: AWS Console Cost Explorer (`us-east-1`, xác nhận tài khoản có quyền xem Cost Explorer). |
| 14b | `14b-ngoc-learner-lab-budget.png` | `20:45` | `W3-06`: Tab `Launch AWS Academy Learner Lab` (`AWS` xanh, timer phiên, `Used $2.5 of $50`). |
| 14c | `14c-ngoc-cost-explorer-cli.txt` | `20:20` | `W3-06`: Log CLI Cost Explorer `2026-12-17..2026-12-25` (tổng `2.5298 USD`, trong đó SageMaker `2.517107 USD`, Cost Explorer API `0.010000 USD`, S3 `0.002429 USD`, CloudWatch `0.000240 USD`, KMS `0.000009 USD`). |
| 15 | `15-ngoc-iac-validate.txt` | `20:16` | `W3-05`: Log kiểm chứng `infra/s3-bucket.yaml` — lỗi encoding UTF-8 trên Windows CLI `file://` (`exit=252` ở comment tiếng Việt dòng 1) và xác nhận hợp lệ qua `boto3` UTF-8 (`exit=0`, `HTTPStatusCode: 200`). |
| 16 | `16-ngoc-canvas-app-deleted.png` | `20:58` | Dọn phiên: AWS Console `User details: user-24110038` xác nhận app `Canvas/default` đã chuyển `Deleted` sau khi Log out. |
| 16b | `16b-ngoc-cleanup-list-apps.txt` | `20:58` | Dọn phiên: Log CLI `aws sagemaker list-apps --region us-east-1` xác nhận `Canvas/default` ở trạng thái **`Deleted`** (0 app đang chạy). |
| 17 | `17-ngoc-end-lab.png` | `21:22` | Kết thúc phiên: Tab `Launch AWS Academy Learner Lab` sau khi bấm **`End Lab`** (`Yes`, không bấm `Reset`) — `AWS` chấm đỏ (`AWS Status: Terminated` / `Lab terminated`), timer `00:00`, `Used $2.5 of $50`, đồng hồ taskbar `9:22 PM 12/24/2026`. |

## Minh chứng tài khoản `24110065` (Nguyễn Thị Thuý Vân)
- *Chờ dữ liệu từ Vân (kết quả `Model_20261218_062850` Version 2 Standard build và các minh chứng Tuần 3).*
