"""
Pydantic schemas for request/response models.

This module contains all Pydantic models used for:
- Request validation
- Response serialization
- API documentation (Swagger/OpenAPI)
"""
from pydantic import BaseModel, Field


class HealthCheckResponse(BaseModel):
    """
    Response model for health check endpoint.

    Used to validate that the API is running and responsive.
    Returns the current status and version of the application.

    Attributes:
        status: Current status of the API ("healthy" or "unhealthy")
        version: Current version of the application

    Examples:
        >>> response = HealthCheckResponse(status="healthy", version="0.1.0")
        >>> response.status
        'healthy'
        >>> response.model_dump()
        {'status': 'healthy', 'version': '0.1.0'}
    """

    status: str = Field(
        ..., description="Current status of the API", examples=["healthy", "unhealthy"]
    )

    version: str = Field(
        ...,
        description="Current version of the application",
        examples=["0.1.0", "1.0.0"],
    )

    model_config = {
        "json_schema_extra": {"examples": [{"status": "healthy", "version": "0.1.0"}]}
    }
