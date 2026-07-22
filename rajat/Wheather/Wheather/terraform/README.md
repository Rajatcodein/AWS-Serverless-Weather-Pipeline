# Terraform Deployment Instructions

This directory contains Terraform configuration to deploy the AWS Lambda weather email solution.

## Prerequisites

- Install Terraform 1.3+.
- Configure AWS credentials with access to create VPC, Lambda, IAM, SES, CloudWatch/EventBridge.
- Verify the SES sender email in the AWS region you plan to use.

## Files

- `versions.tf` - Terraform version and provider requirements.
- `variables.tf` - AWS region, API key, SES sender email, and network CIDR variables.
- `main.tf` - VPC, subnets, NAT gateway, Lambda, IAM, SES permissions, and schedule rule.
- `terraform.tfvars.example` - Example variable values.

## Steps

1. Copy the example file:

```powershell
Copy-Item terraform\terraform.tfvars.example terraform\terraform.tfvars
```

2. Edit `terraform/terraform.tfvars` and fill in:

- `openweather_api_key`
- `ses_sender_email`
- `aws_region`

3. Initialize the working directory:

```powershell
cd terraform
terraform init
```

4. Validate the configuration:

```powershell
terraform validate
```

5. Create an execution plan:

```powershell
terraform plan -out=tfplan
```

6. Review the plan. When ready, apply it:

```powershell
terraform apply "tfplan"
```

7. To destroy the infrastructure cleanly:

```powershell
terraform destroy
```

## Notes

- `aws_cloudwatch_event_rule.daily` schedules the Lambda daily at 06:00 UTC.
- The Lambda function runs in a private subnet with NAT access to call the OpenWeather API.
- SES email permissions are granted with a least-privilege policy for send actions.
