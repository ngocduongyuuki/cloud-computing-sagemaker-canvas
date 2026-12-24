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

## Kiểm tra, triển khai và dọn dẹp (`W3-05` — region `us-east-1` hoặc `us-west-2`)

### 1. Kiểm tra cú pháp template
- **Qua AWS Console:** mở **CloudFormation → Create stack → With new resources (standard) → Upload a template file** và chọn `infra/s3-bucket.yaml` (CloudFormation tự kiểm tra cú pháp YAML và schema trước khi sang bước nhập Parameters).
- **Qua AWS CLI / Python (`boto3`):**
  - `aws cloudformation validate-template --template-body file://infra/s3-bucket.yaml`
  - *Lưu ý trên Windows:* nếu AWS CLI báo lỗi giải mã UTF-8 do comment tiếng Việt ở dòng 1, dùng `boto3` đọc file với `encoding="utf-8"` hoặc bỏ ký tự có dấu ở dòng comment đầu tiên trước khi gọi CLI.

### 2. Triển khai stack (Deploy)
- Trên Console hoặc CLI, truyền 3 tham số:
  - `BucketName`: tên bucket duy nhất toàn cầu (ví dụ `sagemaker-canvas-cfn-24110065`)
  - `ProjectTag`: `sagemaker-canvas-ml`
  - `OwnerTag`: `24110065` (hoặc `24110038`)
- Ví dụ lệnh CLI:
  ```bash
  aws cloudformation create-stack \
    --stack-name sagemaker-canvas-s3-24110065 \
    --template-body file://infra/s3-bucket.yaml \
    --parameters ParameterKey=BucketName,ParameterValue=sagemaker-canvas-cfn-24110065 \
                 ParameterKey=ProjectTag,ParameterValue=sagemaker-canvas-ml \
                 ParameterKey=OwnerTag,ParameterValue=24110065 \
    --region us-east-1
  ```
- Sau khi stack đạt `CREATE_COMPLETE`, kiểm tra mục **Outputs** (`BucketName`) và vào S3 kiểm tra đủ 4 cờ Block Public Access, mã hoá `AES256`, tag `Project` & `Owner`.

### 3. Dọn dẹp tài nguyên (`W4-03` / sau khi test)
1. **Làm rỗng bucket trước** (CloudFormation không thể xoá bucket còn object):
   - Trên S3 Console: chọn bucket → **Empty** → xác nhận `permanently delete`.
   - Hoặc CLI: `aws s3 rm s3://<BucketName> --recursive`
2. **Xoá CloudFormation stack:**
   - Trên CloudFormation Console: chọn stack → **Delete**.
   - Hoặc CLI: `aws cloudformation delete-stack --stack-name sagemaker-canvas-s3-24110065 --region us-east-1`
