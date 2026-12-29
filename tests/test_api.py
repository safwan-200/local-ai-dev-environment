"""Unit tests for FastAPI endpoints and application lifecycle."""

from unittest.mock import MagicMock, patch

import httpx
import pytest
from fastapi.testclient import TestClient

from app.main import app, settings

pytestmark = pytest.mark.unit


@pytest.fixture
def api_client():
    """Run the application with isolated backend services."""
    with (
        patch("app.main.OllamaService") as ollama_class,
        patch("app.main.VectorService") as vector_class,
    ):
        ollama = ollama_class.return_value
        vector = vector_class.return_value

        ollama.list_models.return_value = [
            settings.generation_model,
            settings.embedding_model,
        ]

        ollama.generate.return_value = {
            "response": "Docker runs containerized applications.",
            "eval_count": 10,
            "eval_duration": 1000000,
            "total_duration": 2000000,
        }

        ollama.embed.return_value = [0.1] * 384

        vector.health.return_value = True
        vector.upsert.return_value = "test-point-id"

        vector.search.return_value = [
            {
                "id": "test-point-id",
                "score": 0.95,
                "payload": {
                    "document_id": "docker",
                    "text": "Docker runs containers.",
                },
            }
        ]

        with TestClient(app) as client:
            yield client, ollama, vector


def test_root_endpoint(api_client):
    client, _, _ = api_client

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "name": settings.app_name,
        "version": settings.app_version,
        "documentation": "/docs",
        "health": "/health",
    }


def test_liveness_endpoint(api_client):
    client, _, _ = api_client

    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "alive"}


def test_integrated_health_success(api_client):
    client, _, _ = api_client

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "services": {
            "ollama": True,
            "qdrant": True,
            "generation_model": True,
            "embedding_model": True,
        },
    }


def test_health_ollama_unavailable(api_client):
    client, ollama, _ = api_client

    ollama.list_models.side_effect = ConnectionError("Ollama unavailable")

    response = client.get("/health")

    assert response.status_code == 503

    data = response.json()

    assert data["status"] == "degraded"
    assert data["services"]["ollama"] is False
    assert data["services"]["qdrant"] is True
    assert data["services"]["generation_model"] is False
    assert data["services"]["embedding_model"] is False


def test_health_qdrant_unavailable(api_client):
    client, _, vector = api_client

    vector.health.side_effect = ConnectionError("Qdrant unavailable")

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["services"]["qdrant"] is False


def test_health_qdrant_reports_false(api_client):
    client, _, vector = api_client

    vector.health.return_value = False

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["status"] == "degraded"


@pytest.mark.parametrize(
    "missing_model",
    ["generation_model", "embedding_model"],
)
def test_health_missing_model(api_client, missing_model):
    client, ollama, _ = api_client

    missing = getattr(settings, missing_model)

    ollama.list_models.return_value = [
        model
        for model in [
            settings.generation_model,
            settings.embedding_model,
        ]
        if model != missing
    ]

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["services"][missing_model] is False


def test_models_endpoint(api_client):
    client, ollama, _ = api_client

    response = client.get("/models")

    assert response.status_code == 200
    assert response.json()["models"] == [
        settings.generation_model,
        settings.embedding_model,
    ]

    ollama.list_models.assert_called_once_with()


def test_models_service_failure(api_client):
    client, ollama, _ = api_client

    ollama.list_models.side_effect = ConnectionError("Internal service failure")

    response = client.get("/models")

    assert response.status_code == 503
    assert response.json() == {"detail": "Ollama service unavailable."}


def test_generation_endpoint(api_client):
    client, ollama, _ = api_client

    response = client.post(
        "/generate",
        json={"prompt": "Explain Docker."},
    )

    assert response.status_code == 200

    assert response.json() == {
        "model": settings.generation_model,
        "response": "Docker runs containerized applications.",
        "eval_count": 10,
        "eval_duration_ns": 1000000,
        "total_duration_ns": 2000000,
    }

    ollama.generate.assert_called_once_with("Explain Docker.")


def test_generation_optional_metrics(api_client):
    client, ollama, _ = api_client

    ollama.generate.return_value = {"response": "Test response"}

    response = client.post(
        "/generate",
        json={"prompt": "Test"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["eval_count"] is None
    assert data["eval_duration_ns"] is None
    assert data["total_duration_ns"] is None


def test_generation_timeout(api_client):
    client, ollama, _ = api_client

    ollama.generate.side_effect = httpx.ReadTimeout("Inference timed out")

    response = client.post(
        "/generate",
        json={"prompt": "Test"},
    )

    assert response.status_code == 502
    assert response.json() == {"detail": "Local inference failed."}


def test_generation_malformed_response(api_client):
    client, ollama, _ = api_client

    ollama.generate.return_value = {}

    response = client.post(
        "/generate",
        json={"prompt": "Test"},
    )

    assert response.status_code == 502


def test_embedding_endpoint(api_client):
    client, ollama, _ = api_client

    response = client.post(
        "/embed",
        json={"text": "Docker Compose"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["model"] == settings.embedding_model
    assert data["dimensions"] == 384
    assert len(data["embedding"]) == 384

    ollama.embed.assert_called_once_with("Docker Compose")


def test_embedding_service_failure(api_client):
    client, ollama, _ = api_client

    ollama.embed.side_effect = ValueError("Invalid embedding dimensions")

    response = client.post(
        "/embed",
        json={"text": "Test"},
    )

    assert response.status_code == 502
    assert response.json() == {"detail": "Embedding generation failed."}


def test_document_upsert_endpoint(api_client):
    client, ollama, vector = api_client

    response = client.post(
        "/documents",
        json={
            "document_id": "docker",
            "text": "Docker runs containers.",
        },
    )

    assert response.status_code == 200

    assert response.json() == {
        "status": "upserted",
        "document_id": "docker",
        "point_id": "test-point-id",
    }

    ollama.embed.assert_called_once_with("Docker runs containers.")

    vector.upsert.assert_called_once_with(
        document_id="docker",
        text="Docker runs containers.",
        embedding=[0.1] * 384,
    )


def test_document_storage_failure(api_client):
    client, _, vector = api_client

    vector.upsert.side_effect = RuntimeError("Database unavailable")

    response = client.post(
        "/documents",
        json={
            "document_id": "docker",
            "text": "Test content",
        },
    )

    assert response.status_code == 502
    assert response.json() == {"detail": "Document storage failed."}


def test_document_embedding_failure(api_client):
    client, ollama, vector = api_client

    ollama.embed.side_effect = RuntimeError("Embedding unavailable")

    response = client.post(
        "/documents",
        json={
            "document_id": "docker",
            "text": "Test content",
        },
    )

    assert response.status_code == 502
    vector.upsert.assert_not_called()


def test_search_endpoint(api_client):
    client, ollama, vector = api_client

    response = client.post(
        "/search",
        json={
            "query": "Container technology",
            "limit": 3,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["query"] == "Container technology"
    assert data["count"] == 1
    assert data["results"][0]["score"] == 0.95

    ollama.embed.assert_called_once_with("Container technology")

    vector.search.assert_called_once_with(
        embedding=[0.1] * 384,
        limit=3,
    )


def test_search_default_limit(api_client):
    client, _, vector = api_client

    response = client.post(
        "/search",
        json={"query": "Docker"},
    )

    assert response.status_code == 200

    vector.search.assert_called_once_with(
        embedding=[0.1] * 384,
        limit=5,
    )


def test_empty_search_results(api_client):
    client, _, vector = api_client

    vector.search.return_value = []

    response = client.post(
        "/search",
        json={"query": "Unknown subject"},
    )

    assert response.status_code == 200
    assert response.json()["count"] == 0
    assert response.json()["results"] == []


def test_search_service_failure(api_client):
    client, _, vector = api_client

    vector.search.side_effect = RuntimeError("Database unavailable")

    response = client.post(
        "/search",
        json={"query": "Docker"},
    )

    assert response.status_code == 502
    assert response.json() == {"detail": "Vector search failed."}


def test_search_embedding_failure(api_client):
    client, ollama, vector = api_client

    ollama.embed.side_effect = RuntimeError("Embedding unavailable")

    response = client.post(
        "/search",
        json={"query": "Docker"},
    )

    assert response.status_code == 502
    vector.search.assert_not_called()


@pytest.mark.parametrize(
    ("endpoint", "payload"),
    [
        ("/generate", {}),
        ("/generate", {"prompt": ""}),
        ("/generate", {"prompt": "   "}),
        ("/generate", {"prompt": "x" * 8001}),
        ("/generate", {"prompt": 123}),
        ("/generate", {"prompt": "test", "extra": True}),
        ("/embed", {}),
        ("/embed", {"text": ""}),
        ("/embed", {"text": "   "}),
        ("/embed", {"text": "x" * 8001}),
        ("/embed", {"text": "test", "extra": True}),
        ("/documents", {}),
        ("/documents", {"document_id": "test"}),
        ("/documents", {"text": "test"}),
        (
            "/documents",
            {"document_id": "", "text": "test"},
        ),
        (
            "/documents",
            {"document_id": "x" * 129, "text": "test"},
        ),
        (
            "/documents",
            {"document_id": "test", "text": ""},
        ),
        (
            "/documents",
            {"document_id": "test", "text": "x" * 8001},
        ),
        (
            "/documents",
            {
                "document_id": "test",
                "text": "test",
                "extra": True,
            },
        ),
        ("/search", {}),
        ("/search", {"query": ""}),
        ("/search", {"query": "   "}),
        ("/search", {"query": "x" * 8001}),
        ("/search", {"query": "test", "limit": 0}),
        ("/search", {"query": "test", "limit": -1}),
        ("/search", {"query": "test", "limit": 21}),
        ("/search", {"query": "test", "limit": "invalid"}),
        ("/search", {"query": "test", "extra": True}),
    ],
)
def test_invalid_request_validation(api_client, endpoint, payload):
    client, ollama, vector = api_client

    response = client.post(
        endpoint,
        json=payload,
    )

    assert response.status_code == 422

    ollama.generate.assert_not_called()
    ollama.embed.assert_not_called()
    vector.upsert.assert_not_called()
    vector.search.assert_not_called()


@pytest.mark.parametrize("limit", [1, 20])
def test_valid_search_limit_boundaries(api_client, limit):
    client, _, vector = api_client

    response = client.post(
        "/search",
        json={"query": "Docker", "limit": limit},
    )

    assert response.status_code == 200

    vector.search.assert_called_once_with(
        embedding=[0.1] * 384,
        limit=limit,
    )


def test_request_whitespace_normalization(api_client):
    client, ollama, _ = api_client

    response = client.post(
        "/generate",
        json={"prompt": "  Explain Docker.  "},
    )

    assert response.status_code == 200

    ollama.generate.assert_called_once_with("Explain Docker.")


def test_openapi_documentation(api_client):
    client, _, _ = api_client

    response = client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    for path in [
        "/",
        "/health/live",
        "/health",
        "/models",
        "/generate",
        "/embed",
        "/documents",
        "/search",
    ]:
        assert path in paths


def test_unknown_endpoint(api_client):
    client, _, _ = api_client

    response = client.get("/nonexistent")

    assert response.status_code == 404


def test_invalid_http_method(api_client):
    client, _, _ = api_client

    response = client.get("/generate")

    assert response.status_code == 405


def test_application_lifecycle():
    with (
        patch("app.main.OllamaService") as ollama_class,
        patch("app.main.VectorService") as vector_class,
    ):
        ollama = ollama_class.return_value
        vector = vector_class.return_value

        with TestClient(app):
            assert app.state.ollama is ollama
            assert app.state.vector is vector

            ollama_class.assert_called_once_with(settings)
            vector_class.assert_called_once_with(settings)

            ollama.close.assert_not_called()
            vector.close.assert_not_called()

        ollama.close.assert_called_once_with()
        vector.close.assert_called_once_with()


def test_partial_startup_failure_cleanup():
    with (
        patch("app.main.OllamaService") as ollama_class,
        patch("app.main.VectorService") as vector_class,
    ):
        vector_class.side_effect = RuntimeError("Qdrant initialization failed")

        with pytest.raises(
            RuntimeError,
            match="Qdrant initialization failed",
        ):
            with TestClient(app):
                pass

        ollama_class.return_value.close.assert_called_once_with()


def test_shutdown_failure_cleanup():
    ollama = MagicMock()
    vector = MagicMock()

    vector.close.side_effect = RuntimeError("Qdrant cleanup failed")

    with (
        patch("app.main.OllamaService", return_value=ollama),
        patch("app.main.VectorService", return_value=vector),
    ):
        with pytest.raises(
            RuntimeError,
            match="Qdrant cleanup failed",
        ):
            with TestClient(app):
                pass

        vector.close.assert_called_once_with()
        ollama.close.assert_called_once_with()
