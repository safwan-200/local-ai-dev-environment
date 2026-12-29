"""Unit tests for application configuration."""

import pytest
from pydantic import ValidationError

from app.config import Settings, get_settings

pytestmark = pytest.mark.unit


@pytest.fixture(autouse=True)
def isolate_settings(monkeypatch):
    """Prevent environment variables from affecting unit tests."""
    for field in Settings.model_fields:
        monkeypatch.delenv(field.upper(), raising=False)
        monkeypatch.delenv(field.lower(), raising=False)

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_default_application_settings():
    settings = Settings(_env_file=None)

    assert settings.app_name == "Local AI Development Environment"
    assert settings.app_version == "0.1.0"


def test_default_ollama_configuration():
    settings = Settings(_env_file=None)

    assert settings.ollama_url == "http://ollama:11434"
    assert settings.generation_model == "qwen2.5:1.5b"
    assert settings.embedding_model == "all-minilm:latest"


def test_default_qdrant_configuration():
    settings = Settings(_env_file=None)

    assert settings.qdrant_url == "http://qdrant:6333"
    assert settings.qdrant_api_key is None
    assert settings.collection_name == "local_ai_documents"
    assert settings.embedding_dimension == 384


def test_default_inference_configuration():
    settings = Settings(_env_file=None)

    assert settings.request_timeout == 120.0
    assert settings.temperature == 0.0
    assert settings.seed == 42
    assert settings.max_tokens == 256


def test_environment_variable_override(monkeypatch):
    monkeypatch.setenv("OLLAMA_URL", "http://localhost:11435")
    monkeypatch.setenv("EMBEDDING_DIMENSION", "768")
    monkeypatch.setenv("MAX_TOKENS", "512")

    settings = Settings(_env_file=None)

    assert settings.ollama_url == "http://localhost:11435"
    assert settings.embedding_dimension == 768
    assert settings.max_tokens == 512


def test_environment_variable_case_insensitivity(monkeypatch):
    monkeypatch.setenv("generation_model", "test-model")

    settings = Settings(_env_file=None)

    assert settings.generation_model == "test-model"


def test_dotenv_configuration(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "GENERATION_MODEL=test-model\nEMBEDDING_DIMENSION=768\n",
        encoding="utf-8",
    )

    settings = Settings(_env_file=env_file)

    assert settings.generation_model == "test-model"
    assert settings.embedding_dimension == 768


def test_environment_takes_precedence_over_dotenv(monkeypatch, tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text("MAX_TOKENS=128\n", encoding="utf-8")

    monkeypatch.setenv("MAX_TOKENS", "512")

    settings = Settings(_env_file=env_file)

    assert settings.max_tokens == 512


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("embedding_dimension", 0),
        ("embedding_dimension", -1),
        ("request_timeout", 0),
        ("request_timeout", -10),
        ("temperature", -0.1),
        ("temperature", 2.1),
        ("max_tokens", 0),
        ("max_tokens", -1),
    ],
)
def test_invalid_configuration_rejected(field, value):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, **{field: value})


@pytest.mark.parametrize("temperature", [0.0, 1.0, 2.0])
def test_valid_temperature_boundaries(temperature):
    settings = Settings(
        _env_file=None,
        temperature=temperature,
    )

    assert settings.temperature == temperature


def test_settings_cache(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)

    first = get_settings()
    second = get_settings()

    assert first is second


def test_settings_cache_refresh(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("MAX_TOKENS", "128")

    first = get_settings()

    monkeypatch.setenv("MAX_TOKENS", "512")

    assert get_settings().max_tokens == 128

    get_settings.cache_clear()

    second = get_settings()

    assert second.max_tokens == 512
    assert first is not second
