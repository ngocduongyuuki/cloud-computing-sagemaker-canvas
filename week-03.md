# Worklog & Báo cáo Tuần 3

- **Tuần:** 3 (từ 18/12 đến 25/12/2026 — hạn nộp 25/12/2026 15:00)
- **Nhóm:** Dương Thị Như Ngọc (`24110038` — Vai trò A) & Nguyễn Thị Thuý Vân (`24110065` — Vai trò B)
- **Repo GitHub:** https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas
- **Phân công chi tiết:** xem [docs/04-TASK_BREAKDOWN.md](https://github.com/ngocduongyuuki/cloud-computing-sagemaker-canvas/blob/main/docs/04-TASK_BREAKDOWN.md)

<!-- Gợi ý Task ID tuần 3 theo docs/04-TASK_BREAKDOWN.md:
- Ngọc (A) dẫn: W3-03 (Bảo mật: S3, quyền, rà repo), W3-05 (Tự động hoá: CloudFormation S3 & tag, script, README)
- Vân (B) dẫn: W3-02 (Phân tích đặc trưng quan trọng, lỗi thường gặp, biểu đồ), W3-04 (Giám sát CloudWatch), W3-06 (Chi phí: Cost Explorer, kiểm tra tag)
- Làm chung (A+B): W3-01 (So sánh Canvas và notebook), W3-07 (Tổng hợp số liệu, biểu đồ, cập nhật sơ đồ), W3-08 (Evidence, worklog, khai báo AI, báo cáo tuần 3)
-->

---

## Phần 1: Dương Thị Như Ngọc — MSSV: 24110038 (Vai trò A)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| | | | | | |
| | | | | | |
| **Tổng (Ngọc)** | | | | | |

---

## Phần 2: Nguyễn Thị Thuý Vân — MSSV: 24110065 (Vai trò B)

| Ngày | Công việc đã làm (kèm Task ID) | Giờ | Dịch vụ / tài nguyên AWS | Minh chứng (file / link / commit) | Vấn đề gặp & cách xử lý |
|---|---|---:|---|---|---|
| 24/12 | **W3-01, W3-02 (local):** Tổng hợp bảng so sánh SageMaker Canvas Quick build vs Studio Notebook từ số liệu Tuần 2; phân tích Top 4 đặc trưng quan trọng (`Contract` `26.861%`, `tenure` `14.145%`, `InternetService` `8.84%`, `PaymentMethod` `7.2%`) và top 10 `\|coef_\|` của `LogisticRegression`; sinh biểu đồ đối chiếu | _(điền giờ thật)_ | Local Python (`sklearn`, `matplotlib`) | [`docs/notes/w3-comparison-and-features.md`](docs/notes/w3-comparison-and-features.md), [`scripts/generate_w3_charts.py`](scripts/generate_w3_charts.py), [`evidence/Evidence_W3/w3-01-model-comparison.png`](evidence/Evidence_W3/w3-01-model-comparison.png), [`evidence/Evidence_W3/w3-02-feature-importance.png`](evidence/Evidence_W3/w3-02-feature-importance.png) | Đã xử lý xung đột merge còn sót trong `notebooks/custom_model_comparison.ipynb` và kiểm tra lại JSON hợp lệ. |
| 24/12 | **W3-03 (rà repo), W3-05 (local):** Quét repo tìm credentials/secrets; kiểm tra cú pháp YAML của `infra/s3-bucket.yaml`; hoàn thiện hướng dẫn triển khai/dọn dẹp trong `infra/README.md` và `scripts/README.md` | _(điền giờ thật)_ | Local, CloudFormation template | [`infra/s3-bucket.yaml`](infra/s3-bucket.yaml), [`infra/README.md`](infra/README.md), [`scripts/README.md`](scripts/README.md) | Không phát hiện secrets trong repo; ghi chú cách xử lý lỗi UTF-8 khi chạy `aws cloudformation validate-template` trên Windows CLI. |
| 24/12 | **W2-03, W3-03, W3-04, W3-05, W3-06 (AWS Console `us-east-1`):** Kiểm tra Domain `myDomain` (`d-earow2pwojtj`, `No apps`), Training job Quick build (`540s`, Standard build chưa có job hoàn tất); kiểm tra S3 `sagemaker-canvas-telco-24110065` (`Block all public access: On`, `Bucket owner enforced`) & IAM `LabRole`; kiểm tra CloudWatch (`403` trên Console / job tắt detailed observability); deploy & xoá thử stack CloudFormation `sagemaker-canvas-s3-w3-24110065` từ `infra/s3-bucket.yaml` (`CREATE_COMPLETE` → `DELETE_COMPLETE`); kiểm tra Cost Explorer (`$0.00` trên CE, `Used $18.3 of $50` trên VocLabs) & tag | _(điền giờ thật)_ | S3, IAM, SageMaker AI, CloudWatch, CloudFormation, Cost Explorer (`us-east-1`) | [`evidence/Evidence_W3/w2-03-w3-04-sagemaker-training-job.png`](evidence/Evidence_W3/w2-03-w3-04-sagemaker-training-job.png), [`evidence/Evidence_W3/w3-03-s3-permissions.png`](evidence/Evidence_W3/w3-03-s3-permissions.png), [`evidence/Evidence_W3/w3-05-cloudformation-deleted.png`](evidence/Evidence_W3/w3-05-cloudformation-deleted.png), [`evidence/Evidence_W3/w3-06-cost-explorer.png`](evidence/Evidence_W3/w3-06-cost-explorer.png), [`docs/notes/w3-comparison-and-features.md`](docs/notes/w3-comparison-and-features.md) | Cost Explorer hiển thị `$0.00` (lệch với `Used $18.3 of $50` trên VocLabs) và CloudWatch Console trả `403` khi tải log groups; đã ghi nhận giới hạn quyền Learner Lab. |
| **Tổng (Vân)** | | | | | |

---

## Phần AI hỗ trợ trong tuần (tóm tắt, bản đầy đủ ở `docs/10-AI_USAGE_DECLARATION.md`)

| Thành viên | Công cụ | Phiên bản/model | Dùng cho việc gì (Task ID) | Prompt đã dùng | Bạn tự kiểm tra, sửa, hiểu thế nào |
|---|---|---|---|---|---|
| Nguyễn Thị Thuý Vân (`24110065`) | Antigravity AI Assistant | Gemini | W3-01..W3-06 (24/12): Tổng hợp so sánh, sinh biểu đồ, sửa merge conflict notebook, kiểm tra AWS Console (`S3`, `IAM`, `CloudFormation`, `Cost Explorer`, `SageMaker`, `CloudWatch`) | Yêu cầu thực hiện các đầu việc Tuần 3 local và kiểm tra trực tiếp trên AWS Console dưới tài khoản `24110065` | Kiểm tra lại số liệu từ `week-02.md`, đối chiếu kết quả thực tế trên từng màn hình AWS Console (`6828-6484-8789`) và xác nhận xoá stack thử nghiệm. |

## Phiên AWS trong tuần

| Thành viên | Ngày/giờ bắt đầu–kết thúc | Region | Làm gì | Ngân sách còn lại / chi phí hiển thị (kèm thời điểm) | Đã log out Canvas? Đã dọn gì? Còn gì chạy? |
|---|---|---|---|---|---|
| Nguyễn Thị Thuý Vân (`24110065`) | `24/12/2026 21:26–21:41` (`+07:00`) | `us-east-1` | W2-03, W3-03..W3-06: Kiểm tra S3, IAM `LabRole`, SageMaker Domain/Training job, CloudWatch, deploy & xoá stack CloudFormation `sagemaker-canvas-s3-w3-24110065`, Cost Explorer | `Used $18.3 of $50` (VocLabs lúc `21:33` ngày `24/12/2026`; Cost Explorer tháng 12/2026 hiển thị `$0.00`) | `myDomain` (`default-1796884646362`) có `No apps` (0 app chạy); đã xoá stack thử nghiệm `sagemaker-canvas-s3-w3-24110065`; giữ S3 bucket `sagemaker-canvas-telco-24110065` và Domain `myDomain`. |

## Blocker và kế hoạch tuần sau (chung)

- **Vấn đề và nguyên nhân đã xác minh:**
- **Đã thử gì, kết quả:**
- **Task tiếp theo:**
- **Kiến thức giải thích khi vấn đáp:**
