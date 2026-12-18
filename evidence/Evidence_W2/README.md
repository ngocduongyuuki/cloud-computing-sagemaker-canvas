# Minh chứng Tuần 2 (`evidence/Evidence_W2/`)

Thư mục lưu ảnh chụp màn hình và log CLI minh chứng cho các phần tồn đọng Tuần 1 (`W1-04`, `W1-07`) và các task Tuần 2 (`W2-01` → `W2-07`).

## Quy tắc chụp và lưu ảnh (theo rubric)
- Chụp toàn màn hình hoặc khung cửa sổ rõ nét, giữ nguyên bản **không cắt (crop), không vẽ che, không chỉnh sửa**, thấy rõ **Account ID, Region (`us-east-1`), ngày/giờ, tên bucket và trạng thái**.
- **Tuyệt đối không** chụp màn hình hoặc lưu bất kỳ credentials, `aws_access_key_id`, `aws_secret_access_key`, `aws_session_token`, file `.pem`/`.ppk`, mật khẩu hoặc presigned URL vào thư mục này.
- Gắn link trực tiếp tới từng ảnh/log trong `evidence/Evidence_W2/` vào `week-02.md`.

<<<<<<< HEAD
## Checklist ảnh & log minh chứng trong Tuần 2
- [x] `01-w1-04-split-check.txt` — Log kiểm tra `split_report.json` và chất lượng dữ liệu (7.043 dòng gốc, tách 5.634/1.409 với seed `42`, 11 dòng `" "` ở `TotalCharges`). *(Chưa chụp ảnh màn hình `.png` nếu cần bổ sung.)*
- [x] `02-w1-07-s3-cli-audit.txt` — Log AWS CLI (chỉ đọc) & `boto3.validate_template` xác nhận bucket `sagemaker-canvas-24110038-w2` (`us-east-1`): đủ 4 cờ Block Public Access (`true`), SSE-S3 (`AES256`, `BucketKeyEnabled: true`), tag `Project=sagemaker-canvas-ml` & `Owner=24110038`, 3 object trong `data/`, và template CloudFormation `infra/s3-bucket.yaml` hợp lệ qua API UTF-8 (CLI `file://` trên Windows báo lỗi mã hoá UTF-8 ở comment dòng 1).
- [ ] `02-w1-07-s3-bucket-security-tags.png` — Ảnh Console tab Permissions/Properties (Block Public Access, SSE-S3, Tags) nếu muốn bổ sung ảnh màn hình bên cạnh `02-w1-07-s3-cli-audit.txt`.
- [x] `03-w1-07-s3-upload-train-test.jpg` — Ảnh gốc nguyên bản danh sách 3 object (`train.csv` 758.6 KB, `test.csv` 190.1 KB, `test_features.csv` 185.6 KB) trong `sagemaker-canvas-24110038-w2/data/` (`us-east-1`, 17/12/2026 20:43:50–20:43:52 UTC+07:00).
- [x] `03b-w1-07-s3-upload-succeeded.png` — Ảnh gốc nguyên bản màn hình `Upload: status` xác nhận `Upload succeeded` (3 files, 1.1 MB, 100.00%, 0 failed) vào `s3://sagemaker-canvas-24110038-w2/data/`.
- [x] `03-aws-infra-check.txt` — Log AWS CLI/boto3 (18/12/2026 12:44–13:48 +0700): Default VPC (`vpc-019932f0a7c16b4b9`, 3 subnets `us-east-1a/b/c`), `LabRole`, xác nhận **Có quyền** CloudWatch Logs & Cost Explorer, đã tạo SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`, `InService`) + User Profile `user-24110038` (`InService`), và `list-apps` cuối phiên xác nhận `Canvas/default` ở trạng thái `Deleted` (không có app nào `InService` hoặc `Pending`).
- [x] `03c-sagemaker-domain-inservice.png` — Ảnh gốc nguyên bản AWS Console `Domains (1)` (`us-east-1`) xác nhận SageMaker Domain `myDomain-24110038` (`d-vvsnvltoxhkh`) đạt `InService` (`Created on Dec 18, 2026 05:44 UTC`, `Modified on Dec 18, 2026 05:49 UTC`, chụp lúc `12:52:31 +07:00`).
- [x] `03d-canvas-home-opened.png` — Ảnh gốc nguyên bản màn hình Home Amazon SageMaker Canvas (`us-east-1`, chụp lúc `13:33:21 +07:00`), xác nhận mở thành công app `default` từ `user-24110038` trước khi Log out. *(Lưu ý: các chỉ số trong banner trang Home là minh họa tính năng Amazon Q của AWS, không phải kết quả model của nhóm.)*
- [x] `03e-canvas-default-deleted.png` — Ảnh gốc nguyên bản AWS Console `User details: user-24110038` (`us-east-1`, chụp lúc `13:45:24 +07:00`) xác nhận `user-24110038` vẫn `InService` (`LabRole`) và app `Canvas/default` (tạo lúc `13:27:45 GMT+0700`) đã chuyển trạng thái `Deleted` sau khi Log out.
- [ ] `04-w2-01-canvas-import-dataset.png` — Import `train.csv` vào SageMaker Canvas, màn hình thống kê cột và chọn cột mục tiêu.
- [ ] `05-w2-02-canvas-quick-build-metrics.png` — Kết quả Quick build (chỉ số đánh giá và thời gian chạy).
- [ ] `06-w2-03-canvas-standard-build-metrics.png` — Trạng thái/kết quả Standard build (chỉ số đánh giá và thời gian chạy).
- [ ] `07-w2-04-canvas-feature-importance-cm.png` — Biểu đồ Feature Importance (Column impact) và Confusion Matrix trên Canvas.
- [ ] `08-w2-05-canvas-batch-prediction.png` — Kết quả Batch prediction trên `test.csv` và file dự đoán đã lưu.
- [ ] `09-w2-06-studio-notebook-read-s3.png` — SageMaker Studio notebook `custom_model_comparison.ipynb` đọc thành công `train.csv`/`test.csv` từ S3 bằng `LabRole`.
- [ ] `10-w2-07-studio-notebook-metrics-cm.png` — Kết quả huấn luyện, bảng chỉ số và Confusion Matrix trên `test.csv` trong notebook.
- [ ] `11-w2-canvas-logout-and-studio-shutdown.png` — Bằng chứng đã log out / xoá app Canvas, tắt kernel/app Studio trước khi End Lab.
=======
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
>>>>>>> 230e064839a5860a85dcbcc60a077ba692614a2e
