import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
import requests


OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

if not OPENWEATHER_API_KEY:
    raise ValueError("Set OPENWEATHER_API_KEY in environment.")
if not OPENAI_API_KEY:
    raise ValueError("Set OPENAI_API_KEY in environment.")

client = OpenAI(api_key=OPENAI_API_KEY)


def fetch_weather(lat, lon):
    url = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
    )
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def format_weather_summary(weather_data):
    forecasts = weather_data["list"][:5]
    lines = []
    for item in forecasts:
        lines.append(
            f"{item['dt_txt']}: {item['main']['temp']}°C, "
            f"{item['weather'][0]['description'].title()}, humidity {item['main']['humidity']}%"
        )
    return "\n".join(lines)


def ask_weather_bot(location, lat, lon):
    weather_data = fetch_weather(lat, lon)
    forecast_summary = format_weather_summary(weather_data)

    prompt = (
        f"You are a weather assistant. The user asked for the weather in {location}. "
        f"Here is the forecast summary:\n{forecast_summary}\n\n"
        "Provide a concise natural language weather update and suggestion for the next steps."
    )

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful weather assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=250,
        temperature=0.7,
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    location = "Delhi"
    lat = 28.6139
    lon = 77.2090
    answer = ask_weather_bot(location, lat, lon)
    print(answer)
