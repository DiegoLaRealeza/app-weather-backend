from pydantic import BaseModel


class ApiInfoResponse(BaseModel):
    name: str
    version: str
    docs_url: str
    api_prefix: str


class HealthResponse(BaseModel):
    status: str
    version: str
    service: str
