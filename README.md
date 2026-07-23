# AWS-Serverless-Weather-Pipeline
# Weather Forecast Email Project

This workspace contains an AWS-compatible weather forecast email solution and supporting notebooks.

## Deliverables

- `notebook_1_Rajat.ipynb` – fetches weather forecast using lat/long and visualizes it with charts.
- `notebook_2_Rajat.ipynb` – defines an email-sending function and demonstrates email delivery.
- `notebook_3_Rajat.ipynb` – combines weather retrieval and email delivery into one runnable notebook.
- `lambda/lambda_function.py` and `lambda/wheather_email.py` – AWS Lambda handler and SES-based email implementation.
- `requirements.txt` – Python dependencies.
- `terraform/` – AWS infrastructure-as-code for VPC, subnet, Lambda, and scheduling.
- `weather_bot.py` – bonus LLM-based weather bot service using OpenAI.
- `architecture_diagram.md` – architecture description and diagram.

## Environment Variables

Set the following environment variables before running the notebooks or deploying:

- `OPENWEATHER_API_KEY`
- `SENDER_EMAIL`
- `EMAIL_PASSWORD`
- `SMTP_SERVER` (optional, default: `smtp.gmail.com`)
- `SMTP_PORT` (optional, default: `587`)
- `SES_SENDER_EMAIL` (for AWS Lambda SES email sender)
- `AWS_REGION` (optional, default: `us-east-1`)

## Usage

### Notebook Workflow

1. Open `notebook_1_Rajat.ipynb` and update `lat`/`lon` values.
2. Open `notebook_2_Rajat.ipynb` and configure your email settings.
3. Open `notebook_3_Rajat.ipynb` and set `lat`, `lon`, and `receiver_email`, then run the notebook to send weather email.

### AWS Deployment

The `terraform/` directory contains an example AWS deployment for a Lambda function running inside a VPC with daily scheduling and SES email permissions.

### Bonus Weather Bot

Run `weather_bot.py` with a location and OpenAI API key to generate natural language weather responses.
