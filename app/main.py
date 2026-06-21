from fastapi import FastAPI

from app.routers.weather import router as weather_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Weather API",
        description="API base para consultar informacion del clima.",
        version="0.2.0",
    )

    app.include_router(weather_router)

    @app.get("/")
    async def read_root():
        return {"message": "Hello World"}

    @app.get("/health")
    async def health_check():
        return {"status": "ok"}

    return app


app = create_app()
