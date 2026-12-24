# Phân tích Tuần 3: So sánh SageMaker Canvas vs Studio Notebook & Đặc trưng quan trọng (`W3-01`, `W3-02`)

> **Nguồn số liệu:** Toàn bộ số liệu dưới đây được tổng hợp từ kết quả chạy thật trong Tuần 2 tại [`week-02.md`](../../week-02.md) (tài khoản `24110065`, ngày `18/12/2026`, region `us-east-1`) và [`outputs_notebook/local_baseline_metrics.json`](../../outputs_notebook/local_baseline_metrics.json).

---

## 1. So sánh SageMaker Canvas và Studio Notebook (`W3-01`)

### 1.1. Bảng so sánh chỉ số, thời gian, công sức và chi phí

| Tiêu chí | SageMaker Canvas — Quick build (`Model_20261218_062850 v1`) | SageMaker Canvas — Standard build (`Model_20261218_062850 v2`) | Studio Notebook — `LogisticRegression` | Studio Notebook — `XGBoost` | Studio Notebook — `RandomForest` |
|---|---|---|---|---|---|
| **Dữ liệu huấn luyện** | `train.csv` (`5,634` dòng, `telco_train_1812`) | `train.csv` (`5,634` dòng) | `train.csv` (`5,634` dòng) | `train.csv` (`5,634` dòng) | `train.csv` (`5,634` dòng) |
| **Tập đánh giá** | Validation nội bộ của Canvas (`1,127` dòng; `TP=240, FN=59, FP=222, TN=606`) | *(Không có job hoàn tất — kiểm tra `24/12` chỉ thấy 1 job Quick build `540s` do phiên `18/12` End Lab lúc `13:54`)* | `test.csv` (`1,409` dòng) | `test.csv` (`1,409` dòng) | `test.csv` (`1,409` dòng) |
| **Accuracy** | `75.067%` (`0.7507`) | *(Chờ cập nhật)* | **`80.55%`** (`0.8055`) | `78.64%` (`0.7864`) | `77.57%` (`0.7757`) |
| **Precision (`Churn=Yes`)** | `51.948%` (`0.5195`) | *(Chờ cập nhật)* | `65.72%` *(local dry-run)* | — | `60.00%` *(local dry-run)* |
| **Recall (`Churn=Yes`)** | **`80.268%`** (`0.8027`) | *(Chờ cập nhật)* | `55.88%` *(local dry-run)* | — | `46.52%` *(local dry-run)* |
| **F1-score (`Churn=Yes`)** | **`0.631`** (`63.075%`) | *(Chờ cập nhật)* | `0.604` | `0.5657` | `0.5241` |
| **AUC-ROC** | `0.838` | *(Chờ cập nhật)* | **`0.8419`** | `0.831` | `0.8186` |
| **Thời gian chạy** | `~10 phút` (`13:31` → `13:41`) | Dự kiến `2–4 giờ` *(khởi tạo `13:48`)* | `0.1s` (`ml.t3.medium`) | `0.335s` (`ml.t3.medium`) | `1.253s` (`ml.t3.medium`) |
| **Công sức triển khai** | Thấp (No-code UI: import, chọn target `Churn`, bấm Quick build) | Thấp (No-code UI, nhưng cần chờ lâu) | Trung bình–Cao (viết pipeline làm sạch, xử lý `TotalCharges`, `LabelEncoder`, đánh giá) | Trung bình–Cao (cần mã hoá nhãn `0/1` cho XGBoost) | Trung bình–Cao |
| **Chi phí phiên Tuần 2** | Nằm trong tổng `$4.6` của phiên `18/12/2026` (Canvas + Batch prediction + Studio `ml.t3.medium`) | *(Kiểm tra Cost Explorer ở `W3-06`)* | Tính theo giờ instance `ml.t3.medium` khi Space chạy | Chung phiên Studio | Chung phiên Studio |

### 1.2. Nhận xét so sánh khách quan

1. **Khác biệt về ngưỡng và đánh đổi Precision–Recall:**
   - **Canvas Quick build** đạt **Recall rất cao (`80.268%`)** và **F1-score (`0.631`)** cao hơn các mô hình mặc định trong notebook, nhưng **Precision (`51.948%`)** và **Accuracy (`75.067%`)** thấp hơn do số dự đoán nhầm dương tính (`FP = 222` trên `1,127` mẫu validation).
   - **Studio `LogisticRegression`** đạt **Accuracy (`80.55%`)** và **AUC-ROC (`0.8419`)** cao nhất trong 3 mô hình tự viết chỉ với `0.1s` huấn luyện, nhưng Recall ở ngưỡng mặc định `0.5` chỉ đạt `55.88%` (bỏ sót `165` trường hợp `Churn=Yes` trên `test.csv`).
2. **Ý nghĩa bài toán nghiệp vụ (Telco Churn):**
   - Nếu mục tiêu là **không bỏ sót khách hàng có nguy cơ rời bỏ** để gửi ưu đãi giữ chân, mô hình ưu tiên Recall (như Canvas Quick build) có lợi thế; nếu cần **giảm chi phí gọi/tặng ưu đãi nhầm**, `LogisticRegression` với Precision cao hơn (`65.72%`) phù hợp hơn.
3. **Giới hạn của phép so sánh hiện tại:**
   - Chỉ số Quick build trên giao diện Canvas được tính trên tập validation nội bộ (`1,127` dòng), chưa phải file output của Batch prediction (`1,409` dòng `test_features.csv`).
   - Kết quả chỉ đại diện cho **một dataset (`Telco Customer Churn`, `7,043` dòng)** và **một lần tách dữ liệu (`seed = 42`)**; không kết luận tuyệt đối "Canvas tốt hơn Notebook" hay ngược lại.

---

## 2. Phân tích đặc trưng quan trọng & lỗi thường gặp (`W3-02`)

### 2.1. Top đặc trưng quan trọng từ SageMaker Canvas (Column Impact)

Từ minh chứng [`07-w2-04-canvas-feature-importance-cm-redacted.png`](../../evidence/Evidence_W2/07-w2-04-canvas-feature-importance-cm-redacted.png):

| Thứ tự | Đặc trưng (Feature) | Mức độ ảnh hưởng (Canvas) | Diễn giải nghiệp vụ |
|---:|---|---:|---|
| 1 | `Contract` | **`26.861%`** | Hợp đồng theo tháng (`Month-to-month`) có xu hướng rời bỏ cao hơn nhiều so với hợp đồng 1 năm / 2 năm do không có ràng buộc dài hạn. |
| 2 | `tenure` | **`14.145%`** | Khách hàng mới dùng dịch vụ trong thời gian ngắn (tenure thấp) có rủi ro churn cao hơn nhóm khách hàng gắn bó lâu năm. |
| 3 | `InternetService` | **`8.84%`** | Loại dịch vụ Internet (Fiber optic / DSL / No) ảnh hưởng rõ đến trải nghiệm giá–chất lượng và tỷ lệ rời bỏ. |
| 4 | `PaymentMethod` | **`7.2%`** | Phương thức thanh toán (như Electronic check so với thanh toán tự động qua thẻ/ngân hàng) phản ánh mức độ ổn định gắn kết của khách hàng. |

Biểu đồ đối chiếu trực quan giữa các mô hình và đặc trưng quan trọng được sinh bằng `scripts/generate_w3_charts.py` và lưu tại `evidence/Evidence_W3/`:
- `evidence/Evidence_W3/w3-01-model-comparison.png`
- `evidence/Evidence_W3/w3-02-feature-importance.png`

### 2.2. Các lỗi thường gặp trong quá trình triển khai và cách xử lý

1. **Dữ liệu thiếu dạng khoảng trắng (`" "`) ở `TotalCharges`:**
   - **Hiện tượng:** Dataset gốc có `11` dòng chứa chuỗi `" "` (`8` dòng ở `train.csv`, `3` dòng ở `test.csv`), khiến `pandas` đọc thành kiểu `object` thay vì số.
   - **Cách xử lý:** Dùng `pd.to_numeric(df["TotalCharges"], errors="coerce")` chuyển `" "` thành `NaN`, sau đó dùng `SimpleImputer(strategy="median")` fit duy nhất trên `train.csv` để tránh data leakage.
2. **Rò rỉ cột định danh (`customerID`):**
   - **Hiện tượng:** Nếu không loại bỏ `customerID`, `ColumnTransformer` coi đây là cột categorical có hàng nghìn giá trị duy nhất, gây nhiễu và phình số chiều `OneHotEncoder`.
   - **Cách xử lý:** Loại `customerID` ở bước làm sạch trước khi đưa vào `Pipeline`.
3. **Lỗi `ValueError` với `XGBClassifier` khi nhãn là chuỗi (`"No"` / `"Yes"`):**
   - **Hiện tượng:** `XGBoost` yêu cầu nhãn mục tiêu là số nguyên `0/1` thay vì chuỗi.
   - **Cách xử lý:** Ánh xạ tường minh `{"No": 0, "Yes": 1}` trong bước làm sạch để thống nhất `pos_label=1` cho cả `LogisticRegression`, `RandomForest` và `XGBoost`.
4. **Lỗi `502 Bad Gateway` khi mở SageMaker Canvas / lỗi truy cập S3 từ Studio:**
   - **Nguyên nhân:** Domain `myDomain` ban đầu cấu hình `VPC only` trên Default VPC không có NAT Gateway hoặc VPC Endpoint.
   - **Cách xử lý:** Xoá app đang chạy, chuyển Domain sang `Public internet access` theo đúng hướng dẫn Learner Lab.
5. **Lỗi mã hoá UTF-8 khi chạy `aws cloudformation validate-template` trên Windows CLI:**
   - **Nguyên nhân:** AWS CLI trên Windows đọc file với encoding mặc định không khớp comment tiếng Việt UTF-8 ở dòng 1 của `infra/s3-bucket.yaml`.
   - **Cách xử lý:** Kiểm tra template bằng `boto3` (đọc UTF-8) hoặc kiểm tra trực tiếp trên AWS CloudFormation Console; lưu ý không dùng ký tự có dấu trong comment đầu file nếu chạy CLI trên Windows.
