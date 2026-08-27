# AWS Examples

## Serverless API Example

User: `Deploy a Python API on AWS with low operations overhead.`

Agent approach:

1. Recommend API Gateway plus Lambda for low to moderate traffic.
2. Store secrets in Secrets Manager or SSM Parameter Store.
3. Use CloudWatch logs and alarms.
4. Add least-privilege IAM for only required downstream services.
5. Mention when ECS or App Runner may be a better fit.

Example answer:

```text
Use API Gateway HTTP API in front of Lambda, package the Python app with its dependencies, and store configuration in environment variables backed by Secrets Manager. Add CloudWatch alarms for error rate, duration, and throttles.
```

## IAM Example

User: `Give a Lambda permission to read one S3 bucket prefix.`

Example policy shape:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::example-bucket/input/*"
    },
    {
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::example-bucket",
      "Condition": {
        "StringLike": {
          "s3:prefix": ["input/*"]
        }
      }
    }
  ]
}
```
