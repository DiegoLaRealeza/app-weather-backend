from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    open_meteo_base_url: str = os.getenv(
        "OPEN_METEO_BASE_URL",
        "https://api.open-meteo.com/v1/forecast",
    )
    default_latitude: float = float(os.getenv("DEFAULT_LATITUDE", "-12.0464"))
    default_longitude: float = float(os.getenv("DEFAULT_LONGITUDE", "-77.0428"))
    default_timezone: str = os.getenv("DEFAULT_TIMEZONE", "America/Lima")


settings = Settings()
