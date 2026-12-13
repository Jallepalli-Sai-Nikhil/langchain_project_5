import httpx
from langchain_core.tools import tool
from ._http import fetch_json


@tool
def get_weather(city: str) -> str:
    """Get current weather for a city. Use for weather questions."""
    city = city.strip()
    if not city:
        return "Please provide a city name."

    try:
        geo = fetch_json(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1},
        )
        results = geo.get("results")
        if not results:
            return f"City {city} not found."

        lat = results[0]["latitude"]
        lon = results[0]["longitude"]

        weather = fetch_json(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,wind_speed_10m",
            },
        )
        curr = weather["current"]
        return f"Weather in {city}: {curr['temperature_2m']}°C, wind {curr['wind_speed_10m']} km/h"
    except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError) as exc:
        return f"Unable to fetch weather for {city}: {exc}"


