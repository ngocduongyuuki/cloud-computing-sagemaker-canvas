Bản nháp do AI hỗ trợ soạn. Sinh viên phải đọc, hiểu và chỉnh sửa trước khi nộp.

# Hướng dẫn chạy script tách dataset

Script `split_dataset.py` tách một file CSV gốc thành `train.csv` và `test.csv` trước khi đưa vào SageMaker Canvas, giúp Canvas và notebook tự viết đánh giá trên cùng một tập kiểm tra.

## Cài đặt thư viện

```bash
pip install -r scripts/requirements.txt
```

## Cách chạy

Tham số bắt buộc:

- `--input`: đường dẫn tới file CSV đầu vào.
- `--target`: tên cột mục tiêu cần dự đoán.

Tham số tuỳ chọn:

- `--test-size`: tỷ lệ tập test (mặc định `0.2`).
- `--seed`: random seed (mặc định `42`).
- `--output-dir`: thư mục xuất kết quả (mặc định `data/`).

## Ví dụ lệnh

```bash
python scripts/split_dataset.py --input raw/dataset.csv --target Target --test-size 0.2 --seed 42 --output-dir data
```

Kết quả tạo trong thư mục đích:

- `train.csv`: tập huấn luyện (đưa lên S3 để import vào Canvas và đọc từ Studio).
- `test.csv`: tập kiểm tra (dùng chung cho Batch prediction của Canvas và model trong notebook).
- `split_report.json`: thống kê số dòng/cột, phân bố lớp, số giá trị thiếu theo cột, seed và tên file gốc (không chứa nội dung dữ liệu).
