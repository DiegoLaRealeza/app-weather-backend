from pydantic import BaseModel


class WeatherCurrent(BaseModel):
    time: str | None = None
    temperature_celsius: float | None = None
    wind_speed_kmh: float | None = None
    weather_code: int | None = None


class WeatherResponse(BaseModel):
    latitude: float
    longitude: float
    timezone: str
    current: WeatherCurrent
