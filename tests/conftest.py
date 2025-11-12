"""
Pytest configuration and shared fixtures.
"""
from typing import AsyncGenerator

from httpx import AsyncClient
import pytest

from app.main import app


@pytest.fixture
async def client() -> AsyncGenerator[AsyncClient, None]:
    """
    Async test client fixture.

    Yields:
        AsyncClient: HTTP client for testing FastAPI endpoints
    """
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
