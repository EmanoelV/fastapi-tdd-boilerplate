"""
End-to-end tests for app/main.py

Tests the main FastAPI application initialization,
documentation endpoints, and metadata.
"""
from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
async def test_app_initialization():
    """
    Testa que a aplicação FastAPI inicializa sem erros.

    Caso Crítico (Pareto): Aplicação deve iniciar - caso mais básico.
    Valida que não há erros de importação ou configuração.
    """
    from app.main import app

    # Assert - App existe e é uma instância FastAPI
    assert app is not None
    assert hasattr(app, "routes")
    assert hasattr(app, "title")
    assert hasattr(app, "version")


@pytest.mark.asyncio
async def test_docs_endpoint_accessible(client: AsyncClient):
    """
    Testa que a documentação Swagger está acessível em /docs.

    Caso Crítico (Pareto): Documentação é fundamental para desenvolvimento.
    Valida que Swagger UI está disponível.
    """
    # Act
    response = await client.get("/docs")

    # Assert
    assert response.status_code == 200
    assert "swagger" in response.text.lower() or "html" in response.text.lower()


@pytest.mark.asyncio
async def test_redoc_endpoint_accessible(client: AsyncClient):
    """
    Testa que a documentação ReDoc está acessível em /redoc.

    Caso Crítico (Pareto): Alternativa de documentação importante.
    Valida que ReDoc UI está disponível.
    """
    # Act
    response = await client.get("/redoc")

    # Assert
    assert response.status_code == 200
    assert "redoc" in response.text.lower() or "html" in response.text.lower()


@pytest.mark.asyncio
async def test_openapi_json_accessible(client: AsyncClient):
    """
    Testa que o schema OpenAPI JSON está acessível.

    Caso Importante: Schema usado por ferramentas de API.
    Valida que o endpoint /openapi.json retorna JSON válido.
    """
    # Act
    response = await client.get("/openapi.json")

    # Assert
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"

    # Validar estrutura básica do OpenAPI
    openapi_data = response.json()
    assert "openapi" in openapi_data
    assert "info" in openapi_data
    assert "paths" in openapi_data


def test_app_metadata_is_correct():
    """
    Testa que os metadados da aplicação estão corretos.

    Caso Importante: Metadados aparecem na documentação.
    Valida title, version e description usando as configurações.
    """
    from app.core.config import settings
    from app.main import app

    # Assert - Metadata usa configurações
    assert app.title == settings.APP_NAME
    assert app.version == settings.VERSION
    assert app.description is not None
    assert len(app.description) > 0


def test_app_uses_settings_from_config():
    """
    Testa que a aplicação usa as configurações de app.core.config.

    Caso Crítico (Pareto): Integração entre config e main.
    Valida que settings está sendo importado e usado corretamente.
    """
    from app.core.config import settings
    from app.main import app

    # Assert - App usa settings
    assert app.title == settings.APP_NAME
    assert app.version == settings.VERSION

    # Verificar que não são valores hardcoded
    assert app.title == "SaaS Idea Validator"  # Valor default de settings
    assert app.version == "0.1.0"  # Valor default de settings
