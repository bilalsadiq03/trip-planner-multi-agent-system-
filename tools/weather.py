import os
import requests
from schemas import WeatherResult
from dotenv import load_dotenv

load_dotenv()


def get_weather(city: str) -> WeatherResult:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise ValueError("OPENWEATHER_API_KEY not set")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
    }

    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    return WeatherResult(
        city=city,
        temperature_c=data["main"]["temp"],
        condition=data["weather"][0]["description"],
    )
