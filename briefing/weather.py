import os
import requests


WEATHER_ICONS = {
    "Clear": "☀️",
    "Clouds": "☁️",
    "Rain": "🌧️",
    "Drizzle": "🌦️",
    "Thunderstorm": "⛈️",
    "Snow": "❄️",
    "Mist": "🌫️",
    "Fog": "🌫️",
    "Haze": "🌫️",
}

WIND_DIRECTIONS = ["북", "북동", "동", "남동", "남", "남서", "서", "북서"]


def _wind_direction(deg: float) -> str:
    idx = round(deg / 45) % 8
    return WIND_DIRECTIONS[idx]


def get_weather(city: str = "Seoul", api_key: str | None = None) -> dict | None:
    key = api_key or os.getenv("OPENWEATHER_API_KEY")
    if not key:
        return None

    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": key, "units": "metric", "lang": "kr"}
        resp = requests.get(url, params=params, timeout=5)
        resp.raise_for_status()
        data = resp.json()

        main = data["weather"][0]["main"]
        icon = WEATHER_ICONS.get(main, "🌡️")
        wind_dir = _wind_direction(data["wind"].get("deg", 0))

        return {
            "city": city,
            "description": data["weather"][0]["description"],
            "icon": icon,
            "temp": round(data["main"]["temp"]),
            "feels_like": round(data["main"]["feels_like"]),
            "temp_min": round(data["main"]["temp_min"]),
            "temp_max": round(data["main"]["temp_max"]),
            "humidity": data["main"]["humidity"],
            "wind_speed": round(data["wind"].get("speed", 0) * 3.6),  # m/s → km/h
            "wind_dir": wind_dir,
        }
    except Exception:
        return None
