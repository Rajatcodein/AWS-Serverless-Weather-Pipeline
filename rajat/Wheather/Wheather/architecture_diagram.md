# Architecture Diagram

This solution uses the following AWS services:

- **AWS Lambda**: executes daily weather fetch and email sending logic.
- **AWS SES**: sends emails from a verified sender address.
- **AWS CloudWatch Events / EventBridge**: schedules Lambda invocation daily.
- **AWS VPC**: provides network segmentation for the Lambda function.
- **AWS NAT Gateway**: allows Lambda to access external weather APIs safely.

## Architecture Diagram

```
[OpenWeather API] --> [NAT Gateway] --> [Private Subnet] --> [Lambda Function]
                                         |
                                         v
                                  [AWS SES (Public)]

[CloudWatch Event] --> [Lambda Function]
```

## Notes

- The Lambda function uses environment variables for API key and sender email.
- The VPC includes both public and private subnets; the Lambda function runs in the private subnet with NAT access.
- The architecture separates compute from email delivery and only uses SES for outbound email.
