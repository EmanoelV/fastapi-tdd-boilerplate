"""
Main FastAPI application.

This module initializes the FastAPI application with all necessary
configuration, middleware, routers, and documentation settings.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.endpoints import health
from app.core.config import settings


# Initialize FastAPI application with metadata
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="""
    ## FastAPI TDD Boilerplate

    Production-ready FastAPI boilerplate with comprehensive testing,
    quality tools, and best practices built-in.

    ### Features

    * **Health Check** - API status endpoint
    * **Auto Documentation** - Interactive Swagger UI and ReDoc
    * **TDD Ready** - 95%+ test coverage
    * **Quality Tools** - Black, isort, flake8, mypy configured

    ### Documentation

    * **Swagger UI**: `/docs` - Interactive API documentation
    * **ReDoc**: `/redoc` - Alternative documentation
    * **OpenAPI Schema**: `/openapi.json` - OpenAPI specification
    """,
    contact={
        "name": "Your Name or Organization",
        "email": "contact@example.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# CORS Configuration
# TODO: Configure allowed origins based on environment in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Startup event
@app.on_event("startup")
async def startup_event():
    """
    Execute actions on application startup.

    This can include:
    - Database connection initialization
    - Cache warming
    - Loading ML models
    - etc.
    """
    pass


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """
    Execute cleanup actions on application shutdown.

    This can include:
    - Closing database connections
    - Flushing caches
    - Releasing resources
    - etc.
    """
    pass


# Include routers
app.include_router(health.router, prefix=settings.API_PREFIX, tags=["Health"])
