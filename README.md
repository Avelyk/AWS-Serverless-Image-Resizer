# Event-Driven Serverless Image Resizer (AWS Lambda & S3)

An automated, zero-server image processing pipeline built on AWS. Whenever a user uploads an image to a source Amazon S3 bucket, an `ObjectCreated` event trigger automatically invokes a Python 3.13 AWS Lambda function packaged with a Pillow (`PIL`) Lambda Layer, resizing the image in memory to a `300x300` thumbnail and writing the optimized output to a dedicated destination S3 bucket.

---

## Architecture

```text
[User Uploads Image]
         │
         ▼
┌──────────────────────────────┐
│  Source S3 Bucket            │
│  avelyk-image-uploads-demo   │
└──────────────┬───────────────┘
               │ S3 Event Notification (s3:ObjectCreated:*)
               ▼
┌──────────────────────────────┐     ┌───────────────────────────┐
│  AWS Lambda (Python 3.13)    │────▶│  Amazon CloudWatch Logs   │
│  AutoImageResizer            │     │  Execution & Error Audit  │
│  + Pillow (PIL) Layer        │     └───────────────────────────┘
└──────────────┬───────────────┘
               │ Least-Privilege IAM (s3:PutObject)
               ▼
┌──────────────────────────────┐
│  Destination S3 Bucket       │
│  avelyk-image-thumbnails-demo│
└──────────────────────────────┘
