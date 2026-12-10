# Ghi chú kiến thức: SageMaker Canvas (W1-02)

## 1. AutoML là gì
AutoML là cách để máy **tự thử nhiều thuật toán và tham số** rồi chọn mô hình tốt nhất, thay vì người viết code từng mô hình. Canvas dùng thông tin trong dataset để xây 250 mô hình rồi chọn mô hình hiệu quả nhất [1]. Với bài toán phân loại, ta chọn **cột mục tiêu (target)**, các cột còn lại là **đặc trưng (feature)**.

## 2. Domain, user profile, Canvas, Studio khác nhau thế nào
| Khái niệm | Là gì |
|---|---|
| Domain | "Không gian làm việc" của SageMaker, gom người dùng, cài đặt và các ứng dụng. Phải tạo Domain trước thì mới dùng được Canvas [2]. |
| User profile | Một người dùng bên trong Domain; từ profile mở Canvas hoặc Studio. |
| Canvas | Ứng dụng **không cần code**: import dữ liệu, build, xem phân tích, dự đoán. |
| Studio | Môi trường phát triển có notebook (Jupyter) để **tự viết code** mô hình. |

Canvas có thể mở trực tiếp từ Console hoặc từ trong Studio [2].

## 3. Quick build và Standard build
| | Quick build | Standard build |
|---|---|---|
| Mục tiêu | Thử nhanh | Độ chính xác thường cao hơn [1] |
| Thời gian (tài liệu) | 2–20 phút | 2–4 giờ [1] |
| Số dòng tối thiểu (phân loại 2 lớp) | 500 | 250 [3] |

Lưu ý:
- Với Quick build, nếu dataset > 50.000 dòng thì Canvas lấy mẫu xuống 50.000 dòng [1].
- Một bài blog của AWS cho biết sau khi tối ưu, Quick build có thể dưới 7 phút và Standard dưới 2 giờ, **tuỳ kích thước dữ liệu** [4]. Con số thực tế của nhóm phải **đo và ghi lại** khi chạy, không dùng số của AWS thay cho số của mình.
- Canvas nhận file `.csv`, `.parquet` (và vài đuôi tương tự), tối đa 1.000 cột [3].

## 4. Các chỉ số
Dùng TP/FP/TN/FN (đúng/sai theo từng lớp):
- **Accuracy** = (TP+TN) / tổng. Dễ bị đánh lừa khi dữ liệu mất cân bằng.
- **Precision** = TP / (TP+FP): trong số bị báo "bỏ học", bao nhiêu % thật sự bỏ học.
- **Recall** = TP / (TP+FN): trong số thật sự bỏ học, bắt được bao nhiêu %.
- **F1** = trung bình điều hoà của precision và recall.
- **AUC**: khả năng phân biệt hai lớp, không phụ thuộc ngưỡng cắt.
- **Confusion matrix**: bảng đếm đúng/sai theo lớp.

Chọn chỉ số chính và **giải thích vì sao** (ví dụ bỏ sót sinh viên nguy cơ thường tốn kém hơn → ưu tiên recall). Chỉ chọn sau khi biết dataset thật của nhóm.

## 5. Kết quả kiểm tra các mục [XÁC MINH] trong KIEN_THUC_NEN.md
| Mục | Kết quả | Nguồn |
|---|---|---|
| Standard build lâu hơn nhiều, có thể hàng giờ | **Đúng theo tài liệu**: 2–4 giờ; blog AWS nói có thể < 2 giờ tuỳ dữ liệu | [1], [4] |
| Số dòng tối thiểu | Phân loại 2 lớp: Quick 500 dòng, Standard 250 dòng | [3] |
| Canvas tính phí theo thời gian phiên đang mở, phải log out | **Đúng**: thời gian tính từ lúc mở Canvas đến lúc log out | [5] |
| Giá cụ thể Canvas | **CHƯA xác minh** — xem trang giá chính thức và Billing trong Lab; không đoán | — |
| Tag cần kích hoạt làm cost allocation tag, có thể chậm | **Đúng**: tag có thể mất tới 24 giờ để hiện, rồi tới 24 giờ để kích hoạt | [6] |
| Dataset gợi ý (giấy phép, số dòng) | **CHƯA xác minh** —  | — |

## Nguồn
1. AWS, *How custom models work* — https://docs.aws.amazon.com/sagemaker/latest/dg/canvas-build-model.html
2. AWS, *Amazon SageMaker Canvas FAQs* — https://aws.amazon.com/sagemaker-ai/canvas/faqs
3. AWS, *Create a dataset* — https://docs.aws.amazon.com/sagemaker/latest/dg/canvas-import-dataset.html
4. AWS Blog, *Achieve rapid time-to-value ... using Amazon SageMaker Canvas* — https://aws.amazon.com/blogs/machine-learning/achieve-rapid-time-to-value-business-outcomes-with-faster-ml-model-training-using-amazon-sagemaker-canvas
5. AWS, *Amazon SageMaker Canvas FAQs* (mục tính phí) — https://aws.amazon.com/sagemaker/canvas/faqs/
6. AWS, *Activating user-defined cost allocation tags* — https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/activating-tags.html

*Ngày tra cứu: 09/12/2026. Tài liệu AWS có thể thay đổi; mở lại link để xác nhận.*
