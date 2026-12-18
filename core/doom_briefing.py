"""Plain-text data for the opening briefing."""
from datetime import datetime
import os

import requests


def greeting(hour: int) -> str:
    period = "morning" if hour < 12 else "afternoon" if hour < 18 else "evening"
    return f"Good {period}, sir. Doom has your briefing."


def upcoming_today(routines, now: datetime) -> list[str]:
    entries = []
    for routine in routines:
        timestamp = routine.get("next_ts")
        if (not routine.get("enabled") or routine.get("system") or not timestamp
                or routine.get("trigger", {}).get("type") != "time"):
            continue
        when = datetime.fromtimestamp(timestamp)
        if when.date() == now.date() and when >= now:
            entries.append((when, " ".join(routine.get("name", "Scheduled routine").split())))
    return [f"{when:%H:%M}, {name}" for when, name in sorted(entries)]


def city_weather(city: str) -> str:
    """Fetch one daily summary for a city the user explicitly configured."""
    key = os.getenv("OPEN_METEO_API_KEY", "").strip()

    def query(url, params):
        if key:
            params["apikey"] = key
        response = requests.get(url, params=params, timeout=(2, 3))
        response.raise_for_status()
        return response.json()

    try:
        geo = "customer-geocoding-api" if key else "geocoding-api"
        matches = query(f"https://{geo}.open-meteo.com/v1/search",
                        {"name": city, "count": 1, "language": "en"})
        place = matches["results"][0]
        api = "customer-api" if key else "api"
        daily = query(f"https://{api}.open-meteo.com/v1/forecast", {
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": 1,
        })["daily"]
        low = round(daily["temperature_2m_min"][0])
        high = round(daily["temperature_2m_max"][0])
        rain = daily.get("precipitation_probability_max", [None])[0]
        if rain is not None:
            rain = round(rain)
        location = ", ".join(item for item in (place["name"], place.get("country")) if item)
    except (requests.RequestException, IndexError, KeyError, OverflowError, TypeError, ValueError):
        return ""
    description = f"{location} today. Low {low}, high {high} degrees Celsius."
    if rain is not None:
        description += f" {rain} percent chance of precipitation."
    return description
