# FastAPI TDD Boilerplate

> 🚀 Production-ready FastAPI boilerplate with TDD, 95%+ test coverage, and quality tools configured

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/tests-23%20passed-success)](.)
[![Coverage](https://img.shields.io/badge/coverage-95%25-brightgreen)](.)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## ✨ What's Included

- ✅ **FastAPI** - Modern, fast web framework
- ✅ **TDD Ready** - 23 tests, 95%+ coverage
- ✅ **Quality Tools** - Black, isort, flake8, mypy, pytest-cov
- ✅ **Auto Documentation** - Swagger UI + ReDoc
- ✅ **Pydantic v2** - Data validation
- ✅ **Async Support** - Full async/await
- ✅ **Health Check** - Example endpoint
- ✅ **VS Code Config** - Settings and extensions
- ✅ **Git Ready** - .gitignore configured

## 🚀 Quick Start

### 1. Use This Template

Click "Use this template" button or clone:

\`\`\`bash
git clone https://github.com/your-username/fastapi-tdd-boilerplate.git my-project
cd my-project
\`\`\`

### 2. Setup Environment

\`\`\`bash
# Create virtual environment
python3 -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements-dev.txt
\`\`\`

### 3. Run Tests

\`\`\`bash
pytest -v
# All 23 tests should pass ✅
\`\`\`

### 4. Start Development Server

\`\`\`bash
uvicorn app.main:app --reload
\`\`\`

Visit:
- 📖 **Swagger UI**: http://localhost:8000/docs
- 📘 **ReDoc**: http://localhost:8000/redoc
- 💚 **Health Check**: http://localhost:8000/api/v1/health

## 📁 Project Structure

\`\`\`
app/
├── main.py                    # FastAPI app initialization
├── core/
│   └── config.py              # Settings (Pydantic)
├── models/
│   └── schemas.py             # Pydantic models
├── api/
│   └── v1/
│       └── endpoints/         # Route handlers
│           └── health.py      # Example endpoint
└── services/                  # Business logic (add as needed)

tests/
├── conftest.py                # Shared fixtures
├── unit/                      # Unit tests
├── integration/               # Integration tests
└── e2e/                       # End-to-end tests
\`\`\`

## 🛠️ Available Commands

\`\`\`bash
# Testing
pytest -v                           # Run all tests
pytest -m unit -v                   # Unit tests only
pytest --cov=app --cov-report=html  # With coverage report

# Code Quality
black app/ tests/                   # Format code
isort app/ tests/                   # Sort imports
flake8 app/ tests/                  # Lint code
mypy app/                           # Type checking

# All-in-one quality check
black app/ tests/ && isort app/ tests/ && flake8 app/ tests/ && pytest --cov=app

# Development Server
uvicorn app.main:app --reload       # Auto-reload on changes
uvicorn app.main:app --reload --log-level debug  # With debug logs
\`\`\`

## ⚙️ Configuration

Create `.env` file from example:

\`\`\`bash
cp .env.example .env
\`\`\`

Available settings (see `.env.example` for details):
- `APP_NAME` - Application name
- `VERSION` - API version
- `DEBUG` - Debug mode
- `API_PREFIX` - API route prefix

## 📚 Documentation

- **Copilot Instructions**: `.github/copilot-instructions.md` - Full development guide
- **Commands Reference**: `COMMANDS.md` - Quick command reference
- **TODO Management**: Use `.todos/` for task tracking

## 🧪 Testing Philosophy

This boilerplate follows **Pareto Principle (80/20)**:
- Write the 20% of tests that cover 80% of critical functionality
- Focus on: happy path, primary errors, critical edge cases
- Current coverage: **95.24%**

Test structure:
- **Unit tests**: Individual component testing
- **Integration tests**: API endpoint testing
- **E2E tests**: Full application flow testing

## 🎨 Code Quality

Configured tools:
- **Black** (88 char line length) - Code formatter
- **isort** - Import sorter
- **Flake8** - Linter
- **mypy** - Type checker
- **pytest-cov** - Coverage reporting

Configuration files:
- `pyproject.toml` - Black, isort, pytest, coverage, mypy
- `.flake8` - Flake8 rules
- `pytest.ini` - Pytest configuration

## 🔧 Customization Guide

### 1. Rename Your Project

\`\`\`bash
# Update these files:
# - app/core/config.py (APP_NAME)
# - app/main.py (title, description)
# - .env.example (APP_NAME)
# - README.md (project name)
\`\`\`

### 2. Add Your Endpoints

\`\`\`python
# Create new endpoint file
# app/api/v1/endpoints/my_endpoint.py

from fastapi import APIRouter
from app.models.schemas import MyResponse

router = APIRouter()

@router.get("/my-endpoint", response_model=MyResponse)
async def my_endpoint() -> MyResponse:
    return MyResponse(data="value")

# Register in app/main.py:
# from app.api.v1.endpoints import my_endpoint
# app.include_router(my_endpoint.router, prefix=settings.API_PREFIX)
\`\`\`

### 3. Write Tests First (TDD)

\`\`\`python
# tests/integration/test_my_endpoint.py

@pytest.mark.asyncio
@pytest.mark.integration
async def test_my_endpoint_success(client: AsyncClient):
    response = await client.get("/api/v1/my-endpoint")
    assert response.status_code == 200
\`\`\`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Workflow

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Write tests first (TDD)
4. Implement your feature
5. Run quality checks (`black`, `isort`, `flake8`, `pytest`)
6. Commit your changes (`git commit -m 'feat: add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Show Your Support

If this boilerplate helped you, please give it a ⭐️!

## 📞 Support

- 📫 Create an issue for bug reports or feature requests
- 💬 Discussions are enabled for questions and community chat

---

**Built with ❤️ using FastAPI and TDD principles**
