# Kiến thức nền (để hiểu và trả lời vấn đáp)

Giải thích bằng tiếng Việt đơn giản. Một số chi tiết (thời gian build, số dòng tối thiểu, giá) **phải kiểm tra lại trong tài liệu AWS hoặc trên Console**, mình đánh dấu **[XÁC MINH]**.

## 1. Bài toán và dữ liệu

- **Phân loại (classification):** dự đoán một *nhãn* cho mỗi dòng dữ liệu. Ví dụ: sinh viên này *bỏ học / không bỏ học*; khách này *rời dịch vụ / ở lại*. Có 2 nhóm (nhị phân) hoặc nhiều nhóm.
- **Cột mục tiêu (target):** cột cần dự đoán. **Đặc trưng (feature):** các cột còn lại dùng để dự đoán.
- **Tập train / test:** train để *học*, test để *chấm* trên dữ liệu mô hình chưa thấy. Nhóm tự tách `train.csv`/`test.csv` **trước khi** đưa vào Canvas để Canvas và notebook chấm trên **cùng** tập test.
- **Rò rỉ dữ liệu (data leakage):** đặc trưng "biết trước đáp án" (ví dụ cột chỉ có sau khi sự kiện xảy ra) làm kết quả đẹp giả. Phải kiểm tra khi chọn cột.
- **Mất cân bằng lớp:** nếu 95% là "ở lại", mô hình đoán toàn "ở lại" vẫn đúng 95%. Vì thế đừng chỉ nhìn accuracy.
- **Dataset gợi ý (nhóm tự kiểm tra giấy phép, số dòng, nguồn trước khi chọn) [XÁC MINH]:**
  - *Predict Students' Dropout and Academic Success* (UCI) — sát chủ đề sinh viên bỏ học, 3 nhóm (Dropout/Enrolled/Graduate).
  - *Telco Customer Churn* — bài toán nhị phân, phổ biến, dễ so sánh.

## 2. Các chỉ số đánh giá

| Chỉ số | Ý nghĩa dễ hiểu |
|---|---|
| Accuracy | Tỷ lệ dự đoán đúng trên tổng số |
| Precision | Trong số dòng mô hình báo "bỏ học", bao nhiêu % thật sự bỏ học |
| Recall | Trong số sinh viên thật sự bỏ học, mô hình bắt được bao nhiêu % |
| F1 | Trung bình điều hoà của precision và recall (cân bằng hai cái) |
| AUC | Khả năng phân biệt hai lớp, độc lập với ngưỡng cắt |
| Confusion matrix | Bảng đếm đúng/sai theo từng lớp; cho thấy mô hình nhầm kiểu nào |

Chọn chỉ số chính cho báo cáo và **giải thích vì sao** (ví dụ bài toán bỏ học thường quan tâm recall vì bỏ sót sinh viên nguy cơ tốn kém hơn).

## 3. Các dịch vụ AWS trong đề

- **S3:** kho lưu file (dataset, kết quả). Bật *Block Public Access*, mã hoá, gắn tag.
- **IAM `LabRole`:** vai trò có sẵn của Learner Lab; mọi dịch vụ dùng nó, **không tạo role mới**.
- **SageMaker Domain:** "không gian làm việc" gom người dùng, cài đặt và các ứng dụng (Studio, Canvas). Cần một role thực thi (ở đây là LabRole) và cấu hình mạng.
- **User profile:** một người dùng bên trong Domain; từ đó mở Canvas/Studio.
- **SageMaker Canvas:** ứng dụng **không cần code** để import dữ liệu, huấn luyện, xem phân tích, dự đoán. **Tính phí theo thời gian phiên đang mở → phải log out [XÁC MINH giá].**
- **SageMaker Studio:** môi trường phát triển có notebook (Jupyter) để viết model tự code.
- **CloudWatch:** nơi xem log/metric/dashboard/alarm.
- **Cost Explorer:** xem chi phí theo dịch vụ và theo **tag** (tag cần được kích hoạt làm cost allocation tag, có thể mất thời gian mới hiện **[XÁC MINH]**).

## 4. Quick build và Standard build

| | Quick build | Standard build |
|---|---|---|
| Mục đích | Thử nhanh, xem hướng đi | Cố gắng đạt chất lượng tốt hơn |
| Thời gian | Ngắn hơn | Lâu hơn nhiều (có thể hàng giờ) **[XÁC MINH]** |
| Cách làm | Ít thuật toán/ít thử nghiệm hơn | Thử nhiều thuật toán, tối ưu tham số |
| Lưu ý Lab | Rẻ hơn | Lên lịch sớm; theo dõi ngân sách và thời lượng phiên Lab |

Báo cáo nên ghi: thời gian thực tế của mỗi loại, chỉ số, và nhận xét "đáng đợi hay không".

## 5. Feature importance

Cho biết **cột nào ảnh hưởng nhiều nhất** đến dự đoán. Cần: (1) chỉ ra top đặc trưng, (2) **giải thích bằng lời** vì sao hợp lý (hoặc đáng ngờ → nghi rò rỉ dữ liệu), (3) so với notebook (ví dụ `feature_importances_` hoặc permutation importance).

## 6. Model tự viết trong notebook

Dùng scikit-learn (ví dụ Logistic Regression, Random Forest) hoặc XGBoost, **cùng `train.csv`, cùng `test.csv`, seed cố định**, tính **cùng chỉ số** như Canvas. Ghi: thời gian huấn luyện, công sức viết code, độ khó tinh chỉnh. Đây là cơ sở để nhận xét Canvas tiện và hạn chế ở đâu.

## 7. Batch prediction

Cho Canvas dự đoán cả file `test.csv` một lần và xuất kết quả. Dùng file này để tự tính chỉ số và so với notebook.

## 8. Câu hỏi luyện vấn đáp (tự trả lời, đừng nhìn tài liệu)

1. Vì sao nhóm chọn bài toán/dataset này? Cột mục tiêu là gì, có bao nhiêu dòng/cột?
2. Vì sao tách `test.csv` trước khi đưa vào Canvas?
3. Domain và user profile khác nhau thế nào? Nhóm dùng role nào, vì sao không tạo role mới?
4. Quick build và Standard build khác nhau gì? Kết quả của nhóm khác nhau bao nhiêu?
5. Chỉ số nào quan trọng nhất cho bài toán này, vì sao?
6. Feature importance cho thấy gì? Có đặc trưng nào đáng ngờ không?
7. Notebook của nhóm dùng thuật toán gì, tham số gì, vì sao?
8. Làm sao bảo đảm so sánh Canvas và notebook công bằng?
9. Nhóm đã bảo vệ S3 và dữ liệu thế nào? Còn điểm yếu nào?
10. Nhóm theo dõi chi phí và dọn dẹp thế nào? Đã gặp lỗi gì và xử lý ra sao?
11. Chỉ ra một dòng worklog/ảnh minh chứng của bạn và kể lại bạn đã làm gì lúc đó.
