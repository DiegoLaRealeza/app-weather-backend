import httpx
from fastapi import APIRouter, HTTPException, Query

from app.schemas.weather import WeatherResponse
from app.services.weather_service import WeatherService


router = APIRouter(prefix="/weather", tags=["Weather"])
weather_service = WeatherService()


@router.get("/current", response_model=WeatherResponse)
async def get_current_weather(
    latitude: float | None = Query(default=None, ge=-90, le=90),
    longitude: float | None = Query(default=None, ge=-180, le=180),
):
    try:
        return await weather_service.get_current_weather(
            latitude=latitude,
            longitude=longitude,
        )
    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=502,
            detail={
                "code": "UPSTREAM_ERROR",
                "message": "El proveedor del clima devolvio un error.",
            },
        ) from exc
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502,
            detail={
                "code": "UPSTREAM_UNAVAILABLE",
                "message": "No fue posible conectar con el proveedor del clima.",
            },
        ) from exc
