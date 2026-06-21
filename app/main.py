from fastapi import FastAPI

from app.core.errors import register_error_handlers
from app.schemas.meta import ApiInfoResponse, HealthResponse
from app.routers.weather import router as weather_router

API_PREFIX = "/api/v1"
API_VERSION = "0.2.0"


def create_app() -> FastAPI:
    app = FastAPI(
        title="Weather API",
        description="API base para consultar informacion del clima.",
        version=API_VERSION,
    )

    register_error_handlers(app)

    app.include_router(weather_router, prefix=API_PREFIX)

    @app.get("/", response_model=ApiInfoResponse, tags=["Meta"])
    async def read_root():
        return ApiInfoResponse(
            name="Weather API",
            version=API_VERSION,
            docs_url="/docs",
            api_prefix=API_PREFIX,
        )

    @app.get("/health", response_model=HealthResponse, tags=["Meta"])
    async def health_check():
        return HealthResponse(
            status="ok",
            version=API_VERSION,
            service="weather-api",
        )

    return app


app = create_app()
