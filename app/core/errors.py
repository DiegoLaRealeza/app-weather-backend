from datetime import datetime, timezone
from typing import Any

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field


class ErrorItem(BaseModel):
    field: str | None = None
    message: str
    value: Any | None = None
    location: list[str | int] | None = None


class ErrorEnvelope(BaseModel):
    code: str
    message: str
    details: list[ErrorItem] | None = None
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    path: str | None = None


def _normalize_details(details: Any) -> list[ErrorItem] | None:
    if not isinstance(details, list):
        return None

    normalized: list[ErrorItem] = []
    for item in details:
        if isinstance(item, dict):
            normalized.append(ErrorItem(**item))

    return normalized or None


def _build_error_payload(
    *,
    request: Request,
    code: str,
    message: str,
    details: Any = None,
) -> dict[str, Any]:
    envelope = ErrorEnvelope(
        code=code,
        message=message,
        details=_normalize_details(details),
        path=request.url.path,
    )
    return {"error": envelope.model_dump()}


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    status_code = getattr(exc, "status_code", 500)
    detail = getattr(exc, "detail", None)

    if isinstance(detail, dict):
        code = str(detail.get("code", "HTTP_ERROR"))
        message = str(detail.get("message", "Request failed"))
        details = detail.get("details")
    else:
        code = "HTTP_ERROR"
        message = str(detail or "Request failed")
        details = None

    return JSONResponse(
        status_code=status_code,
        content=_build_error_payload(
            request=request,
            code=code,
            message=message,
            details=details,
        ),
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    details = []
    for error in exc.errors():
        location = list(error.get("loc", []))
        field = ".".join(str(part) for part in location if part != "body") or None
        details.append(
            {
                "field": field,
                "message": error.get("msg", "Invalid value"),
                "value": error.get("input"),
                "location": location or None,
            }
        )

    return JSONResponse(
        status_code=422,
        content=_build_error_payload(
            request=request,
            code="VALIDATION_ERROR",
            message="Request validation failed",
            details=details,
        ),
    )


async def internal_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content=_build_error_payload(
            request=request,
            code="INTERNAL_SERVER_ERROR",
            message="Unexpected server error",
        ),
    )


def register_error_handlers(app) -> None:
    from fastapi import HTTPException

    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, internal_exception_handler)
