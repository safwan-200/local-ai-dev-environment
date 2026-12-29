"""Unit tests for the Ollama service integration."""

import json

import httpx
import pytest

from app.config import Settings
from app.services import OllamaService

pytestmark = pytest.mark.unit


@pytest.fixture
def settings():
    return Settings(
        _env_file=None,
        ollama_url="http://ollama:11434",
        generation_model="qwen2.5:1.5b",
        embedding_model="all-minilm:latest",
        embedding_dimension=384,
        request_timeout=120,
        temperature=0.0,
        seed=42,
        max_tokens=256,
    )


@pytest.fixture
def service_factory(settings):
    """Create isolated services using mocked HTTP transport."""
    services = []

    def create(handler):
        service = OllamaService(settings)
        service.client.close()

        service.client = httpx.Client(
            base_url=settings.ollama_url,
            timeout=settings.request_timeout,
            transport=httpx.MockTransport(handler),
        )

        services.append(service)
        return service

    yield create

    for service in services:
        service.close()


def test_service_initialization(settings):
    service = OllamaService(settings)

    try:
        assert service.settings is settings
        assert str(service.client.base_url).rstrip("/") == settings.ollama_url
        assert service.client.timeout.read == 120
    finally:
        service.close()


def test_health_success(service_factory):
    def handler(request):
        assert request.method == "GET"
        assert request.url.path == "/api/tags"

        return httpx.Response(200, json={"models": []})

    service = service_factory(handler)

    assert service.health() is True


def test_list_models(service_factory):
    def handler(request):
        assert request.url.path == "/api/tags"

        return httpx.Response(
            200,
            json={
                "models": [
                    {"name": "qwen2.5:1.5b"},
                    {"name": "all-minilm:latest"},
                ]
            },
        )

    service = service_factory(handler)

    assert service.list_models() == [
        "qwen2.5:1.5b",
        "all-minilm:latest",
    ]


@pytest.mark.parametrize(
    "payload",
    [
        {"models": []},
        {},
    ],
)
def test_empty_model_list(service_factory, payload):
    service = service_factory(lambda request: httpx.Response(200, json=payload))

    assert service.list_models() == []


def test_generation_success(service_factory):
    def handler(request):
        assert request.method == "POST"
        assert request.url.path == "/api/generate"

        payload = json.loads(request.content)

        assert payload["model"] == "qwen2.5:1.5b"
        assert payload["prompt"] == "Explain Docker."
        assert payload["stream"] is False
        assert payload["options"]["temperature"] == 0.0
        assert payload["options"]["seed"] == 42
        assert payload["options"]["num_predict"] == 256

        return httpx.Response(
            200,
            json={
                "response": "Docker runs containerized applications.",
                "eval_count": 10,
                "eval_duration": 1000000,
                "total_duration": 2000000,
            },
        )

    service = service_factory(handler)
    result = service.generate("Explain Docker.")

    assert result["response"] == ("Docker runs containerized applications.")
    assert result["eval_count"] == 10
    assert result["total_duration"] == 2000000


def test_embedding_success(service_factory):
    expected = [0.1] * 384

    def handler(request):
        assert request.method == "POST"
        assert request.url.path == "/api/embed"

        payload = json.loads(request.content)

        assert payload["model"] == "all-minilm:latest"
        assert payload["input"] == "Docker Compose"

        return httpx.Response(
            200,
            json={"embeddings": [expected]},
        )

    service = service_factory(handler)
    embedding = service.embed("Docker Compose")

    assert len(embedding) == 384
    assert embedding == expected


@pytest.mark.parametrize("dimension", [0, 128, 383, 385, 768])
def test_invalid_embedding_dimensions(service_factory, dimension):
    service = service_factory(
        lambda request: httpx.Response(
            200,
            json={"embeddings": [[0.1] * dimension]},
        )
    )

    with pytest.raises(ValueError, match="Expected 384"):
        service.embed("Invalid embedding")


@pytest.mark.parametrize(
    ("method", "args"),
    [
        ("health", ()),
        ("list_models", ()),
        ("generate", ("Test prompt",)),
        ("embed", ("Test text",)),
    ],
)
@pytest.mark.parametrize("status_code", [404, 429, 500, 503])
def test_http_error_propagation(service_factory, method, args, status_code):
    service = service_factory(
        lambda request: httpx.Response(
            status_code,
            json={"error": "Simulated upstream failure"},
        )
    )

    with pytest.raises(httpx.HTTPStatusError) as exc:
        getattr(service, method)(*args)

    assert exc.value.response.status_code == status_code


def test_connection_failure(service_factory):
    def handler(request):
        raise httpx.ConnectError(
            "Ollama unavailable",
            request=request,
        )

    service = service_factory(handler)

    with pytest.raises(httpx.ConnectError):
        service.health()


def test_generation_timeout(service_factory):
    def handler(request):
        raise httpx.ReadTimeout(
            "Inference timed out",
            request=request,
        )

    service = service_factory(handler)

    with pytest.raises(httpx.ReadTimeout):
        service.generate("Test prompt")


def test_malformed_generation_response(service_factory):
    service = service_factory(
        lambda request: httpx.Response(
            200,
            content=b"invalid-json",
        )
    )

    with pytest.raises(json.JSONDecodeError):
        service.generate("Test prompt")


def test_missing_embedding_field(service_factory):
    service = service_factory(lambda request: httpx.Response(200, json={}))

    with pytest.raises(KeyError):
        service.embed("Test text")


def test_empty_embedding_response(service_factory):
    service = service_factory(
        lambda request: httpx.Response(
            200,
            json={"embeddings": []},
        )
    )

    with pytest.raises(IndexError):
        service.embed("Test text")


def test_connection_cleanup(service_factory):
    service = service_factory(lambda request: httpx.Response(200))

    assert service.client.is_closed is False

    service.close()

    assert service.client.is_closed is True
