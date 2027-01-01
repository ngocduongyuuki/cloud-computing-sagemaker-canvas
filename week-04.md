# Worklog & Báo cáo Tuần 4

- **Tuần:** 4 (từ 25/12/2026 đến 01/01/2027 — hạn nộp 01/01/2027 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)
- **Thư mục minh chứng:** [evidence/Evidence_W4/](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/tree/main/evidence/Evidence_W4)

---

## Phần 1: Dương Thị Như Ngọc — MSSV: 24110038 (Vai trò A)

*(Theo góp ý của GVHD sau Tuần 3, bảng worklog dưới đây tách bạch rõ **Giờ trong AWS Lab (kèm cửa sổ thời gian GMT+7 thực tế)** và **Giờ làm local / viết code / soạn báo cáo**.)*

| Ngày | Công việc đã làm (kèm Task ID) | Giờ trong Lab (cửa sổ GMT+7) | Giờ local / code / báo cáo | Dịch vụ / tài nguyên AWS | Minh chứng (file / link) | Vấn đề gặp & cách xử lý |
|---|---|---:|---:|---|---|---|
| 30/12/2026 | **Đồng bộ Git & chuẩn bị môi trường:** kiểm tra `week-03.md` trùng `origin/main` (`d6cc638`), pull fast-forward `main` (giữ nguyên `week-02.md`), tạo thư mục `evidence/Evidence_W4/` và viết sẵn script chụp màn hình (`outputs_notebook/grab_aws_window.py`) & script chấm công bằng (`outputs_notebook/evaluate_w4_comparison.py`) | `0,0 giờ` *(ngoài Lab)* | `0,5 giờ` | Git local, Python | `git log` (`d6cc638`); script local trong `outputs_notebook/` *(đã `.gitignore`)* | Tách riêng file tạm vào `outputs_notebook/` và `_raw_screenshots_local/` để không lọt credentials/file thừa lên Git. |
| 30/12/2026 | **Preflight CLI & Safety Gate (`W4-01`):** mở phiên Lab (timer `03:55`, `Used $6.4 of $50`), cập nhật AWS CLI credentials (zero-leak qua clipboard rồi xóa ngay), kiểm tra `sts get-caller-identity`, `describe-domain` (`d-vvsnvltoxhkh`), `list-user-profiles`, `list-apps` và 3 CSV trên S3 | `0,15 giờ` (`20:01–20:05`, nối tiếp chờ mở Canvas) | — | AWS CLI, STS, SageMaker AI, S3 (`us-east-1`) | [`00-ngoc-w4-preflight-cli.txt`](evidence/Evidence_W4/00-ngoc-w4-preflight-cli.txt) (`20:04:47`) | Đủ toàn bộ điều kiện an toàn: timer `03:55 ≥ 2h30`, chi phí `$6.4 < $35`, `AppNetworkAccessType: PublicInternetOnly`, đủ `train.csv` / `test.csv` / `test_features.csv`. |
| 30/12/2026 | **`W4-01` SageMaker Canvas Standard build (V2):** mở Canvas `default` (`20:20:30` tạo → `20:23:55 InService`), clone V1 → V2 (`telco_churn_24110038`, dataset `telco_train_24110038` `5.634` dòng, `20` cột đã bỏ `customerID`, target `Churn`), chạy **Standard build** (`Canvas1798637191074`, `20:26:31 → 20:44:47` = `18m 16s`), chụp Versions V1–V2, Metrics, Confusion Matrix & Column impact | `0,65 giờ` (`20:20–20:59`, trong đó `20:26–20:44` chạy train nền) | — | SageMaker Canvas, AutoML V2 (`us-east-1`) | [`01-ngoc-w4-canvas-open.png`](evidence/Evidence_W4/01-ngoc-w4-canvas-open.png) (`20:24`), [`02-ngoc-w4-standard-config.png`](evidence/Evidence_W4/02-ngoc-w4-standard-config.png) (`20:25`), [`02c-ngoc-w4-automl-job-summary.json`](evidence/Evidence_W4/02c-ngoc-w4-automl-job-summary.json) (`20:52`), [`02d-ngoc-w4-versions-v1-v2-ready.png`](evidence/Evidence_W4/02d-ngoc-w4-versions-v1-v2-ready.png) (`20:55`), [`03-ngoc-w4-standard-metrics.png`](evidence/Evidence_W4/03-ngoc-w4-standard-metrics.png) (`20:57`), [`04-ngoc-w4-standard-confusion-matrix.png`](evidence/Evidence_W4/04-ngoc-w4-standard-confusion-matrix.png) (`20:58`), [`05-ngoc-w4-standard-feature-importance.png`](evidence/Evidence_W4/05-ngoc-w4-standard-feature-importance.png) (`20:56`) | **Lỗi hiển thị UI:** lúc `20:40`, Canvas frontend hiện `"Model building failed:"` (trống sau dấu `:`), nhưng CLI `describe-auto-ml-job-v2` xác nhận backend job `Canvas1798637191074` vẫn `InProgress` khỏe mạnh và đã hoàn tất `Completed` lúc `20:44:47` (đã xóa ảnh lỗi UI tạm `02b`). |
| 30/12/2026 | **`W4-01`, `W4-02`, `W4-03` Batch prediction, Chi phí & Dọn phiên:** chạy Batch prediction trên `telco_test_features_24110038` (`1.409` dòng, `21:00:48 → Ready 21:02:45`), tải CSV từ S3 (`21:03`), kiểm tra Cost Explorer (gọi 1 lần) / CloudWatch / S3 (`21:04–21:06`), **Log out Canvas** (`21:06:51`, `Deleted` lúc `21:07:31`), bấm **`End Lab`** (`21:09:52`, `Lab terminated` `00:00` lúc `21:12:31`) | `0,40 giờ` (`21:00–21:12:31`) | — | SageMaker Canvas, S3, Cost Explorer, CloudWatch, Learner Lab | [`06-ngoc-w4-standard-batch-done.png`](evidence/Evidence_W4/06-ngoc-w4-standard-batch-done.png) (`21:03`), [`08-ngoc-w4-budget-after.png`](evidence/Evidence_W4/08-ngoc-w4-budget-after.png) (`21:05`), [`09-ngoc-w4-cost-cli.txt`](evidence/Evidence_W4/09-ngoc-w4-cost-cli.txt) (`21:04`), [`10-ngoc-w4-canvas-deleted.png`](evidence/Evidence_W4/10-ngoc-w4-canvas-deleted.png) (`21:09`), [`10b-ngoc-w4-list-apps.txt`](evidence/Evidence_W4/10b-ngoc-w4-list-apps.txt) (`21:07:31`), [`11-ngoc-w4-end-lab.png`](evidence/Evidence_W4/11-ngoc-w4-end-lab.png) (`21:12:31`) | Tải CSV trực tiếp bằng `aws s3 cp` (tránh lỗi presigned URL trên trình duyệt). Không bấm `Reset`; giữ nguyên Domain/UserProfile/S3 phục vụ video demo. |
| 30/12/2026 | **`W4-01` Chấm công bằng & `W4-07` Báo cáo/Kiểm tra:** chạy `evaluate_w4_comparison.py` chấm `Quick V1` vs `Standard V2` vs `LogisticRegression` & `RandomForest` trên đúng `1.409` dòng `test.csv` (`CM sum=1.409`, `TP+FN=374`), cập nhật `week-04.md`, `docs/10-AI_USAGE_DECLARATION.md`, `evidence/Evidence_W4/README.md`, quét bảo mật & link | `0,0 giờ` *(ngoài Lab)* | `0,8 giờ` | Local Python, Git/Markdown | [`07-ngoc-w4-metrics-comparison.json`](evidence/Evidence_W4/07-ngoc-w4-metrics-comparison.json), [`07-ngoc-w4-metrics-comparison.txt`](evidence/Evidence_W4/07-ngoc-w4-metrics-comparison.txt), [`07b-ngoc-w4-model-comparison-chart.png`](evidence/Evidence_W4/07b-ngoc-w4-model-comparison-chart.png), [`evidence/Evidence_W4/README.md`](evidence/Evidence_W4/README.md) | Quy đổi cột `probability` của Canvas sang `P(Churn=='Yes')` trước khi tính `AUC-ROC`. Kiểm tra `0` secret hit, `0` conflict, `0` link gãy. |
| **Tổng (Ngọc — phiên `30/12`)** | *Tách rõ cửa sổ thực trong Lab (`~20:01–21:12:31 GMT+7`, tổng `1,20 giờ` thao tác/chờ trên Lab) và `1,30 giờ` local/báo cáo* | **`1,20 giờ`** | **`1,30 giờ`** | | **Tổng cộng phiên `30/12`: `2,50 giờ`** *(còn phần báo cáo cuối `15–30` trang, video demo & dọn dẹp cuối cùng trước `01/01/2027 15:00` sẽ bổ sung sau)* | |

> **Giải trình bổ sung tách giờ Tuần 3 của Ngọc (`24110038`, theo góp ý GVHD):** Trong báo cáo [`week-03.md`](week-03.md), tổng **`8,5 giờ`** bao gồm:
> - **Giờ thực tế trong AWS Learner Lab (ngày `24/12/2026`):** cửa sổ **`20:08:19 – 21:22:01 GMT+7`** (**`~1,25 giờ` trong Lab**), đã kiểm chứng qua log CLI và ảnh `00` → `17-ngoc-end-lab.png`.
> - **Giờ ngoài Lab (chuẩn bị, code local & báo cáo):** **`~7,25 giờ`** (gồm `2,5 giờ` rà soát kết quả Tuần 2 của Vân & đọc tài liệu CloudWatch/CE ngày `19–23/12`, cộng phần viết/chạy script đánh giá local, vẽ biểu đồ, kiểm tra bảo mật & tổng hợp báo cáo `week-03.md`).

---

### Kết quả `Standard build` (V2) & So sánh công bằng trên `test.csv` (`1.409` dòng, `seed = 42`)

#### 1. So sánh Validation nội bộ của SageMaker Canvas (`1.127` dòng = 20% holdout từ `train.csv` — **KHÔNG phải `test.csv`**)

| Phiên bản model (`telco_churn_24110038`) | Build / AutoML job | Accuracy | Precision | Recall | F1 *(opt. metric)* | AUC-ROC | Thời gian train | Confusion Matrix (`TP/FN/FP/TN`) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **V1 — Quick build (Tuần 3)** | Quick (`Canvas1798119364488`) | `75.067%` | `51.948%` | **`80.268%`** | `0.6308` (`63.075%`) | `0.8380` | `~639 s` | `240 / 59 / 222 / 606` |
| **V2 — Standard build (Tuần 4)** | Standard (`Canvas1798637191074`, `ENSEMBLING`, `WeightedEnsemble-L2-FULL-t10`) | **`76.752%`** | **`54.273%`** | `78.595%` | **`0.6421`** (`64.208%`) | **`0.8473`** (`0.847`) | `1.096,1 s` (`18m 16s`) | `235 / 64 / 198 / 630` |

> **Dịch chuyển Column impact giữa Quick V1 và Standard V2:** Trong Quick V1, Top 3 đặc trưng là `Contract` (`27.021%`), `tenure` (`14.136%`), `InternetService` (`9.282%`). Trong Standard V2 (`WeightedEnsemble-L2-FULL-t10`), thứ hạng đổi thành **`tenure` (`23.921%`)**, **`Contract` (`17.629%`)**, **`InternetService` (`12.699%`)**, **`TotalCharges` (`6.043%`)**, **`TechSupport` (`4.808%`)**, **`MonthlyCharges` (`4.444%`)**, `StreamingMovies` (`4.427%`), `OnlineSecurity` (`4.276%`), `PaperlessBilling` (`3.935%`), `StreamingTV` (`3.837%`).

#### 2. Bảng so sánh công bằng trên đúng tập độc lập `data/test.csv` (`1.409` dòng, `374` dòng `Churn = Yes`, `CM sum = 1.409`)

*(Tất cả mô hình dùng cùng seed `42`, loại `customerID`, ép `TotalCharges` sang số và xử lý `8` ô trống `train` / `3` ô trống `test`. Cột `probability` của Canvas là xác suất của **lớp được dự đoán**, đã quy đổi về `P(Churn == 'Yes')` trước khi tính `AUC-ROC`.)*

| Mô hình | Môi trường / Tập đánh giá | Accuracy | Precision | Recall | F1 | AUC-ROC | Thời gian train | Confusion Matrix (`TN/FP/FN/TP`) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **Canvas Quick build (`V1`, W3 — Ngọc)** | AWS SageMaker Canvas (`test.csv`, `1.409` dòng Batch) | `0.7587` | `0.5309` | **`0.7807`** | **`0.6320`** | `0.8372` | `639,0 s` | `777 / 258 / 82 / 292` |
| **Canvas Standard build (`V2`, W4 — Ngọc)** | AWS SageMaker Canvas (`test.csv`, `1.409` dòng Batch) | `0.7637` | `0.5397` | `0.7460` | `0.6263` | **`0.8431`** | `1.096,1 s` | `797 / 238 / 95 / 279` |
| **`LogisticRegression` (Ngọc)** | Local Python (`test.csv`, `1.409` dòng) | **`0.8055`** | **`0.6572`** | `0.5588` | `0.6040` | `0.8419` | **`0,158 s`** | `926 / 109 / 165 / 209` |
| **`RandomForestClassifier` (Ngọc)** | Local Python (`test.csv`, `1.409` dòng) | `0.7786` | `0.6062` | `0.4733` | `0.5315` | `0.8171` | `0,728 s` | `920 / 115 / 197 / 177` |
| `XGBoost` *(tham chiếu W2 Vân)* | SageMaker Studio `ml.t3.medium` (`test.csv`, `1.409` dòng) | `0.7864` | — | — | `0.5657` | `0.8310` | `0,335 s` | — |

> **Phân tích đánh đổi (`W4-01`):**
> - **Chất lượng xếp hạng (`AUC-ROC`) & giảm báo động giả:** `Standard build V2` đạt **`AUC-ROC = 0.8431` cao nhất toàn bộ các mô hình** trên tập `test.csv` độc lập (vượt cả `LogisticRegression 0.8419` và `Quick V1 0.8372`), đồng thời tăng Accuracy (`0.7587 → 0.7637`), Precision (`0.5309 → 0.5397`) và **giảm `FP` từ `258` xuống `238`** (`-20` cảnh báo nhầm trên `test.csv`, `-24` trên validation nội bộ).
> - **Validation vs Test (F1 ở ngưỡng mặc định):** Trên validation nội bộ `1.127` dòng, V2 vượt V1 rõ ở F1 (`0.6421` vs `0.6308`), nhưng trên `test.csv` `1.409` dòng, F1 mặc định của V2 hơi thấp hơn V1 (`0.6263` vs `0.6320`) vì V2 cắt bớt các ca dự đoán `Yes` biên (`Recall` giảm `0.7807 → 0.7460`, `TP` `292 → 279`). Đây là minh họa thực tế cho **biến thiên ngưỡng phân loại (threshold sensitivity)** giữa tập validation và test.
> - **Đánh đổi thời gian & chi phí:** `Standard build V2` mất **`1.096,1 s` (~18,3 phút)** — lâu gấp **`1,7×`** `Quick build` (`639 s`) và gấp **`~6.937×`** `LogisticRegression` (`0,158 s`) để đổi lấy **`+0,0059` AUC-ROC** trên Quick build (hoặc `+0,0012` trên `LogisticRegression`). Trong khi đó, `LogisticRegression` vẫn tối ưu nhất nếu bài toán ưu tiên **Accuracy (`0.8055`), Precision (`0.6572`), tốc độ và chi phí thấp**, còn Canvas tối ưu cho người dùng không chuyên cần tự động hóa tối ưu `Recall`/`F1` (no-code).

Biểu đồ đối chiếu đầy đủ: [`evidence/Evidence_W4/07b-ngoc-w4-model-comparison-chart.png`](evidence/Evidence_W4/07b-ngoc-w4-model-comparison-chart.png).

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ trong Lab (cửa sổ GMT+7) | Giờ local / code / báo cáo | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---:|---|---|---|
| 01/01/2027 | **W4-01, W4-02, W4-04, W4-07 (local):** Tổng hợp ma trận kiểm thử `TC01–TC12`, lập báo cáo chi phí (`$20.9 / $50` VocLabs vs `$0.00` Cost Explorer), cập nhật `[XÁC MINH]` ở `docs/06-DICH_VU_VA_LY_DO.md`, soạn bản tổng hợp báo cáo cuối (`W4-04`) theo cấu trúc GVHD và rà quét secrets toàn repo (`0` lộ lọt) | `0,0 giờ` *(ngoài Lab)* | `1,5 giờ` | Local, Git/Markdown | [`docs/notes/w4-test-matrix-and-cost.md`](docs/notes/w4-test-matrix-and-cost.md), [`docs/notes/w4-final-report-draft.md`](docs/notes/w4-final-report-draft.md), [`docs/06-DICH_VU_VA_LY_DO.md`](docs/06-DICH_VU_VA_LY_DO.md) | `TC05` (Standard build) trên tài khoản `24110065` không kịp hoàn tất trong phiên Lab 4 giờ (đã đối chiếu với bản chạy thành công `1.096,1 s` của Ngọc trên `920570286709`). |
| 01/01/2027 | **W4-02, W4-03 (AWS Console `us-east-1`):** Start Lab (`Used $20.9` → `$21.3 of $50`), kiểm tra & chụp Cost Explorer Tuần 4 (`$0.00`), xác nhận `myDomain` (`No apps`), sau đó **cleanup cuối (`13:45–14:02 GMT+7`)**: Empty (`7 objects, 1.2 MB`) & xoá sạch S3 bucket `sagemaker-canvas-telco-24110065`, xoá các space (`quickstart-default-0v77w5`), user profile `default-1796884646362` và Domain `myDomain` (`d-earow2pwojtj`, `Status: Deleting`, `HomeEfsFileSystem=Delete`), bấm `End Lab` (`Terminated`) | `0,50 giờ` (`01:27–01:31`, `13:03–13:28`, `13:45–14:02 GMT+7`) | — | VocLabs, Cost Explorer, S3, SageMaker AI (`us-east-1`) | [`12-van-w4-02-voclabs-budget.png`](evidence/Evidence_W4/12-van-w4-02-voclabs-budget.png), [`13-van-w4-02-cost-explorer-final.png`](evidence/Evidence_W4/13-van-w4-02-cost-explorer-final.png), [`14-van-w4-03-sagemaker-no-apps.png`](evidence/Evidence_W4/14-van-w4-03-sagemaker-no-apps.png), [`15-van-w4-03-s3-bucket-deleted.png`](evidence/Evidence_W4/15-van-w4-03-s3-bucket-deleted.png), [`16-van-w4-03-domain-deleting.png`](evidence/Evidence_W4/16-van-w4-03-domain-deleting.png) | Video demo (`W4-05`) đã được nhóm trưởng quay; đã dọn sạch toàn bộ S3 bucket và SageMaker Domain của tài khoản `24110065`. |
| 01/01/2027 | **W2-09 (Review chéo phần Ngọc `24110038`):** Đối chiếu kết quả Standard build V2 (`02c`, `03`, `04`), bảng chấm `1.409` dòng `test.csv` (`07`), log dọn phiên (`10`, `10b`, `11`) và Cost Explorer `$6.3510 USD` (`09`) | `0,0 giờ` *(ngoài Lab)* | `0,5 giờ` | Git/Markdown | Mục *Review chéo 2 chiều* bên dưới | Ghi nhận đầy đủ minh chứng và bảng đánh đổi `AUC-ROC` vs `F1`. |
| **Tổng (Vân — đợt `01/01`)** | *(Còn phần hoàn thiện PDF báo cáo cuối `15–30` trang trước `15:00`)* | **`0,50 giờ`** | **`2,0 giờ`** | | **Tổng cộng đợt `01/01`: `2,50 giờ`** | |

> **Ghi chú tách giờ Tuần 3 của Vân (`24110065`, theo góp ý GVHD):** Ở [`week-03.md`](week-03.md), tổng `khoảng 8,0 giờ` gồm: **`0,25 giờ` trong AWS Lab** (`21:26–21:41 GMT+7` ngày `24/12/2026` kiểm tra S3, IAM `LabRole`, SageMaker, CloudWatch, deploy/xoá CloudFormation stack, Cost Explorer) và **`~7,75 giờ` làm local / phân tích số liệu / vẽ biểu đồ / viết báo cáo Tuần 3**.

---

## Review chéo 2 chiều (`W2-09` — bổ sung Tuần 4 theo nhận xét GVHD)

- **Chiều 1 — Ngọc (`24110038`) rà soát phần của Vân (`24110065`):** Đã hoàn tất trong [`week-03.md`](week-03.md#review-chéo-w2-09) (ghi nhận ưu điểm ở `docs/notes/w3-comparison-and-features.md`, `scripts/generate_w3_charts.py`, kiểm chứng S3 BPA & CloudFormation `DELETE_COMPLETE`; lưu ý 3 mục cần chỉnh ở đợt cuối: cập nhật dòng 5 `infra/README.md`, giải thích chênh lệch `$22.02` vs `$0.00` ở `w3-06-cost-explorer.png` & bỏ hộp thoại `Enable?`, bổ sung ảnh/giờ `End Lab`).
- **Chiều 2 — Nguyễn Thị Thuý Vân (`24110065`) rà soát phần của Dương Thị Như Ngọc (`24110038`) (xác nhận ngày `01/01/2027`):**
  - [x] Đối chiếu kết quả **Quick build V1 (`W3`)** và **Standard build V2 (`W4` — `Canvas1798637191074`)** trên [`02c-ngoc-w4-automl-job-summary.json`](evidence/Evidence_W4/02c-ngoc-w4-automl-job-summary.json), [`03-ngoc-w4-standard-metrics.png`](evidence/Evidence_W4/03-ngoc-w4-standard-metrics.png) và [`04-ngoc-w4-standard-confusion-matrix.png`](evidence/Evidence_W4/04-ngoc-w4-standard-confusion-matrix.png).
  - [x] Xác minh bảng chấm công bằng **`1.409` dòng `test.csv`** ([`07-ngoc-w4-metrics-comparison.txt`](evidence/Evidence_W4/07-ngoc-w4-metrics-comparison.txt)) và nhận xét về sự đánh đổi `AUC-ROC` (`0.8431`) vs `F1` (`0.6263`) vs thời gian train (`1.096,1 s`).
  - [x] Kiểm tra bằng chứng dọn phiên & chi phí: `list-apps` trạng thái `Deleted` ([`10-ngoc-w4-canvas-deleted.png`](evidence/Evidence_W4/10-ngoc-w4-canvas-deleted.png), [`10b-ngoc-w4-list-apps.txt`](evidence/Evidence_W4/10b-ngoc-w4-list-apps.txt)), `End Lab` ([`11-ngoc-w4-end-lab.png`](evidence/Evidence_W4/11-ngoc-w4-end-lab.png)) và Cost Explorer `$6.3510 USD` ([`09-ngoc-w4-cost-cli.txt`](evidence/Evidence_W4/09-ngoc-w4-cost-cli.txt)).
  - **Nhận xét của Vân (`01/01/2027`):** Phần thực hiện của Ngọc rất chặt chẽ: đã hoàn thành `Standard build V2` (`WeightedEnsemble-L2-FULL-t10`, `18m 16s`), xử lý được lỗi hiển thị UI giả bằng cách kiểm tra backend `describe-auto-ml-job-v2`, chấm công bằng cả 4 mô hình trên đúng `1.409` dòng `test.csv` và dọn app/End Lab sạch sẽ. Lưu ý chung cho bước cuối: cần ghi rõ thêm khi ghép vào báo cáo cuối (`15–30` trang) sự khác biệt giữa Quick/Standard của Canvas và `LogisticRegression` (`0,158 s`, Accuracy `80,55%`) để trả lời vấn đáp mạch lạc.

---

## Phần AI hỗ trợ trong tuần (tóm tắt, bản đầy đủ ở `docs/10-AI_USAGE_DECLARATION.md`)

| Thành viên | Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|---|
| Dương Thị Như Ngọc (`24110038`) | Gemini | `Gemini (web)` | W4-01, W4-02, W4-03, W4-07 (30/12): Rà soát nhận xét GVHD sau Tuần 3, lập checklist thực thi Standard build & tách giờ Lab/local, kiểm tra phân tích kết quả `1.409` dòng và hướng dẫn câu lệnh Git/commit an toàn | Lên checklist xử lý 3 góp ý GVHD (Standard build, review chéo 2 chiều, tách giờ), gợi ý khung phân tích đánh đổi AUC/F1/thời gian train và quy trình End Lab/Git | Tự xác minh toàn bộ số liệu trực tiếp trên AWS Console/CLI (`920570286709`), ảnh gốc (`00` → `11`), tự chạy kiểm tra `0` secret/conflict/link gãy và tự duyệt `git commit`/`git push` |

*(Ghi chú: Trong Tuần 4, Nguyễn Thị Thuý Vân (`24110065`) chỉ sử dụng công cụ thuộc diện được GVHD miễn khai báo, không phát sinh khai báo công cụ AI web riêng.)*

---

## Phiên AWS trong tuần

| Thành viên | Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|---|
| Dương Thị Như Ngọc (`24110038`) | `30/12/2026: ~20:01 – 21:12:31 GMT+7` *(mở phiên với timer `03:55` lúc `~20:01`, bấm **`End Lab`** lúc `21:09:52`, xác nhận `Lab terminated` / `00:00` lúc `21:12:31`)* | `us-east-1` | Preflight CLI (`d-vvsnvltoxhkh`, `PublicInternetOnly`), chạy **Standard build V2** (`telco_churn_24110038`, `Canvas1798637191074`, `20:26:31 → 20:44:47`), Batch prediction `1.409` dòng (`batchInfer-...-1798639247`), tải CSV từ S3, audit Cost Explorer/CloudWatch/S3 (`W4-01`..`W4-03`) | Learner Lab: **`Used $6.4 of $50`** *(cả đầu phiên `~20:01` và cuối phiên `21:05:59`/`21:12:31` do AWS Budgets trễ `8–12` giờ)*. Cost Explorer CLI (`01–31/12/2026`, gọi **1 lần** lúc `21:04:03 GMT+7`): **`~$6.3510 USD`** (`SageMaker: $6.321427`, `Cost Explorer API: $0.020000`, `CloudWatch: $0.005319`, `S3: $0.004125`, `KMS: $0.000132`, `EFS: $0.000001`). Chi phí phiên Standard build `18m 16s` hôm nay sẽ phản ánh sau `8–12` giờ. | Đã **Log out Canvas** (`21:06:51 GMT+7`), xác nhận `Canvas/default` **`Deleted`** lúc `21:07:31` trên CLI ([`10b-ngoc-w4-list-apps.txt`](evidence/Evidence_W4/10b-ngoc-w4-list-apps.txt)) và Console ([`10-ngoc-w4-canvas-deleted.png`](evidence/Evidence_W4/10-ngoc-w4-canvas-deleted.png)). Đã bấm **`End Lab`** (không bấm `Reset`, [`11-ngoc-w4-end-lab.png`](evidence/Evidence_W4/11-ngoc-w4-end-lab.png)). **Giữ lại** Domain `myDomain-24110038`, UserProfile `user-24110038`, S3 `sagemaker-canvas-24110038-w2` để phục vụ quay video demo / kiểm tra cuối kỳ. |
| Nguyễn Thị Thuý Vân (`24110065`) | `01/01/2027: 01:27–01:31`, `13:03–13:28` & `13:45–14:02 GMT+7` *(đã bấm `End Lab -> Yes`)* | `us-east-1` | `W4-02`, `W4-03`: Kiểm tra VocLabs (`Used $20.9` → `$21.3 of $50`), Cost Explorer (`$0.00`), cleanup cuối (xoá sạch S3 bucket `sagemaker-canvas-telco-24110065`, space, user profile & Domain `myDomain`) và `End Lab` | Learner Lab: **`Used $21.3 of $50`** (cập nhật lúc `13:26 GMT+7`); Cost Explorer (`01/12/2026–01/01/2027`) hiển thị `$0.00` | Đã xoá S3 bucket `sagemaker-canvas-telco-24110065`, space `quickstart-default-0v77w5`, user profile `default-1796884646362`, Domain `myDomain` (`Status: Deleting`, `HomeEfsFileSystem=Delete`) và bấm **`End Lab`**. |

---

## Blocker và kế hoạch hoàn thiện cuối kỳ (chung)

- **Vấn đề và nguyên nhân đã xác minh:**
  - **Canvas UI hiển thị lỗi giả khi chạy Standard build:** lúc `20:40`, frontend hiển thị `"Model building failed:"` (trống sau dấu `:`), nhưng kiểm tra backend qua `aws sagemaker describe-auto-ml-job-v2` xác nhận job `Canvas1798637191074` vẫn chạy `InProgress` (`ENSEMBLING`, không có `FailureReason`) và hoàn tất **`Completed`** lúc `20:44:47 GMT+7`. Đã tải lại trang `/models` để UI cập nhật `Ready` bình thường.
  - **Độ trễ AWS Budgets (`8–12` giờ) & phí Cost Explorer API:** bộ đếm Learner Lab trước và sau phiên đều hiển thị `Used $6.4 of $50`; chỉ gọi `aws ce get-cost-and-usage` **1 lần duy nhất** để tránh phát sinh thêm phí API `$0.01`/lần (2 lần gọi trước đã tính `$0.02`).
  - **CloudWatch Log Groups:** sau Standard build, tài khoản `920570286709` đã xuất hiện thêm `/aws/sagemaker/ProcessingJobs` (`0 bytes`), bên cạnh `/aws/sagemaker/TrainingJobs` (`29.770 bytes`) và `/aws/sagemaker/studio` (`1.054.087 bytes`).
- **Đã thử gì, kết quả:**
  - **Ngọc (`24110038`):** Hoàn tất `Standard build V2` (`18m 16s`), Batch prediction `1.409` dòng, chấm công bằng `Quick V1` vs `Standard V2` vs `LogisticRegression` & `RandomForest`, audit Cost Explorer/CloudWatch/S3, Log out Canvas (`Deleted`) và `End Lab` (`Terminated`) sạch sẽ.
- **Task tiếp theo (trước hạn `15:00 ngày 01/01/2027`):**
  - **Vân (`24110065`):** Điền nhận xét review chéo cho phần của Ngọc, bổ sung tách giờ Lab/local (Tuần 3 & Tuần 4) và chốt chi phí tài khoản `6828-6484-8789`.
  - **Chung (`W4-04`, `W4-05`, `W4-06`, `W4-07`):** Hoàn thiện báo cáo cuối `15–30` trang (cập nhật sơ đồ kiến trúc cuối nếu cần), quay video demo `≤ 10` phút có cả 2 thành viên thuyết trình, luyện vấn đáp và dọn sạch tài nguyên AWS sau khi chốt video/minh chứng.
- **Kiến thức giải thích khi vấn đáp:**
  - Vì sao `Standard build` (`WeightedEnsemble-L2-FULL-t10`, `ENSEMBLING`) nâng `AUC-ROC` cao nhất (`0.8431` trên `test.csv`) và giảm `FP` (`258 → 238`), nhưng `F1` mặc định trên `test.csv` hơi thấp hơn `Quick build` (`0.6263` vs `0.6320`) dù thắng trên validation nội bộ (`0.6421` vs `0.6308`).
  - Lý do nên kiểm tra **backend AutoML V2 job** qua CLI thay vì chỉ tin thông báo frontend của Canvas, và cách xử lý khi nút Download presigned URL trên trình duyệt lỗi (`aws s3 cp`).
  - Ý nghĩa của việc tách bạch `Giờ trong Lab` vs `Giờ local`, độ trễ AWS Budgets `8–12` giờ và quy trình tắt sạch `Canvas/default` (`Deleted`) + `End Lab` (không `Reset`).
