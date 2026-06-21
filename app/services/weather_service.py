from app.clients.open_meteo import OpenMeteoClient
from app.core.config import settings
from app.schemas.weather import WeatherCurrent, WeatherResponse


class WeatherService:
    def __init__(self, client: OpenMeteoClient | None = None) -> None:
        self.client = client or OpenMeteoClient()

    async def get_current_weather(
        self,
        latitude: float | None = None,
        longitude: float | None = None,
    ) -> WeatherResponse:
        resolved_latitude = latitude if latitude is not None else settings.default_latitude
        resolved_longitude = longitude if longitude is not None else settings.default_longitude

        payload = await self.client.get_forecast(resolved_latitude, resolved_longitude)
        current = payload.get("current", {})

        return WeatherResponse(
            latitude=payload.get("latitude", resolved_latitude),
            longitude=payload.get("longitude", resolved_longitude),
            timezone=payload.get("timezone", settings.default_timezone),
            current=WeatherCurrent(
                time=current.get("time"),
                temperature_celsius=current.get("temperature_2m"),
                wind_speed_kmh=current.get("wind_speed_10m"),
                weather_code=current.get("weather_code"),
            ),
        )
