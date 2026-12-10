Bản nháp do AI hỗ trợ soạn. Sinh viên phải đọc, hiểu và chỉnh sửa trước khi nộp.

# Hướng dẫn template CloudFormation (S3 bucket)

Trạng thái: chưa kiểm chứng deploy trên Learner Lab (kiểm tra ở task W3-05).

## Giải thích từng phần trong `infra/s3-bucket.yaml`

- **Parameters:** các giá trị truyền vào khi tạo stack.
  - `BucketName`: tên S3 bucket (phải duy nhất trên toàn AWS, không đặt giá trị mặc định).
  - `ProjectTag`: giá trị tag `Project`, mặc định `sagemaker-canvas-ml`.
  - `OwnerTag`: giá trị tag `Owner` (mã số sinh viên của người tạo, ví dụ `24110038` hoặc `24110065`).
- **Resources (`ProjectDatasetBucket`):** tạo đúng một tài nguyên `AWS::S3::Bucket`, không tạo IAM user hay role, không gán cứng Account ID hay region.
  - `PublicAccessBlockConfiguration`: bật đủ 4 cờ (`BlockPublicAcls`, `BlockPublicPolicy`, `IgnorePublicAcls`, `RestrictPublicBuckets`) để chặn truy cập công khai.
  - `BucketEncryption`: bật mã hoá mặc định phía server bằng SSE-S3 (`AES256`).
  - `Tags`: gắn hai tag `Project` và `Owner` lấy từ Parameters.
- **Outputs:** trả về `BucketName` sau khi tạo xong để tiện đối chiếu.

## Kiểm tra và dọn dẹp (thực hiện ở W3-05 trên `us-east-1` hoặc `us-west-2`)

- Kiểm tra cú pháp template bằng `aws cloudformation validate-template --template-body file://infra/s3-bucket.yaml` trong phiên Lab.
- Khi dọn dẹp tài nguyên cuối đợt (W4-03): làm rỗng bucket trước rồi mới xoá stack CloudFormation.
