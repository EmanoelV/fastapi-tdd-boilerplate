"""
Core configuration module.

Manages application settings using Pydantic Settings.
Loads configuration from environment variables with sensible defaults.
"""
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    All settings can be overridden by environment variables.
    For example, to override APP_NAME, set the APP_NAME environment variable.

    Attributes:
        APP_NAME: Name of the application
        VERSION: Current version of the application
        DEBUG: Enable debug mode (more verbose logging, auto-reload, etc.)
        API_PREFIX: URL prefix for all API endpoints (must start with /)

    Examples:
        >>> settings = Settings()
        >>> print(settings.APP_NAME)
        'FastAPI TDD Project'

        >>> import os
        >>> os.environ['DEBUG'] = 'false'
        >>> settings = Settings()
        >>> print(settings.DEBUG)
        False
    """

    APP_NAME: str = Field(
        default="FastAPI TDD Project", description="Name of the application"
    )

    VERSION: str = Field(
        default="0.1.0", description="Current version of the application"
    )

    DEBUG: bool = Field(
        default=True,
        description="Enable debug mode with verbose logging and auto-reload",
    )

    API_PREFIX: str = Field(
        default="/api/v1",
        description="URL prefix for all API endpoints (must start with /)",
    )

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=True, extra="ignore"
    )

    @field_validator("API_PREFIX")
    @classmethod
    def validate_api_prefix(cls, v: str) -> str:
        """
        Validate that API_PREFIX starts with a forward slash.

        Args:
            v: The API_PREFIX value to validate

        Returns:
            The validated API_PREFIX (with leading / if it was missing)

        Examples:
            >>> Settings.validate_api_prefix("api/v1")
            '/api/v1'
            >>> Settings.validate_api_prefix("/api/v1")
            '/api/v1'
        """
        if not v.startswith("/"):
            v = f"/{v}"
        return v


# Global settings instance
settings = Settings()
