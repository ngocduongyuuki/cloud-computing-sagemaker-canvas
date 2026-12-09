# AWS Learner Lab Rules

## 1. Giới hạn (theo đề)

| Hạng mục | Quy định |
|---|---|
| Region | `us-east-1` hoặc `us-west-2`; ưu tiên `us-east-1` |
| IAM | Chỉ dùng `LabRole` / `LabInstanceProfile`; **không tạo IAM user/role** |
| EC2 | nano–large, tối đa 9 instance, 32 vCPU đồng thời mỗi region |
| EBS | Tối đa 100 GB gp2/gp3 |
| Tag | `Project`, `Owner` trên mọi tài nguyên hỗ trợ tag |
| Cleanup | Dừng/xoá tài nguyên sau **mỗi** phiên |
| Chi phí | Báo cáo chi phí thực tế cuối đợt |
| Dịch vụ | SageMaker Canvas, SageMaker Studio, S3 (thêm dịch vụ khác phải hỏi GVHD) |
| SageMaker | Chỉ loại instance trong danh sách cho phép; **tối đa 2 notebook/app** cùng lúc |
| Ngân sách | Hết ngân sách → tài khoản bị vô hiệu hoá, mất hết dữ liệu |
| Vượt giới hạn EC2 | 20+ instance chạy cùng lúc có thể bị xoá tài khoản (không cần tạo EC2 trong đề này) |
| Bí mật | Không đưa credentials, `.pem/.ppk`, mật khẩu, API key vào Git/báo cáo |

> Ngân sách Learner Lab và quyền cụ thể của `LabRole` với SageMaker **chưa được xác minh**. Việc này phải kiểm tra ngay ở tuần 1 (task W1-06).

## 2. Chi phí: điểm dễ "cháy tiền" nhất

Canvas và Studio là dịch vụ tính phí theo **thời gian chạy**, nên:

- **Luôn log out khỏi Canvas** khi không dùng (đề yêu cầu rõ). Chỉ đóng tab trình duyệt là **chưa đủ** để chắc chắn dừng phiên.
- Tắt (shut down) các app đang chạy trong Studio (notebook kernel, instance) khi xong buổi.
- Standard build chạy lâu hơn Quick build; lên lịch trước và theo dõi.
- Số tiền cụ thể xem trang giá chính thức của AWS và mục Billing/Cost Explorer trong lab. **Không giả định chi phí bằng 0**; Cost Explorer có độ trễ nên ghi "pending" nếu chưa cập nhật.

## 3. Trước mỗi phiên

- [ ] Start Lab, chờ trạng thái **Ready**; ghi thời gian bắt đầu/kết thúc phiên.
- [ ] Xác nhận **Account ID** và **Region** đang dùng (Console góc phải trên, hoặc `aws sts get-caller-identity` nếu dùng CLI; không đăng công khai output gốc).
- [ ] Xác nhận người phụ trách phiên và mục tiêu phiên (làm gì, trong bao lâu).
- [ ] Xem ngân sách còn lại trên cổng Lab.
- [ ] Nếu gặp `AccessDenied`: **không** tìm cách vượt quyền, không sửa `LabRole`; ghi blocker và hỏi GVHD.

## 4. Trong phiên

- Chụp ảnh bằng chứng **có Account ID, Region, thời gian** cho mỗi bước quan trọng (tạo Domain, import dataset, kết quả build, batch prediction, cleanup).
- Ghi lại: Run ID, cấu hình build (loại build, cột mục tiêu, dataset), thời điểm bắt đầu/kết thúc, kết quả.
- Dùng đúng `LabRole` khi tạo Domain; không tạo role mới.
- Gắn tag `Project` và `Owner` cho S3 bucket và các tài nguyên hỗ trợ tag.

## 5. Sau mỗi phiên (cleanup)

Thứ tự gợi ý:

1. **Log out** khỏi Canvas.
2. **Tắt app/instance** đang chạy trong Studio.
3. Lưu kết quả cần cho báo cáo (ảnh, file kết quả dự đoán, chỉ số) **trước khi** xoá.
4. Xoá tài nguyên **của dự án** khi không còn cần: user profile/Domain (cuối đợt), model/endpoint nếu có, file tạm trên S3.
5. Kiểm tra tài nguyên còn sót, ví dụ: app còn chạy, endpoint, file system đi kèm Domain, bucket. Cách kiểm tra chính xác cần xác minh trên Console.
6. Ghi lại: đã dọn gì, còn gì (và vì sao), chi phí đang hiển thị kèm thời điểm.

> **End Lab không chứng minh đã cleanup.** Phải kiểm tra tài nguyên còn lại và có bằng chứng.

Không xoá tài nguyên không thuộc dự án của nhóm.

## 6. Bảo mật khi để repo ở chế độ public (khuyến nghị)

Không commit:

- Access key, secret key, session token, nội dung `~/.aws/credentials`, thông tin đăng nhập Learner Lab.
- Dữ liệu cá nhân thật, hoặc dataset không được phép phân phối lại.
- Ảnh/log lộ credentials hoặc URL có chữ ký (presigned URL).
- Account ID đầy đủ, ARN, tên bucket thật trong bản công khai (nếu không cần). **Bản gốc có Account ID lưu riêng để nộp**; bản công khai che thông tin định danh nhưng **không sửa kết quả**. Lưu ý: GVHD yêu cầu ảnh nộp **không cắt, không chỉnh sửa**, nên bản nộp cho GVHD luôn là bản gốc.

Trên AWS:

- S3: bật **Block Public Access**, mã hoá mặc định; chỉ lưu dữ liệu cần thiết.
- Dataset: ưu tiên dữ liệu công khai đã ẩn danh; kiểm tra giấy phép sử dụng.
- Nếu lỡ lộ credentials: ngừng dùng, báo GVHD/chủ tài khoản; xoá khỏi commit mới **chưa đủ** vì lịch sử Git vẫn còn.

## 7. Rủi ro cần xác minh sớm (tuần 1)

| Rủi ro | Cách xử lý |
|---|---|
| `LabRole` không đủ quyền tạo Domain/mở Canvas | Làm theo hướng dẫn Learner Lab; nếu vẫn lỗi, ghi BLOCKED + ảnh lỗi, hỏi GVHD ngay |
| Standard build chạy lâu, có thể vượt thời lượng một phiên Lab | Thử build nhỏ trước; kiểm tra build có tiếp tục khi phiên Lab hết hạn hay không |
| Hết ngân sách Lab | Theo dõi mỗi phiên; log out Canvas; dùng dataset nhỏ vừa đủ |
| Dataset không phù hợp (quá ít dòng, mất cân bằng nặng) | Kiểm tra điều kiện tối thiểu của Canvas trong tài liệu AWS trước khi chốt |

Tham khảo (nên đọc trực tiếp): tài liệu SageMaker Canvas trên docs.aws.amazon.com và hướng dẫn Learner Lab của khoá học.
