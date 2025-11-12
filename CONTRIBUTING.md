# Contributing to FastAPI TDD Boilerplate

First off, thank you for considering contributing to this project! 🎉

## Code of Conduct

This project and everyone participating in it is governed by respect and professionalism. Please be kind and constructive.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed and what you expected**
- **Include Python version, OS, and FastAPI version**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide a detailed description of the suggested enhancement**
- **Explain why this enhancement would be useful**
- **List some examples of how it would be used**

### Pull Requests

1. Fork the repo and create your branch from `main`
2. Follow the TDD workflow (tests first!)
3. Ensure all tests pass
4. Run code quality tools
5. Update documentation if needed
6. Write a clear commit message

## Development Workflow

### 1. Setup Development Environment

\`\`\`bash
# Clone your fork
git clone https://github.com/your-username/fastapi-tdd-boilerplate.git
cd fastapi-tdd-boilerplate

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements-dev.txt
\`\`\`

### 2. Create a Branch

\`\`\`bash
git checkout -b feature/amazing-feature
# or
git checkout -b fix/bug-fix
\`\`\`

### 3. Write Tests First (TDD)

\`\`\`python
# tests/unit/test_new_feature.py
import pytest

def test_new_feature_works():
    # Arrange
    input_data = "test"
    
    # Act
    result = new_feature(input_data)
    
    # Assert
    assert result == expected_output
\`\`\`

### 4. Implement Your Feature

Write the minimum code to make tests pass.

### 5. Run Quality Checks

\`\`\`bash
# Format code
black app/ tests/
isort app/ tests/

# Check linting
flake8 app/ tests/

# Run tests
pytest -v

# Check coverage
pytest --cov=app --cov-report=term

# Type checking
mypy app/
\`\`\`

### 6. Commit Your Changes

Follow conventional commits:

\`\`\`bash
git commit -m "feat: add amazing feature"
git commit -m "fix: resolve issue with X"
git commit -m "docs: update README"
git commit -m "test: add tests for Y"
git commit -m "refactor: improve Z"
\`\`\`

### 7. Push and Create PR

\`\`\`bash
git push origin feature/amazing-feature
\`\`\`

Then open a Pull Request on GitHub with:
- Clear description of changes
- Link to related issues
- Screenshots if UI changes
- Test results

## Style Guide

### Python Code

- Follow PEP 8 (enforced by Black and Flake8)
- Line length: 88 characters (Black default)
- Use type hints for all function signatures
- Write docstrings for all public functions/classes (Google style)

### Testing

- Use descriptive test names: `test_<function>_<scenario>_<expected>`
- Follow Arrange-Act-Assert pattern
- One assertion per test when possible
- Mark tests appropriately: `@pytest.mark.unit`, `@pytest.mark.integration`

### Commits

- Use conventional commits format
- Keep commits atomic and focused
- Write clear commit messages

## Project Structure

\`\`\`
app/
├── main.py                    # FastAPI app
├── core/                      # Core functionality
├── models/                    # Pydantic models
├── api/v1/endpoints/          # API endpoints
└── services/                  # Business logic

tests/
├── unit/                      # Unit tests
├── integration/               # Integration tests
└── e2e/                       # End-to-end tests
\`\`\`

## Questions?

Feel free to open an issue with your question or reach out via discussions!

## Recognition

Contributors will be added to the README and release notes.

Thank you for your contributions! 🚀
