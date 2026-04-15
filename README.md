# Gen AI Blog Generator using AWS Bedrock, Lambda, API Gateway & S3.

A serverless API that uses AWS Lambda, Amazon API Gateway, and AWS Bedrock (Meta Llama 3 70B Instruct) to generate short blogs from a given topic and optionally save them to S3.

---

## Features

- Endpoint for generating AI‑powered blog content.
- Powered by `meta.llama3-70b-instruct-v1:0` on AWS Bedrock.
- Automatically saves the generated blog to an S3 bucket.
- CloudWatch–ready logging and Lambda–compatible packaging.

---

## Prerequisites

- AWS account with access to:
  - Lambda
  - API Gateway (REST API or HTTP API)
  - AWS Bedrock (`meta.llama3-70b-instruct-v1:0`)
  - S3 (for storage)
- AWS Lambda execution role with:
  - `bedrock:InvokeModel`
  - `s3:PutObject` (for your bucket, e.g., `awsbedrockapp7838`)

---

## Deployment (AWS Lambda + API Gateway)

1. Deploy the Lambda function using the provided Python code.

2. Create an API in API Gateway (REST or HTTP API) with:
   - Method: `POST`
   - Path: `/blog-generation`
   - Integration: Lambda Proxy (to your Lambda function)

3. Deploy the API to a stage (e.g., `dev`).

4. Make the Lambda handler return a valid JSON response suitable for API Gateway proxy integration.

---

## API Usage

### Endpoint
POST https://<API_ID>.execute-api.<REGION>.amazonaws.com/dev/blog-generation


(Replace `dev` with your stage if needed.)

### Request Body

```json
{
  "blog_topic": "Machine Learning and Generative AI"
}
```

### Headers

```text
Content-Type: application/json
```

### Response

On success:

```json
{
  "message": "Blog generation completed",
  "s3_key": "blog-output/HMS.txt",
  "blog": "<generated blog text>"
}
```

On failure, you get a `500` status with an `error` field.

---

## Lambda Function

The Lambda function:

- Parses `event["body"]` as JSON to extract `blog_topic`.
- Calls `blog_generate_using_bedrock(blogtopic)` via Bedrock.
- If successful:
  - Generates a filename using current time (e.g., `blog-output/173015.txt`).
  - Saves the blog text to the configured S3 bucket.
- Returns a standard JSON response compatible with API Gateway proxy integration.

---

## Environment / Requirements

- Runtime: Python 3.12+ (or supported by your Lambda environment).
- Libraries:
  - `boto3`
  - `botocore`
  - (No extra packages are required beyond what AWS Lambda provides by default.)

---

## Security and Permissions

- Do not embed secrets in the code.
- Use IAM roles/policies instead of hard‑coded credentials.
- Review least‑privilege permissions for:
  - `bedrock:InvokeModel`
  - `s3:PutObject` on the target bucket.

---

## License

This project is intended for educational and personal use. You may modify and extend it under your own terms.