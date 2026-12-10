Bản nháp do AI hỗ trợ soạn. Sinh viên phải đọc, hiểu và chỉnh sửa trước khi nộp.

# Kế hoạch gắn tag (Tag Plan)

Dùng để gắn tag thống nhất trên các tài nguyên AWS của đồ án (task W1-03), phục vụ quản lý và theo dõi chi phí.

## Bảng quy ước tag

| Tên tag | Giá trị | Áp dụng cho tài nguyên nào | Người chịu trách nhiệm |
|---|---|---|---|
| `Project` | `sagemaker-canvas-ml` (dự kiến) | S3 bucket, SageMaker Domain, user profile, các tài nguyên AWS khác có hỗ trợ tag | Dương Thị Như Ngọc (24110038) và Nguyễn Thị Thuý Vân (24110065) |
| `Owner` | Mã số sinh viên của người tạo tài nguyên (`24110038` hoặc `24110065`) | S3 bucket, SageMaker Domain, user profile, các tài nguyên AWS khác có hỗ trợ tag | Người tạo tài nguyên đó |

## Lưu ý khi triển khai

- Tài nguyên hoặc dịch vụ con nào không hỗ trợ tag (hoặc không cho phép gắn tag trong Learner Lab) phải ghi lại rõ ràng trong worklog và báo cáo.
- Việc kích hoạt tag `Project` và `Owner` làm cost allocation tag để lọc chi phí trong Cost Explorer cần kiểm tra thực tế trên Learner Lab (có thể mất thời gian mới hiển thị hoặc bị giới hạn quyền) [XÁC MINH].
