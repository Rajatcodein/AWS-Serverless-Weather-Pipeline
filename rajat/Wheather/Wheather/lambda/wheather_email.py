import os
from dotenv import load_dotenv
import json
import urllib.parse
import urllib.request
import boto3
from botocore.exceptions import NoCredentialsError

load_dotenv()

# Read API key from environment (loaded from .env by load_dotenv)
API_KEY = os.environ.get("OPENWEATHER_API_KEY")
if not API_KEY:
    raise ValueError("Set OPENWEATHER_API_KEY in environment for Lambda.")

SES_REGION = os.environ.get("AWS_REGION", "us-east-1")
SENDER_EMAIL = os.environ.get("SES_SENDER_EMAIL")
if not SENDER_EMAIL:
    raise ValueError("Set SES_SENDER_EMAIL in environment for Lambda.")

DRY_RUN = str(os.environ.get("DRY_RUN", "false")).lower() in ("1", "true", "yes")

# If no AWS credentials exist, automatically fall back to dry-run mode.
if not DRY_RUN:
    session = boto3.Session()
    if session.get_credentials() is None:
        print(
            "WARNING: AWS credentials not found. Falling back to DRY_RUN mode.",
            flush=True,
        )
        DRY_RUN = True

ses_client = None
if not DRY_RUN:
    ses_client = boto3.client("ses", region_name=SES_REGION)


def fetch_weather(city):

    endpoint = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"q={urllib.parse.quote(city)}&appid={API_KEY}&units=metric"
    )

    with urllib.request.urlopen(endpoint) as response:
        if response.status != 200:
            body = response.read().decode("utf-8")
            raise Exception(f"Weather API Error: {body}")
        return json.loads(response.read().decode("utf-8"))


def generate_html_report(weather_data, city):

    html = f"""
    <html>
    <body>

    <h2>Daily Weather Forecast - {city}</h2>

    <table border="1" cellpadding="5" cellspacing="0">
        <tr>
            <th>Date Time</th>
            <th>Temperature (°C)</th>
            <th>Humidity (%)</th>
            <th>Weather</th>
            <th>Wind Speed</th>
        </tr>
    """

    forecast_list = weather_data["list"][:10]

    for item in forecast_list:

        dt = item["dt_txt"]

        temp = item["main"]["temp"]

        humidity = item["main"]["humidity"]

        weather_desc = item["weather"][0]["description"]

        wind_speed = item["wind"]["speed"]

        html += f"""
        <tr>
            <td>{dt}</td>
            <td>{temp}</td>
            <td>{humidity}</td>
            <td>{weather_desc}</td>
            <td>{wind_speed} m/s</td>
        </tr>
        """

    html += """
    </table>

    <br>

    <p>
        Generated Automatically using AWS Lambda
    </p>

    </body>
    </html>
    """

    return html


def send_email(receiver_email, subject, html_body):
    if DRY_RUN:
        print("DRY_RUN enabled — would send email to:", receiver_email, flush=True)
        print("Subject:", subject, flush=True)
        print("HTML body (truncated 1000 chars):\n", html_body[:1000], flush=True)
        return {"MessageId": "dry-run-message-id", "ResponseMetadata": {"HTTPStatusCode": 200}}

    try:
        response = ses_client.send_email(
            Source=SENDER_EMAIL,

            Destination={
                "ToAddresses": [receiver_email]
            },

            Message={
                "Subject": {
                    "Data": subject
                },

                "Body": {
                    "Html": {
                        "Data": html_body
                    }
                }
            }
        )

        return response
    except NoCredentialsError:
        print(
            "WARNING: AWS credentials not found during SES send. Falling back to DRY_RUN mode.",
            flush=True,
        )
        print("DRY_RUN enabled — would send email to:", receiver_email, flush=True)
        print("Subject:", subject, flush=True)
        print("HTML body (truncated 1000 chars):\n", html_body[:1000], flush=True)
        return {"MessageId": "dry-run-message-id", "ResponseMetadata": {"HTTPStatusCode": 200}}


def send_weather_email(city, receiver_email):

    weather_data = fetch_weather(city)

    html_report = generate_html_report(
        weather_data,
        city
    )

    subject = f"Weather Forecast Report - {city}"

    email_response = send_email(
        receiver_email,
        subject,
        html_report
    )

    return email_response