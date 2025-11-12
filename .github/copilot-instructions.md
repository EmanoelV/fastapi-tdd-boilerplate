# SaaS Idea Validator Backend - AI Coding Agent Instructions

## Architecture Overview

**Tech Stack:** FastAPI + Pydantic + pytest + httpx  
**Python:** 3.x with async/await  
**Pattern:** Layered architecture (Endpoints → Services → Repositories)

### Directory Structure
```
app/
├── main.py                    # FastAPI app initialization, CORS, lifecycle events
├── core/config.py             # Pydantic Settings for env-based config
├── models/schemas.py          # All Pydantic request/response models
├── api/v1/endpoints/          # Route handlers (thin, delegate to services)
└── services/                  # Business logic layer (to be created)
tests/
├── conftest.py                # Shared fixtures (AsyncClient)
├── unit/                      # Unit tests for individual components
└── integration/               # End-to-end API tests with test client
```

## Critical Workflow: TDD with Human Approval

**MANDATORY STEPS - DO NOT SKIP:**

1. **Create TODO** in `.todos/in-progress/[task-name].md` with:
   - Objective and Pareto justification (why this is in the critical 20%)
   - Planned test cases (critical paths only)
   - Implementation steps
   - **STOP and await human approval**

2. **Write Tests First** (minimum 20% coverage of critical paths):
   - Focus on: happy path, primary error case, critical edge case
   - **STOP and await human test review/approval**

3. **Implement** only after tests approved

4. **Move TODO** to `.todos/completed/YYYY-MM-DD_[task-name].md` when done

### Quick Commands
```bash
# Setup
source venv/bin/activate
pip install -r requirements-dev.txt

# Run tests
pytest -v                          # All tests
pytest -m unit                     # Unit tests only
pytest -m integration              # Integration tests only

# Run server
uvicorn app.main:app --reload      # Dev server at http://localhost:8000
# Docs at: http://localhost:8000/docs
```

## Code Patterns

### 1. Endpoint Pattern (app/api/v1/endpoints/*.py)
```python
from fastapi import APIRouter, status
from app.models.schemas import MyResponse
from app.core.config import settings

router = APIRouter()

@router.get(
    "/resource",
    response_model=MyResponse,
    status_code=status.HTTP_200_OK,
    summary="Short description",
    tags=["Category"]
)
async def get_resource() -> MyResponse:
    """Detailed docstring. Keep logic minimal - delegate to services."""
    return MyResponse(field="value")
```

**Key points:**
- Endpoints are thin - only routing and response formatting
- Always use `response_model` for schema validation
- Use `status` constants from `fastapi.status`
- Register routers in `app/main.py` with `app.include_router(router, prefix=settings.API_PREFIX)`

### 2. Pydantic Schema Pattern (app/models/schemas.py)
```python
from pydantic import BaseModel, Field

class MyResponse(BaseModel):
    """Docstring describing the model."""
    
    field: str = Field(
        ...,  # Required field
        description="Field description for OpenAPI docs",
        examples=["example_value"]
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [{"field": "example_value"}]
        }
    }
```

### 3. Configuration Pattern (app/core/config.py)
```python
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    NEW_SETTING: str = Field(
        default="default_value",
        description="Setting description"
    )
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False
    )

settings = Settings()  # Singleton instance
```

**Key points:**
- All config via `Settings` class - loads from env vars or defaults
- Access via `from app.core.config import settings`
- Add new settings here, not in endpoints

### 4. Test Patterns

**Unit Test (tests/unit/):**
```python
@pytest.mark.unit
def test_function_happy_path():
    """Test description focusing on what and why."""
    # Arrange
    input_data = "value"
    
    # Act
    result = function(input_data)
    
    # Assert
    assert result == expected
```

**Integration Test (tests/integration/):**
```python
@pytest.mark.asyncio
@pytest.mark.integration
async def test_endpoint_success(client: AsyncClient):
    """Test API endpoint end-to-end."""
    # Act
    response = await client.get("/api/v1/resource")
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "expected_field" in data
```

**Key points:**
- Use markers: `@pytest.mark.unit` or `@pytest.mark.integration`
- Integration tests use `AsyncClient` fixture from `conftest.py`
- Test names: `test_[function]_[scenario]_[result]`
- Structure: Arrange-Act-Assert with comments

## Project-Specific Conventions

### Type Hints (Mandatory)
- **All** function signatures must have complete type hints
- Use `from typing import Optional, List, Dict` as needed
- Async functions: `async def func() -> ReturnType:`

### Docstrings (Google Style)
Required for all public functions and classes:
```python
def function(param: str) -> bool:
    """
    Brief description.
    
    Args:
        param: Parameter description
        
    Returns:
        Return value description
        
    Raises:
        ValueError: When validation fails
    """
```

### Naming
- Variables/functions: `snake_case`
- Classes: `PascalCase`
- Constants: `UPPER_CASE`
- Private: `_leading_underscore`

### Code Limits
- Max 4 indentation levels
- Functions ≤ 20-30 lines
- One responsibility per function/class

## FastAPI Integration Points

### Router Registration (app/main.py)
When adding new endpoint modules:
```python
from app.api.v1.endpoints import new_module

app.include_router(
    new_module.router,
    prefix=settings.API_PREFIX,  # "/api/v1"
    tags=["Tag Name"]
)
```

### CORS Configuration
Currently allows all origins (`allow_origins=["*"]`) - marked for production restriction.

### Lifecycle Events
- `@app.on_event("startup")` - Initialize connections, load resources
- `@app.on_event("shutdown")` - Cleanup connections, flush caches

## Dependencies

**Production** (requirements.txt):
- FastAPI 0.104.1 - Web framework
- Uvicorn 0.24.0 - ASGI server
- Pydantic 2.5.0 - Data validation
- Pydantic-settings 2.1.0 - Config management

**Development** (requirements-dev.txt):
- pytest 7.4.3 - Test framework
- pytest-asyncio 0.21.1 - Async test support
- httpx 0.25.2 - Async HTTP client for tests

## Common Pitfalls to Avoid

❌ **Don't** put business logic in endpoints - keep them thin  
❌ **Don't** skip the TODO approval workflow  
❌ **Don't** implement before writing and reviewing tests  
❌ **Don't** omit type hints or docstrings  
❌ **Don't** duplicate code - extract reusable functions  
❌ **Don't** create complex solutions - apply KISS (Keep It Simple)

## Testing Strategy

**Pareto Principle (80/20):** Write the 20% of tests covering 80% of critical functionality:
1. **Happy path** - Most common successful case
2. **Primary error** - Most likely failure scenario  
3. **Critical edge case** - Boundary condition that could break the system

**Async Testing:** All integration tests must use `@pytest.mark.asyncio` and the `client: AsyncClient` fixture.

**Test Configuration:** See `pytest.ini` for markers and settings. Async mode is auto-enabled.

## Current State

- ✅ Health check endpoint (`/api/v1/health`) with full test coverage
- ✅ Configuration management via environment variables
- ✅ FastAPI app with OpenAPI docs at `/docs` and `/redoc`
- ✅ Test infrastructure with unit/integration separation
- 🔜 Business logic services layer (to be added as needed)
- 🔜 Repository layer for data access (to be added as needed)

## When Adding New Features

1. **Analyze:** Is this in the critical 20% (Pareto)? Document in TODO.
2. **Design:** Which layer? Endpoint → Schema → Service → Repository
3. **Test:** Write integration test (API contract) + unit tests (logic)
4. **Implement:** Build from inside-out (schema → service → endpoint)
5. **Document:** Update OpenAPI metadata, docstrings, and examples

---

**Philosophy:** This project values strict TDD, human-in-the-loop validation, type safety, clear documentation, and the Pareto principle (focus on high-impact work). When in doubt, ask before implementing.
