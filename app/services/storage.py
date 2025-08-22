import os, boto3, uuid
S3_BUCKET=os.getenv("S3_BUCKET"); S3_REGION=os.getenv("S3_REGION")
S3_KEY=os.getenv("S3_ACCESS_KEY"); S3_SECRET=os.getenv("S3_SECRET_KEY")
s3=boto3.client("s3", region_name=S3_REGION, aws_access_key_id=S3_KEY, aws_secret_access_key=S3_SECRET)
def put_bytes(prefix: str, filename: str, data: bytes, content_type: str):
    asset_id=str(uuid.uuid4()); key=f"{prefix}/{asset_id}_{filename}"
    s3.put_object(Bucket=S3_BUCKET, Key=key, Body=data, ContentType=content_type)
    return asset_id, key, f"s3://{S3_BUCKET}/{key}"