"""
Unit tests for Health Check schemas.

Tests the HealthCheckResponse Pydantic model that validates
the health check endpoint response.
"""
from pydantic import ValidationError
import pytest


def test_health_check_response_creation_with_valid_data():
    """
    Testa criação de HealthCheckResponse com dados válidos.

    Caso Crítico (Pareto): Happy path - caso mais comum de uso.
    Valida que o schema aceita dados corretos.
    """
    from app.models.schemas import HealthCheckResponse

    # Arrange & Act
    response = HealthCheckResponse(status="healthy", version="0.1.0")

    # Assert
    assert response.status == "healthy"
    assert response.version == "0.1.0"


def test_health_check_response_required_fields():
    """
    Testa que campos obrigatórios são validados.

    Caso Crítico (Pareto): Validação é fundamental para API robusta.
    Valida que campos obrigatórios não podem ser omitidos.
    """
    from app.models.schemas import HealthCheckResponse

    # Act & Assert - Tentar criar sem campos obrigatórios
    with pytest.raises(ValidationError) as exc_info:
        HealthCheckResponse()

    # Verificar que erros mencionam campos obrigatórios
    errors = exc_info.value.errors()
    field_names = [error["loc"][0] for error in errors]

    assert "status" in field_names
    assert "version" in field_names


def test_health_check_response_field_types():
    """
    Testa que tipos de campos são validados corretamente.

    Caso Crítico (Pareto): Type safety previne bugs.
    Valida que Pydantic força tipos corretos.
    """
    from app.models.schemas import HealthCheckResponse

    # Arrange & Act
    response = HealthCheckResponse(status="healthy", version="0.1.0")

    # Assert - Verificar tipos
    assert isinstance(response.status, str)
    assert isinstance(response.version, str)


def test_health_check_response_json_serialization():
    """
    Testa serialização para JSON.

    Caso Importante: Response será enviado como JSON.
    Valida que model_dump() funciona corretamente.
    """
    from app.models.schemas import HealthCheckResponse

    # Arrange
    response = HealthCheckResponse(status="healthy", version="0.1.0")

    # Act
    json_data = response.model_dump()

    # Assert
    assert json_data == {"status": "healthy", "version": "0.1.0"}
    assert isinstance(json_data, dict)


def test_health_check_response_json_schema():
    """
    Testa que JSON schema é gerado corretamente.

    Caso Importante: Schema usado pelo Swagger/OpenAPI.
    Valida que model_json_schema() retorna estrutura correta.
    """
    from app.models.schemas import HealthCheckResponse

    # Act
    schema = HealthCheckResponse.model_json_schema()

    # Assert - Verificar estrutura básica do schema
    assert "properties" in schema
    assert "status" in schema["properties"]
    assert "version" in schema["properties"]
    assert "required" in schema
    assert "status" in schema["required"]
    assert "version" in schema["required"]


@pytest.mark.unit
def test_health_check_response_has_examples():
    """
    Testa que campos têm examples para documentação.

    Caso Importante: Examples aparecem no Swagger UI.
    Valida que Field() está configurado com examples.
    """
    from app.models.schemas import HealthCheckResponse

    # Act
    schema = HealthCheckResponse.model_json_schema()

    # Assert - Verificar que examples existem
    # Pydantic pode colocar examples em diferentes lugares
    assert "properties" in schema
    status_field = schema["properties"]["status"]
    version_field = schema["properties"]["version"]

    # Examples podem estar em 'examples' ou 'example'
    assert (
        "examples" in status_field
        or "example" in status_field
        or "default" in status_field
    )
    assert (
        "examples" in version_field
        or "example" in version_field
        or "default" in version_field
    )
