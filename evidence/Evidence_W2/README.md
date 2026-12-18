# Minh chứng Tuần 2 (`evidence/Evidence_W2/`)

Thư mục lưu ảnh minh chứng công khai cho các phần tồn đọng Tuần 1 (`W1-04`, `W1-07`) và các task Tuần 2 (`W2-01` → `W2-07`).

## Quy tắc chụp và lưu ảnh (bắt buộc)
- Chụp toàn màn hình hoặc khung cửa sổ rõ nét, thấy đủ **Region (`us-east-1`)** và **thời gian** trên màn hình; **không cắt (crop)**, **không chỉnh sửa số liệu**.
- **Ảnh gốc** (có đủ Account ID 12 chữ số) lưu riêng ở thư mục ngoài repo để phục vụ vấn đáp/đối chiếu khi GVHD yêu cầu.
- **Ảnh đưa lên thư mục này (repo public):** chỉ dùng ô màu đặc che Account ID, tên bucket thật hoặc presigned URL; giữ nguyên toàn bộ chỉ số, tên cột, trạng thái và thời gian.
- Không đính kèm file `.zip`/`.pdf` vào khung báo cáo trên website; gắn link trực tiếp tới từng ảnh trong `evidence/Evidence_W2/` vào `week-02.md`.

## Checklist ảnh cần chụp trong Tuần 2
- [x] `01-w1-04-split-dataset-output-redacted.png` — Kết quả chạy `scripts/split_dataset.py` và nội dung `split_report.json` (số dòng, số cột, tỷ lệ lớp, seed `42`). (Kèm log kiểm tra: `01-w1-04-split-check.txt`)
- [x] `02-w1-07-s3-bucket-security-tags-redacted.png` — S3 bucket tạo mới ở `us-east-1` (bật đủ 4 cờ Block Public Access, mã hoá SSE-S3 `AES256`, tag `Project=sagemaker-canvas-ml` và `Owner=24110065`).
- [x] `03-w1-07-s3-upload-train-test-redacted.png` — File `train.csv`, `test.csv` và `test_features.csv` đã upload lên S3 bucket (`data/`).
- [x] `04-w2-01-canvas-import-dataset-redacted.png` — Import `train.csv` vào SageMaker Canvas, màn hình xác nhận validation complete (`0 errors`).
- [x] `05-w2-02-canvas-quick-build-metrics-redacted.png` — Kết quả Quick build (`Accuracy 75.067%`, `F1 0.631`, top Column impact).
- [x] `06-w2-03-canvas-standard-build-metrics-redacted.png` — Trạng thái Standard build (`Version 2`, bắt đầu lúc `13:48`, đang chạy nền `2–4 hours`).
- [x] `07-w2-04-canvas-feature-importance-cm-redacted.png` — Biểu đồ Feature Importance (Column impact) và Confusion Matrix trên Canvas (`TP=240, FN=59, FP=222, TN=606`).
- [x] `08-w2-05-canvas-batch-prediction-redacted.png` — Kết quả Batch prediction trên `test_features.csv` (`1,409` dòng).
- [x] `09-w2-06-studio-notebook-read-s3-redacted.png` — SageMaker Studio notebook `custom_model_comparison.ipynb` đọc thành công `train.csv`/`test.csv` từ S3 bằng `LabRole`.
- [x] `10-w2-07-studio-notebook-metrics-cm-redacted.png` — Kết quả huấn luyện, bảng chỉ số và Confusion Matrix trên `test.csv` trong notebook (`LogisticRegression`, `RandomForest`, `XGBoost`).
- [x] `11-w2-canvas-logout-and-studio-shutdown-redacted.png` — Bằng chứng đã tắt JupyterLab space `quickstart-default-0v77w5` (`Stopped`).
