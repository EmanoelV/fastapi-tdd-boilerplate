"""
Unit tests for app/core/config.py

Tests the Settings class that manages application configuration
using Pydantic Settings with environment variables.
"""
import pytest


def test_settings_default_values():
    """
    Testa carregamento de configurações com valores default.

    Caso Crítico (Pareto): Ambiente sem .env deve funcionar com defaults.
    Valida que a aplicação pode iniciar sem configuração externa.
    """
    from app.core.config import Settings

    # Arrange & Act
    settings = Settings()

    # Assert - Verificar valores default esperados
    assert settings.APP_NAME == "SaaS Idea Validator"
    assert settings.VERSION == "0.1.0"
    assert settings.DEBUG is True
    assert settings.API_PREFIX == "/api/v1"


def test_settings_types_are_correct():
    """
    Testa que os tipos de dados das configurações estão corretos.

    Caso Crítico (Pareto): Type safety previne bugs em runtime.
    Valida que Pydantic está validando tipos corretamente.
    """
    from app.core.config import Settings

    # Arrange & Act
    settings = Settings()

    # Assert - Verificar tipos
    assert isinstance(settings.APP_NAME, str)
    assert isinstance(settings.VERSION, str)
    assert isinstance(settings.DEBUG, bool)
    assert isinstance(settings.API_PREFIX, str)


def test_settings_can_be_overridden_by_env_vars(monkeypatch):
    """
    Testa que configurações podem ser sobrescritas por variáveis de ambiente.

    Caso Crítico (Pareto): Fundamental para deploy (dev/staging/prod).
    Valida que podemos configurar diferentes ambientes.
    """
    from app.core.config import Settings

    # Arrange - Simular variáveis de ambiente
    monkeypatch.setenv("APP_NAME", "Test App")
    monkeypatch.setenv("VERSION", "1.0.0")
    monkeypatch.setenv("DEBUG", "false")
    monkeypatch.setenv("API_PREFIX", "/api/v2")

    # Act
    settings = Settings()

    # Assert - Verificar que env vars sobrescrevem defaults
    assert settings.APP_NAME == "Test App"
    assert settings.VERSION == "1.0.0"
    assert settings.DEBUG is False
    assert settings.API_PREFIX == "/api/v2"


@pytest.mark.unit
def test_settings_debug_accepts_string_boolean():
    """
    Testa que DEBUG aceita strings 'true'/'false' (comum em .env).

    Caso Importante: Arquivos .env usam strings, não booleanos.
    """
    import os

    from app.core.config import Settings

    # Arrange & Act - Testar diferentes formatos de boolean
    os.environ["DEBUG"] = "true"
    settings_true = Settings()

    os.environ["DEBUG"] = "false"
    settings_false = Settings()

    os.environ["DEBUG"] = "1"
    settings_one = Settings()

    os.environ["DEBUG"] = "0"
    settings_zero = Settings()

    # Assert
    assert settings_true.DEBUG is True
    assert settings_false.DEBUG is False
    assert settings_one.DEBUG is True
    assert settings_zero.DEBUG is False

    # Cleanup
    del os.environ["DEBUG"]


@pytest.mark.unit
def test_settings_api_prefix_must_start_with_slash():
    """
    Testa validação de API_PREFIX (deve começar com /).

    Caso Crítico (Pareto): Previne erro comum de configuração.
    """
    import os

    from app.core.config import Settings

    # Arrange - Tentar configurar API_PREFIX sem /
    os.environ["API_PREFIX"] = "api/v1"

    # Act & Assert - Deve aceitar (vamos validar ou corrigir na implementação)
    # Por enquanto, apenas testamos que não quebra
    settings = Settings()

    # Verificar que o prefix começa com /
    assert settings.API_PREFIX.startswith("/")

    # Cleanup
    del os.environ["API_PREFIX"]
