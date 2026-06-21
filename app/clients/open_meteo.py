from typing import Any

import httpx

from app.core.config import settings


class OpenMeteoClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = base_url or settings.open_meteo_base_url

    async def get_forecast(self, latitude: float, longitude: float) -> dict[str, Any]:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m,weather_code",
            "timezone": settings.default_timezone,
        }

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
