import os
import traceback
from wheather_email import send_weather_email


def lambda_handler(event, context):
    print("Received event:", event, flush=True)

    try:
        city = event.get("city", os.environ.get("DEFAULT_CITY", "Delhi"))
        receiver_email = event.get(
            "receiver_email",
            os.environ.get("DEFAULT_RECEIVER_EMAIL", "receiver@example.com")
        )

        response = send_weather_email(city, receiver_email)

        return {
            "statusCode": 200,
            "body": {
                "message": "Weather Email Sent Successfully",
                "city": city,
                "email": receiver_email,
                "ses_response": str(response)
            }
        }

    except Exception as e:
        print("Error in lambda_handler:", str(e), flush=True)
        traceback.print_exc()
        return {
            "statusCode": 500,
            "body": {
                "error": str(e)
            }
        }
if __name__ == "__main__":
    print(
        "Lambda execution completed.",
        lambda_handler({"city": "Mumbai", "receiver_email": "rajatguptasuperset@gmail.com"}, None),
        flush=True,
    )

