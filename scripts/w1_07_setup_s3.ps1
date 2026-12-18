<#
.SYNOPSIS
    Script PowerShell mau cho W1-07: tao S3 bucket o us-east-1, bat Block Public Access,
    ma hoa SSE-S3 (AES256), gan tag Project/Owner va upload 3 file CSV vao data/.
.NOTES
    - Thay <BUCKET_NAME> bang ten bucket duy nhat toan cau truoc khi chay.
    - Khong luu ten bucket that hay AWS credentials vao Git.
#>

param(
    [Parameter(Mandatory = $true)]
    [string]$BucketName = "<BUCKET_NAME>",
    [string]$Region = "us-east-1",
    [string]$OwnerId = "24110065"
)

if ($BucketName -eq "<BUCKET_NAME>") {
    Write-Error "Vui long truyen ten bucket that qua tham so -BucketName (vi du: -BucketName sagemaker-canvas-telco-24110065)."
    exit 1
}

Write-Host "1. Tao S3 bucket $BucketName tai region $Region..."
aws s3api create-bucket --bucket $BucketName --region $Region

Write-Host "2. Bat du 4 co Block Public Access..."
aws s3api put-public-access-block `
    --bucket $BucketName `
    --public-access-block-configuration "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"

Write-Host "3. Bat ma hoa mac dinh SSE-S3 (AES256)..."
aws s3api put-bucket-encryption `
    --bucket $BucketName `
    --server-side-encryption-configuration '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'

Write-Host "4. Gan tag Project=sagemaker-canvas-ml va Owner=$OwnerId..."
aws s3api put-bucket-tagging `
    --bucket $BucketName `
    --tagging "TagSet=[{Key=Project,Value=sagemaker-canvas-ml},{Key=Owner,Value=$OwnerId}]"

Write-Host "5. Upload train.csv, test.csv, test_features.csv vao s3://$BucketName/data/..."
aws s3 cp data/train.csv "s3://$BucketName/data/train.csv"
aws s3 cp data/test.csv "s3://$BucketName/data/test.csv"
aws s3 cp data/test_features.csv "s3://$BucketName/data/test_features.csv"

Write-Host "Hoan tat! Kiem tra lai:"
aws s3 ls "s3://$BucketName/data/"
