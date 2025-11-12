"""
Health check endpoint.

Provides a simple endpoint to verify that the API is running
and responsive. Used for monitoring and health checks.
"""
from fastapi import APIRouter, status

from app.core.config import settings
from app.models.schemas import HealthCheckResponse


router = APIRouter()


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    status_code=status.HTTP_200_OK,
    summary="Health Check",
    description="Check if the API is running and responsive",
    tags=["Health"],
    responses={
        200: {
            "description": "API is healthy and running",
            "content": {
                "application/json": {
                    "example": {"status": "healthy", "version": "0.1.0"}
                }
            },
        }
    },
)
async def health_check() -> HealthCheckResponse:
    """
    Health check endpoint.

    Returns the current status and version of the API.
    This endpoint is typically used by:
    - Load balancers to check if the service is alive
    - Monitoring systems to track uptime
    - CI/CD pipelines to verify deployment success

    Returns:
        HealthCheckResponse: Object containing status and version

    Example:
        ```python
        response = await client.get("/api/v1/health")
        # {
        #     "status": "healthy",
        #     "version": "0.1.0"
        # }
        ```
    """
    return HealthCheckResponse(status="healthy", version=settings.VERSION)
