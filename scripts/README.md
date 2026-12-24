Bản nháp do AI hỗ trợ soạn. Sinh viên phải đọc, hiểu và chỉnh sửa trước khi nộp.

# Hướng dẫn chạy script tách dataset

Script `split_dataset.py` tách một file CSV gốc thành `train.csv` và `test.csv` trước khi đưa vào SageMaker Canvas, giúp Canvas và notebook tự viết đánh giá trên cùng một tập kiểm tra.

## Yêu cầu môi trường & cài đặt thư viện

- **Yêu cầu:** Python ≥ 3.10 (script sử dụng cú pháp type hint `float | int` của Python 3.10+).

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
- `test.csv`: tập kiểm tra có cột mục tiêu (dùng để đánh giá model trong notebook và đối chiếu kết quả Batch prediction của Canvas).
- `test_features.csv`: bản `test.csv` đã bỏ cột mục tiêu (cùng thứ tự dòng, dùng khi Batch prediction yêu cầu file đầu vào không chứa nhãn).
- `split_report.json`: thống kê số dòng/cột, số lượng và tỷ lệ lớp (%), số dòng thiếu target bị loại (nếu có), kiểm tra không trùng lặp index, số giá trị thiếu theo cột (`missing_values_by_column`), số ô chỉ gồm khoảng trắng (`whitespace_only_by_column`, ví dụ chuỗi `" "` ở cột `TotalCharges`), seed và tên file gốc (không chứa nội dung dữ liệu).

## Các script khác trong `scripts/`

- `scripts/w1_07_setup_s3.ps1`: Script PowerShell tự động tạo S3 bucket ở `us-east-1`, bật đủ 4 cờ Block Public Access, bật mã hoá SSE-S3 (`AES256`), gắn tag `Project=sagemaker-canvas-ml` và `Owner`, rồi upload `train.csv`, `test.csv`, `test_features.csv` lên `data/`:
  ```powershell
  ./scripts/w1_07_setup_s3.ps1 -BucketName <TEN_BUCKET_DUY_NHAT> -OwnerId 24110065
  ```
- `scripts/generate_w3_charts.py`: Script Python tạo biểu đồ so sánh hiệu năng Canvas vs Studio Notebook (`evidence/Evidence_W3/w3-01-model-comparison.png`) và biểu đồ đặc trưng quan trọng (`evidence/Evidence_W3/w3-02-feature-importance.png`) từ số liệu Tuần 2 và `data/train.csv`:
  ```bash
  python scripts/generate_w3_charts.py
  ```
