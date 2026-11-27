import boto3
from app import process_upload


def test_upload_saves_file():
    upload_id = process_upload("test.txt", b"hello")
    body = boto3.client("s3").get_object(
        Bucket="gitops-uploads", Key="test.txt"
    )["Body"].read()
    assert body == b"hello"
    assert upload_id