import os
import uuid
import datetime
import boto3

BUCKET = os.getenv("BUCKET_NAME", "gitops-uploads")
TABLE = os.getenv("TABLE_NAME", "upload-records")
QUEUE = os.getenv("QUEUE_NAME", "upload-events")


def process_upload(filename, content):
    s3 = boto3.client("s3")
    table = boto3.resource("dynamodb").Table(TABLE)
    sqs = boto3.client("sqs")

    upload_id = str(uuid.uuid4())
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()

    s3.put_object(Bucket=BUCKET, Key=filename, Body=content)
    table.put_item(Item={"id": upload_id, "filename": filename, "time": now})
    queue_url = sqs.get_queue_url(QueueName=QUEUE)["QueueUrl"]
    sqs.send_message(QueueUrl=queue_url, MessageBody="uploaded " + filename)
    return upload_id


if __name__ == "__main__":
    print("Saved upload with id:", process_upload("hello.txt", b"Hello from Floci"))