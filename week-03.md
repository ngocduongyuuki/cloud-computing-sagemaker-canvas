# Worklog & Báo cáo Tuần 3

- **Tuần:** 3 (từ 18/12 đến 25/12/2026 — hạn nộp 25/12/2026 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)
- **Thư mục minh chứng:** [evidence/Evidence_W3/](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/tree/main/evidence/Evidence_W3)

---

## Phần 1: Dương Thị Như Ngọc — MSSV: 24110038 (Vai trò A)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 19/12–23/12 | W2-09 & chuẩn bị W3: rà soát kết quả Tuần 2 của Vân (`Model_20261218_062850` V1 Quick build, notebook Studio `ml.t3.medium`), đọc tài liệu bảo mật/giám sát CloudWatch, Cost Explorer và lập checklist Tuần 3 | `2,5 giờ` *(ước tính)* | GitHub, tài liệu AWS | Đối chiếu trực tiếp trên `week-02.md` & commit `4c52eeb` | Xác nhận notebook đã hết merge conflict marker; ghi chú cần đối chiếu `Model_20261218_062850` V2 của Vân khi có file. |
| 24/12 | Preflight & W3-03 (Bảo mật S3/IAM): khởi động Lab, cập nhật CLI credentials (zero-leak), xác minh `AppNetworkAccessType: PublicInternetOnly`, kiểm tra 4 cờ Block Public Access, SSE-S3 `AES256`, tags `Project`/`Owner`, `LabRole`, `iam list-users: []` (`20:07–20:21 GMT+7`) | `1,0 giờ` | AWS CLI, S3, IAM, SageMaker (`us-east-1`) | [`00-ngoc-preflight-cli.txt`](evidence/Evidence_W3/00-ngoc-preflight-cli.txt), [`01-ngoc-domain-inservice.png`](evidence/Evidence_W3/01-ngoc-domain-inservice.png), [`11-ngoc-s3-security-tags.png`](evidence/Evidence_W3/11-ngoc-s3-security-tags.png), [`11b-ngoc-s3-properties-encryption-tags.png`](evidence/Evidence_W3/11b-ngoc-s3-properties-encryption-tags.png), [`12-ngoc-security-audit-cli.txt`](evidence/Evidence_W3/12-ngoc-security-audit-cli.txt); commit `dbe55fc` | Đủ 4 cờ BPA `true`, mã hoá `AES256` (`BucketKeyEnabled: true`), đúng 2 tag `Project=sagemaker-canvas-ml`, `Owner=24110038`; không tạo IAM user/role mới (`Users: []`). |
| 24/12 | W3-04 (CloudWatch) & W3-06 (Cost Explorer) & W3-05 (IaC): kiểm tra Log groups/metrics/alarms CloudWatch, kiểm tra chi phí Cost Explorer giai đoạn `17–24/12/2026`, chụp `Used $2.5 of $50` và validate `infra/s3-bucket.yaml` (`20:16–20:45 GMT+7`) | `1,0 giờ` | CloudWatch, Cost Explorer, CloudFormation (`us-east-1`) | [`13-ngoc-cloudwatch-metrics-logs.png`](evidence/Evidence_W3/13-ngoc-cloudwatch-metrics-logs.png), [`13b-ngoc-cloudwatch-cli.txt`](evidence/Evidence_W3/13b-ngoc-cloudwatch-cli.txt), [`14-ngoc-cost-explorer.png`](evidence/Evidence_W3/14-ngoc-cost-explorer.png), [`14b-ngoc-learner-lab-budget.png`](evidence/Evidence_W3/14b-ngoc-learner-lab-budget.png), [`14c-ngoc-cost-explorer-cli.txt`](evidence/Evidence_W3/14c-ngoc-cost-explorer-cli.txt), [`15-ngoc-iac-validate.txt`](evidence/Evidence_W3/15-ngoc-iac-validate.txt) | **IaC:** `aws cloudformation validate-template --template-body file://infra/s3-bucket.yaml` trên Windows lỗi giải mã UTF-8 (`exit=252` ở comment tiếng Việt dòng 1) → xác thực hợp lệ qua `boto3` UTF-8 (`exit=0`, `HTTPStatusCode: 200`). **CW:** có `/aws/sagemaker/studio` (`144.602 bytes`) + 3 log group Lambda mặc định; `AWS/SageMaker` metrics `[]`, alarms `[]`. **CE:** tổng `2,5298 USD`, trong đó phát sinh phí **Cost Explorer API `0,010000 USD`/lần gọi** (đã ngừng gọi lặp API CE). |
| 24/12 | W2-01, W2-02, W2-04 (SageMaker Canvas): mở Canvas `default`, import `train.csv` (`telco_train_24110038` V1, `21×5.634`), tạo `telco_churn_24110038` V1, bỏ chọn `customerID`, chạy **Quick build** (`20:35:50` → `~20:46:29`, ~10,5 phút), chụp Metrics, Confusion Matrix & Feature Importance (`20:25–20:51 GMT+7`) | `1,5 giờ` | SageMaker Canvas (`us-east-1`) | [`02-ngoc-canvas-home.png`](evidence/Evidence_W3/02-ngoc-canvas-home.png), [`03-ngoc-canvas-import-train.png`](evidence/Evidence_W3/03-ngoc-canvas-import-train.png), [`03b-ngoc-canvas-dataset-ready.png`](evidence/Evidence_W3/03b-ngoc-canvas-dataset-ready.png), [`04-ngoc-quick-build-config.png`](evidence/Evidence_W3/04-ngoc-quick-build-config.png), [`05-ngoc-quick-build-metrics.png`](evidence/Evidence_W3/05-ngoc-quick-build-metrics.png), [`06-ngoc-quick-build-confusion-matrix.png`](evidence/Evidence_W3/06-ngoc-quick-build-confusion-matrix.png), [`07-ngoc-quick-build-feature-importance.png`](evidence/Evidence_W3/07-ngoc-quick-build-feature-importance.png); commit `dbe55fc` | Nhập S3 URI có dấu `/` cuối bị `S3 Uri Invalid` → duyệt qua breadcrumb `Amazon S3`. Kết quả validation nội bộ `1.127` dòng (`Yes`): Acc `75.067%`, F1 `0.631` (`63.075%`), Prec `51.948%`, Recall `80.268%`, AUC-ROC `0.838`, `TP=240, FN=59, FP=222, TN=606`. Chưa bấm Standard build mới trên `24110038` (chờ xác nhận & đối chiếu V2 của Vân). |
| 24/12 | W2-05 & Dọn phiên Canvas / End Lab: import `test_features.csv` (`telco_test_features_24110038`, `20×1.409`), chạy Batch prediction (`batchInfer-...-1798120423`), tải CSV từ S3 về `outputs_notebook/`, **Log out Canvas**, xác nhận `Deleted` trên Console + CLI (`20:58:29`) và bấm **`End Lab`** (`21:22:01`, `Terminated`) (`20:53–21:22 GMT+7`) | `1,0 giờ` | SageMaker Canvas, S3, Learner Lab (`us-east-1`) | [`08-ngoc-batch-prediction-done.png`](evidence/Evidence_W3/08-ngoc-batch-prediction-done.png), [`16-ngoc-canvas-app-deleted.png`](evidence/Evidence_W3/16-ngoc-canvas-app-deleted.png), [`16b-ngoc-cleanup-list-apps.txt`](evidence/Evidence_W3/16b-ngoc-cleanup-list-apps.txt), [`17-ngoc-end-lab.png`](evidence/Evidence_W3/17-ngoc-end-lab.png) | Nút `Download` trong Canvas mở presigned URL bị `ERR_EMPTY_RESPONSE` → tải trực tiếp từ S3 (`s3://sagemaker-us-east-1-920570286709/Canvas/user-24110038/Inference/..._full_prediction.csv`, đủ `1.409` dòng). Log out sạch, Console & `list-apps` xác nhận `Canvas/default` **`Deleted`**, đã bấm `End Lab` (`AWS Status: Terminated`, không bấm `Reset`). |
| 24/12 | W2-06/W2-07 & W3-01 & W3-08: chấm công bằng trên đúng `1.409` dòng `test.csv` (Canvas Quick build vs `LogisticRegression` & `RandomForestClassifier` chạy Local Python + đối chiếu Studio W2 của Vân), vẽ biểu đồ/ROC, rà soát credentials & viết báo cáo `week-03.md` (`20:58–21:10 GMT+7`) | `1,5 giờ` | Local Python, Git | [`09-ngoc-model-comparison.png`](evidence/Evidence_W3/09-ngoc-model-comparison.png), [`10-ngoc-metrics-comparison.txt`](evidence/Evidence_W3/10-ngoc-metrics-comparison.txt), [`10-ngoc-metrics-comparison.json`](evidence/Evidence_W3/10-ngoc-metrics-comparison.json), [`evidence/Evidence_W3/README.md`](evidence/Evidence_W3/README.md); commit `dbe55fc` | Lưu ý cột `probability` trong CSV Canvas là xác suất của **lớp được dự đoán**, đã chuyển về `P(Yes)` trước khi tính `AUC-ROC`. Đã kiểm tra merge theo `customerID` (khớp đủ `1.409/1.409` dòng). |
| **Tổng (Ngọc)** | *(gồm giờ thực hành có log/ảnh/CLI và giờ chuẩn bị, đối chiếu & viết báo cáo ước tính)* | **`8,5 giờ`** | | | |

### Bảng so sánh mô hình công bằng trên đúng `test.csv` (`1.409` dòng, `seed = 42`)

*(Phân biệt rõ: **Validation nội bộ của Canvas** là 20% holdout từ `train.csv` = `1.127` dòng, KHÔNG phải `test.csv`. Ba mô hình tự viết của Ngọc ở lượt này chạy trên **Local Python** theo đúng pipeline `notebooks/custom_model_comparison.ipynb`; `XGBoost` chưa cài ở local nên đối chiếu thêm kết quả Studio `ml.t3.medium` Tuần 2 của Vân.)*

| Mô hình | Môi trường / Tập đánh giá | Accuracy | Precision | Recall | F1 | AUC-ROC | Thời gian train | Confusion Matrix (`TN/FP/FN/TP`) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **Canvas Quick build (`telco_churn_24110038` V1 — Ngọc)** | AWS SageMaker Canvas (`test.csv`, `1.409` dòng qua Batch prediction) | `0.7587` | `0.5309` | **`0.7807`** | **`0.6320`** | `0.8372` | `~639 s` | `777 / 258 / 82 / 292` |
| **`LogisticRegression`** | Local Python (`test.csv`, `1.409` dòng) | **`0.8055`** | **`0.6572`** | `0.5588` | `0.6040` | **`0.8419`** | **`0.162 s`** | `926 / 109 / 165 / 209` |
| **`RandomForestClassifier`** | Local Python (`test.csv`, `1.409` dòng) | `0.7786` | `0.6062` | `0.4733` | `0.5315` | `0.8171` | `0.797 s` | `920 / 115 / 197 / 177` |
| `XGBoost` *(tham chiếu W2 Vân)* | SageMaker Studio `ml.t3.medium` (`test.csv`, `1.409` dòng) | `0.7864` | — | — | `0.5657` | `0.8310` | `0.335 s` | — |
| `Model_20261218_062850` V2 (**Standard build — Vân**) | SageMaker Canvas | **Chờ dữ liệu từ Vân** | — | — | — | — | — | — |

> **Nhận xét ngắn (`W3-01`):** Trên cùng `1.409` dòng `test.csv`, Canvas Quick build đạt **F1 (`0.6320`) và Recall (`0.7807`) cao nhất** (phù hợp bài toán giữ chân khách hàng khi ưu tiên bắt đúng khách rời bỏ `Yes` bằng cách hạ ngưỡng phân loại dưới `0,5`), nhưng độ chính xác tổng thể và Precision thấp hơn do tăng cảnh báo nhầm (`FP=258`). Ngược lại, **`LogisticRegression` đạt Accuracy (`0.8055`), Precision (`0.6572`) và AUC-ROC (`0.8419`) cao nhất** với thời gian huấn luyện cực nhanh (`0.162 s` so với `~639 s` của Quick build). *(Điểm validation nội bộ `1.127` dòng của Quick build: Accuracy `75.067%`, Precision `51.948%`, Recall `80.268%`, F1 `63.075%`, AUC-ROC `0.838`, `TP=240, FN=59, FP=222, TN=606` — rất nhất quán với `test.csv`.)*

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| *Chờ dữ liệu từ Vân* | Cập nhật kết quả `Model_20261218_062850` Version 2 (Standard build — W2-03), phân tích biểu đồ đặc trưng & lỗi (`W3-02`), cập nhật sơ đồ cuối nếu thay đổi (`W3-07`) và worklog Tuần 3 | — | — | — | Giữ nguyên số liệu Tuần 2 (`Quick build` 1.127 dòng: Acc `75,067%`, F1 `0,631`, AUC `0,838`; Studio `LogisticRegression`: Acc `0,8055`, AUC `0,8419`). |
| **Tổng (Vân)** | | **Chờ dữ liệu từ Vân** | | | |

---

## Phần AI hỗ trợ trong tuần (tóm tắt, bản đầy đủ ở `docs/10-AI_USAGE_DECLARATION.md`)

| Thành viên | Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|---|
| Dương Thị Như Ngọc (`24110038`) | Gemini | `Gemini (web)` | W3-01, W3-03..W3-08 (24/12): Lập prompt/kịch bản tự động hoá thao tác Tuần 3, rà soát cấu trúc báo cáo & quy tắc bảo mật | Lập kế hoạch/kịch bản kiểm thử, thu thập minh chứng Tuần 3 và tổng hợp `week-03.md` | Tự kiểm tra toàn bộ số liệu trực tiếp trên AWS Console/CLI, kiểm chứng ảnh gốc, rà `git status` và tự duyệt commit/push. |

---

## Phiên AWS trong tuần

| Thành viên | Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|---|
| Dương Thị Như Ngọc (`24110038`) | `24/12/2026: 20:08:19 – 21:22:01 GMT+7` *(đã bấm `End Lab`, timer về `00:00`, `AWS Status: Terminated`)* | `us-east-1` | Preflight CLI (`d-vvsnvltoxhkh`, `PublicInternetOnly`), S3/IAM audit, CloudWatch, Cost Explorer, IaC validate, Canvas `W2-01` → `W2-05` (`telco_churn_24110038` V1 Quick build + Batch prediction `1.409` dòng), tải CSV từ S3 | Learner Lab: **`Used $2.5 of $50`** *(ghi nhận lúc tắt `21:22 GMT+7`, bộ đếm Learner Lab thường trễ ~8–12 giờ)*. Cost Explorer CLI (`17–24/12/2026` lúc `20:20 GMT+7`): **`2,5298 USD`** (`SageMaker: 2,517107 USD`, `Cost Explorer API: 0,010000 USD`, `S3: 0,002429 USD`, `CloudWatch: 0,000240 USD`, `KMS: 0,000009 USD`). | Đã Log out Canvas, xác nhận `Canvas/default` **`Deleted`** lúc `20:58:29 GMT+7` trên Console ([`16-ngoc-canvas-app-deleted.png`](evidence/Evidence_W3/16-ngoc-canvas-app-deleted.png)) & CLI (`16b-ngoc-cleanup-list-apps.txt`, kiểm tra lại lúc `21:20:56 GMT+7` vẫn `0` app chạy), đã bấm **`End Lab`** ([`17-ngoc-end-lab.png`](evidence/Evidence_W3/17-ngoc-end-lab.png), không bấm `Reset`); giữ nguyên Domain/Profile/S3 cho Tuần 4. |
| Nguyễn Thị Thuý Vân (`24110065`) | *Chờ dữ liệu từ Vân* | `us-east-1` | — | — | — |

---

## Review chéo (`W2-09`)

- **Ngọc (`24110038`) review phần Tuần 2 của Vân (`24110065`):**
  - Đã đối chiếu lại dataset tách sẵn (`train.csv` `5.634`, `test.csv` `1.409`, `test_features.csv` `1.409`, seed `42`), commit `4c52eeb` đã gỡ sạch merge conflict markers ở `notebooks/custom_model_comparison.ipynb`, `01-w1-04-split-check.txt`, `evidence/Evidence_W2/README.md`.
  - Kết quả Quick build trên tài khoản Ngọc (`telco_churn_24110038` V1) **khớp hoàn toàn** với Quick build Tuần 2 của Vân (cùng validation `1.127` dòng: `Acc=75.067%`, `F1=0.631`, `AUC-ROC=0.838`, `TP=240, FN=59, FP=222, TN=606`), chứng minh tính tái lập cao của dataset seed `42`.
  - Kết quả `LogisticRegression` Local Python của Ngọc (`Acc=0.8055`, `F1=0.6040`, `AUC=0.8419`) cũng khớp hoàn toàn với kết quả Studio `ml.t3.medium` Tuần 2 của Vân.
  - Cần bổ sung từ Vân: kết quả hoàn tất của `Model_20261218_062850` Version 2 (`Standard build`) để đưa vào bảng so sánh cuối ở Tuần 4.
- **Vân (`24110065`) review phần Tuần 2–3 của Ngọc (`24110038`):** *Chờ dữ liệu từ Vân.*

---

## Blocker và kế hoạch tuần sau (chung)

- **Vấn đề và nguyên nhân đã xác minh:**
  - `aws cloudformation validate-template --template-body file://infra/s3-bucket.yaml` trên Windows AWS CLI báo lỗi giải mã UTF-8 (`exit=252`) do comment tiếng Việt dòng 1; đã xác minh template hợp lệ bằng `boto3` UTF-8 (`HTTPStatusCode: 200`).
  - Gọi API Cost Explorer (`aws ce get-cost-and-usage`) phát sinh phí **`$0.01`/lần gọi** (ghi nhận thực tế trên Cost Explorer ngày `18/12/2026`), cần hạn chế gọi lặp.
  - Nút `Download` trong Canvas mở presigned URL tới `sagemaker-us-east-1-920570286709.s3.amazonaws.com` bị `ERR_EMPTY_RESPONSE` trên trình duyệt → đã tải trực tiếp bằng `aws s3 cp` (an toàn, đủ `1.409` dòng).
  - Trong CSV Batch prediction của Canvas, cột `probability` là xác suất của **lớp được dự đoán** (không phải luôn là `P(Yes)`) → đã chuẩn hoá `p_yes = prob` nếu predicted=`Yes`, `1 - prob` nếu predicted=`No` trước khi tính `AUC-ROC`.
  - Nhập S3 URI có dấu `/` cuối trong Canvas báo `S3 Uri Invalid` → duyệt trực tiếp qua breadcrumb `Amazon S3`.
  - CloudWatch: có `/aws/sagemaker/studio` (`144.602 bytes`) và 3 log group Lambda mặc định; không thấy metrics trong namespace `AWS/SageMaker` và chưa có CloudWatch Alarm nào (`[]`) vì Canvas chạy serverless managed nội bộ.
- **Đã thử gì, kết quả:**
  - Hoàn tất trọn vẹn `W2-01` → `W2-05` trên tài khoản `24110038`, chấm công bằng trên `1.409` dòng `test.csv` (`W2-06/07`, `W3-01`), audit S3/IAM (`W3-03`), CloudWatch (`W3-04`), validate CloudFormation (`W3-05`), Cost Explorer (`W3-06`), Log out Canvas sạch (`Deleted`).
- **Task tiếp theo (Tuần 4 — hạn `15:00 ngày 01/01/2027`):**
  - Chốt quyết định có cần chạy thêm `Standard build` trên `24110038` hay lấy kết quả `Model_20261218_062850` V2 của Vân để tích hợp vào bảng so sánh cuối.
  - Chạy tổng kiểm thử `TC01–TC12` (`W4-01`), báo cáo chi phí cuối cùng (`W4-02`), dọn sạch toàn bộ tài nguyên AWS sau khi lưu đủ minh chứng (`W4-03`).
  - Hoàn thiện báo cáo cuối `15–30` trang + sơ đồ cuối (`W4-04`), quay video demo `≤ 10` phút có cả 2 thành viên nói (`W4-05`), luyện vấn đáp (`W4-06`) và đóng gói nộp (`W4-07`).
- **Kiến thức giải thích khi vấn đáp:**
  - Vì sao `Canvas Quick build` thắng `F1` (`0.6320` vs `0.6040`) và `Recall` (`0.7807` vs `0.5588`) nhưng `LogisticRegression` thắng `Accuracy` (`0.8055` vs `0.7587`), `Precision` (`0.6572` vs `0.5309`) và `AUC-ROC` (`0.8419` vs `0.8372`).
  - Sự khác biệt giữa validation nội bộ của Canvas (`1.127` dòng = 20% `train.csv`) và đánh giá công bằng trên tập `test.csv` độc lập (`1.409` dòng), cùng cách quy đổi cột `probability` sang `P(Yes)`.
  - Ý nghĩa phí **Cost Explorer API `$0.01`/lần**, độ trễ cập nhật AWS Budgets `8–12` giờ, và lý do phải `Log out` Canvas + kiểm tra `list-apps` trạng thái `Deleted`.
