"""
Integration tests for Health Check endpoint.

Tests the complete flow of the health check endpoint including:
- HTTP request/response
- Routing
- Schema validation
- Documentation
"""
from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
@pytest.mark.integration
async def test_health_endpoint_returns_200(client: AsyncClient):
    """
    Testa que GET /api/v1/health retorna status 200.

    Caso Crítico (Pareto): Endpoint deve estar acessível.
    Valida que routing está correto e endpoint responde.
    """
    # Act
    response = await client.get("/api/v1/health")

    # Assert
    assert response.status_code == 200


@pytest.mark.asyncio
@pytest.mark.integration
async def test_health_endpoint_response_structure(client: AsyncClient):
    """
    Testa que response tem a estrutura correta.

    Caso Crítico (Pareto): Response deve seguir o schema.
    Valida que campos obrigatórios estão presentes.
    """
    # Act
    response = await client.get("/api/v1/health")
    data = response.json()

    # Assert - Verificar estrutura
    assert "status" in data
    assert "version" in data
    assert len(data) == 2  # Apenas 2 campos


@pytest.mark.asyncio
@pytest.mark.integration
async def test_health_endpoint_response_values(client: AsyncClient):
    """
    Testa que response tem valores corretos.

    Caso Crítico (Pareto): Valores devem ser válidos.
    Valida conteúdo da resposta.
    """
    # Act
    response = await client.get("/api/v1/health")
    data = response.json()

    # Assert - Verificar valores
    assert data["status"] == "healthy"
    assert data["version"] == "0.1.0"  # Versão do settings
    assert isinstance(data["status"], str)
    assert isinstance(data["version"], str)


@pytest.mark.asyncio
@pytest.mark.integration
async def test_health_endpoint_content_type(client: AsyncClient):
    """
    Testa que Content-Type é application/json.

    Caso Importante: API deve retornar JSON.
    Valida headers da resposta.
    """
    # Act
    response = await client.get("/api/v1/health")

    # Assert
    assert response.headers["content-type"] == "application/json"


@pytest.mark.asyncio
@pytest.mark.integration
async def test_health_endpoint_idempotent(client: AsyncClient):
    """
    Testa que endpoint é idempotente (múltiplas chamadas = mesmo resultado).

    Caso Importante: GET deve ser idempotente.
    Valida que múltiplas requisições retornam o mesmo resultado.
    """
    # Act - Fazer 3 requisições
    response1 = await client.get("/api/v1/health")
    response2 = await client.get("/api/v1/health")
    response3 = await client.get("/api/v1/health")

    # Assert - Todas devem ser iguais
    assert (
        response1.status_code == response2.status_code == response3.status_code == 200
    )
    assert response1.json() == response2.json() == response3.json()


@pytest.mark.asyncio
@pytest.mark.integration
async def test_health_endpoint_in_openapi_schema(client: AsyncClient):
    """
    Testa que endpoint está documentado no OpenAPI schema.

    Caso Importante: Documentação deve estar completa.
    Valida que endpoint aparece no /openapi.json.
    """
    # Act
    response = await client.get("/openapi.json")
    openapi_data = response.json()

    # Assert - Verificar que endpoint está documentado
    assert "/api/v1/health" in openapi_data["paths"]
    assert "get" in openapi_data["paths"]["/api/v1/health"]

    # Verificar que tem schema de resposta
    health_endpoint = openapi_data["paths"]["/api/v1/health"]["get"]
    assert "responses" in health_endpoint
    assert "200" in health_endpoint["responses"]
