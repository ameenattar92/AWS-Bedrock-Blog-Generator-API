import boto3
import botocore.config
import json
from datetime import datetime


def blog_generate_using_bedrock(blogtopic: str) -> str:
    prompt = f"""<|begin_of_text|><|start_header_id|>user<|end_header_id|>
Write a 200 word blog on the topic {blogtopic}
<|eot_id|><|start_header_id|>assistant<|end_header_id|>
"""

    body = {
        "prompt": prompt,
        "max_gen_len": 512,
        "temperature": 0.5,
        "top_p": 0.9
    }

    try:
        bedrock = boto3.client(
            "bedrock-runtime",
            region_name="us-east-1",
            config=botocore.config.Config(
                read_timeout=300,
                retries={"max_attempts": 3}
            )
        )

        response = bedrock.invoke_model(
            body=json.dumps(body),
            modelId="meta.llama3-70b-instruct-v1:0",
            contentType="application/json",
            accept="application/json"
        )

        response_body = json.loads(response["body"].read())
        blog_details = response_body["generation"]
        return blog_details

    except Exception as e:
        print(f"Error generating the blog: {e}")
        return ""


def save_blog_details_s3(s3_key, s3_bucket, generate_blog):
    s3 = boto3.client("s3")

    try:
        s3.put_object(
            Bucket=s3_bucket,
            Key=s3_key,
            Body=generate_blog
        )
        print("Code saved to s3")
    except Exception as e:
        print(f"Error when saving the code to s3: {e}")


def lambda_handler(event, context):
    try:
        request_body = json.loads(event["body"])
        blogtopic = request_body["blog_topic"]

        generate_blog = blog_generate_using_bedrock(blogtopic=blogtopic)

        if generate_blog:
            current_time = datetime.now().strftime("%H%M%S")
            s3_key = f"blog-output/{current_time}.txt"
            s3_bucket = "awsbedrockapp7838"
            save_blog_details_s3(s3_key, s3_bucket, generate_blog)

            return {
                "statusCode": 200,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "message": "Blog generation completed",
                    "s3_key": s3_key,
                    "blog": generate_blog
                })
            }

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "No blog was generated"
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "error": str(e)
            })
        }