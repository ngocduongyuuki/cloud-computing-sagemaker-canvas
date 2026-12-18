# Worklog & Báo cáo Tuần 2

- **Tuần:** 2 (từ 11/12 đến 18/12/2026 — hạn nộp 18/12/2026 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)
- **Thư mục minh chứng:** [evidence/Evidence_W2/](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/tree/main/evidence/Evidence_W2)

## Checklist tồn đọng Tuần 1 (hoàn tất trước khi chạy W2-01 và W2-06)

- [x] **W1-04:** Chốt bài toán & dataset công khai (ghi nguồn, giấy phép, cột mục tiêu), chạy `scripts/split_dataset.py` tách `train.csv` và `test.csv` (seed cố định `42`, stratified split), lưu ảnh kết quả vào `evidence/Evidence_W2/` (`01-w1-04-split-dataset-output-redacted.png`, `01-w1-04-split-check.txt`).
- [x] **W1-07:** Tạo S3 bucket ở `us-east-1` đủ 4 cờ Block Public Access, mã hoá SSE-S3 (`AES256`), gắn tag `Project=sagemaker-canvas-ml`, `Owner=24110065` và upload `train.csv`, `test.csv`, `test_features.csv` vào `data/`.

---

## Phần 1: Dương Thị Như Ngọc — MSSV: 24110038 (Vai trò A)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| | | | | | |
| **Tổng (Ngọc)** | | | | | |

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 18/12 | W1-04: kiểm tra `split_report.json` & các file `data/*.csv`, cập nhật tiền xử lý `notebooks/custom_model_comparison.ipynb` (`Churn`, bỏ `customerID`, ép kiểu `TotalCharges`, `LabelEncoder`) | _(điền giờ thật)_ | — | `evidence/Evidence_W2/01-w1-04-split-dataset-output-redacted.png`, `01-w1-04-split-check.txt`; commit `3ee1a67` | Phát hiện `TotalCharges` có 8 dòng trống ở `train.csv` và 3 dòng trống ở `test.csv`, đã bổ sung `pd.to_numeric(..., errors="coerce")` và `LabelEncoder` cho `XGBoost`. |
| 18/12 | W1-07: tạo S3 bucket mới ở `us-east-1` (Block all public access, SSE-S3, tag `Project=sagemaker-canvas-ml`, `Owner=24110065`), upload `train.csv`, `test.csv`, `test_features.csv` vào `data/` | _(điền giờ thật)_ | Amazon S3 | `evidence/Evidence_W2/02-w1-07-s3-bucket-security-tags-redacted.png`, `03-w1-07-s3-upload-train-test-redacted.png` | Upload đủ 3 file CSV (`758.6 KB`, `190.1 KB`, `185.6 KB`) vào `data/`. |
| 18/12 | W2-01 & W2-02: sửa lỗi `502 Bad Gateway` bằng cách xoá app Canvas cũ và chuyển Domain `myDomain` từ `VPC only` sang `Public internet access`; import `train.csv` (`telco_train_1812`), chọn target `Churn`, chạy Quick build (`Model_20261218_062850 Version 1`) | _(điền giờ thật)_ | SageMaker Domain, Canvas | `evidence/Evidence_W2/04-w2-01-canvas-import-dataset-redacted.png`, `05-w2-02-canvas-quick-build-metrics-redacted.png` | Quick build chạy từ `13:31` → `13:41` (~10 phút). Kết quả: `Accuracy = 75.067%`, `F1 = 0.631` (`63.075%`), `Precision = 51.948%`, `Recall = 80.268%`, `AUC-ROC = 0.838` (Positive class: `Yes`). |
| 18/12 | W2-03: khởi tạo Standard build (`Model_20261218_062850 Version 2`) lúc `13:48` | _(điền giờ thật)_ | SageMaker Canvas | `evidence/Evidence_W2/06-w2-03-canvas-standard-build-metrics-redacted.png` | Standard build dự kiến mất 2–4 giờ nên đang ở trạng thái chạy nền (`Not started` / `In progress`) tại thời điểm chốt báo cáo 13:49; kết quả hoàn tất sẽ cập nhật ở Tuần 3. |
| 18/12 | W2-04 & W2-05: xem Feature importance (Column impact), Confusion matrix và chạy Batch prediction trên `test_features.csv` (`1,409` dòng) | _(điền giờ thật)_ | SageMaker Canvas | `evidence/Evidence_W2/07-w2-04-canvas-feature-importance-cm-redacted.png`, `08-w2-05-canvas-batch-prediction-redacted.png` | Top cột ảnh hưởng: `Contract` (`26.861%`), `tenure` (`14.145%`), `InternetService` (`8.84%`), `PaymentMethod` (`7.2%`). Confusion Matrix: `TP=240, FN=59, FP=222, TN=606`. Batch job `batchInfer-...-1797576384` chạy xong trên `1,409` dòng. |
| 18/12 | W2-06 & W2-07: mở SageMaker Studio (`quickstart-default-0v77w5`, `ml.t3.medium`), chạy `custom_model_comparison.ipynb` đọc S3 và đánh giá `LogisticRegression`, `RandomForest`, `XGBoost` trên `test.csv` | _(điền giờ thật)_ | SageMaker Studio | `evidence/Evidence_W2/09-w2-06-studio-notebook-read-s3-redacted.png`, `10-w2-07-studio-notebook-metrics-cm-redacted.png`, `notebooks/custom_model_comparison.ipynb` | Kết quả trên `test.csv`: `LogisticRegression` (`acc=0.8055, F1=0.604, AUC=0.8419, 0.1s`), `XGBoost` (`acc=0.7864, F1=0.5657, AUC=0.831, 0.335s`), `RandomForest` (`acc=0.7757, F1=0.5241, AUC=0.8186, 1.253s`). |
| 18/12 | W2-08: dừng JupyterLab space `quickstart-default-0v77w5` (`Stopped`), tổng hợp minh chứng & worklog Tuần 2 | _(điền giờ thật)_ | SageMaker Studio | `evidence/Evidence_W2/11-w2-canvas-logout-and-studio-shutdown-redacted.png` | Đã tắt JupyterLab space; lưu ý kiểm tra/xóa app `Canvas` trước khi bấm End Lab nếu không tiếp tục chờ Standard build. |
| **Tổng (Vân)** | | **_(tổng giờ thật)_** | | | |

---

## Phần AI hỗ trợ trong tuần (tóm tắt, bản đầy đủ ở `docs/10-AI_USAGE_DECLARATION.md`)

| Thành viên | Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|---|
| Nguyễn Thị Thuý Vân (`24110065`) | Antigravity | Gemini | W1-04, W1-07, W2-01..W2-08: kiểm tra dữ liệu, sửa notebook, hỗ trợ thao tác AWS qua trình duyệt theo cho phép của GVHD | Yêu cầu hỗ trợ hoàn thiện pipeline Tuần 2 trên S3, Canvas, Studio và tổng hợp minh chứng | Tự kiểm tra kết quả, số liệu thực tế trên AWS Console/Canvas/Studio, tự điền giờ làm thật và thực hành lại để quay video. |

## Phiên AWS trong tuần

### Phiên AWS — Dương Thị Như Ngọc (`24110038`)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas / tắt Studio? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| | | | | |

### Phiên AWS — Nguyễn Thị Thuý Vân (`24110065`)

| Ngày/giờ bắt đầu–kết thúc | Region | Làm gì (kèm Task ID) | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas / tắt Studio? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|
| `18/12/2026` `_(giờ bắt đầu)_`–`13:49` | `us-east-1` | W1-07, W2-01..W2-07 (S3, Domain `Public internet access`, Canvas Quick/Standard build, Batch prediction, Studio notebook) | _(điền ngân sách còn lại)_ | Đã dừng JupyterLab space `quickstart-default-0v77w5` (`Stopped`); Canvas đang có Standard build Version 2 chạy nền (cần log out / xoá app Canvas trước khi End Lab). |

## Blocker và kế hoạch tuần sau (chung)

- **Vấn đề và nguyên nhân đã xác minh:** Domain `myDomain` ban đầu ở chế độ `VPC only` không có NAT Gateway/VPC Endpoint nên Canvas báo `502 Bad Gateway` và Studio không truy cập được S3/GitHub; đồng thời `XGBoost` trong Studio báo `ValueError` do nhãn `Churn` dạng chuỗi (`No`/`Yes`).
- **Đã thử gì, kết quả:** Dừng app đang chạy, chuyển `myDomain` sang `Public internet access` → Canvas và Studio hoạt động bình thường; thêm `LabelEncoder` trong notebook → cả 3 mô hình chạy thành công.
- **Task tiếp theo:** Tuần 3 (`W3-01` → `W3-08`): kiểm tra kết quả Standard build (nếu hoàn tất), so sánh Canvas vs Studio notebook trên cùng `test.csv`, kiểm tra CloudWatch & Cost Explorer, rà soát bảo mật.
- **Kiến thức giải thích khi vấn đáp:** Nguyên nhân lỗi `VPC only` vs `Public internet access`; cách xử lý `customerID`, `TotalCharges` (`coerce`) và `LabelEncoder` tránh data leakage; so sánh Quick build (`Accuracy 75.067%`, `F1 0.631`) với `LogisticRegression`/`XGBoost`/`RandomForest` trên Studio.
