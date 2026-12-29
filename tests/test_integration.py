"""Live integration tests for the complete local AI stack."""

import math
import os
from uuid import NAMESPACE_URL, uuid4, uuid5

import httpx
import pytest
from qdrant_client import QdrantClient
from qdrant_client.models import PointIdsList

from app.config import Settings

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        os.getenv("RUN_INTEGRATION_TESTS") != "1",
        reason="Set RUN_INTEGRATION_TESTS=1 to enable live tests.",
    ),
]


@pytest.fixture(scope="module")
def settings():
    return Settings()


@pytest.fixture(scope="module")
def client():
    """Connect to the running FastAPI application."""
    base_url = os.getenv(
        "TEST_API_URL",
        "http://127.0.0.1:8000",
    )

    with httpx.Client(
        base_url=base_url,
        timeout=180.0,
    ) as instance:
        yield instance


@pytest.fixture
def test_document(client, settings):
    """Create a temporary document and remove it after testing."""
    document_id = f"integration-test-{uuid4()}"
    point_id = str(uuid5(NAMESPACE_URL, document_id))

    text = (
        "The blue whale is the largest animal on Earth. "
        "It is a marine mammal that lives in the ocean."
    )

    database = QdrantClient(
        url=settings.qdrant_url,
        api_key=settings.qdrant_api_key or None,
        timeout=120,
    )

    try:
        response = client.post(
            "/documents",
            json={
                "document_id": document_id,
                "text": text,
            },
        )

        response.raise_for_status()

        yield {
            "document_id": document_id,
            "point_id": point_id,
            "text": text,
            "response": response.json(),
        }

    finally:
        try:
            if database.collection_exists(settings.collection_name):
                database.delete(
                    collection_name=settings.collection_name,
                    points_selector=PointIdsList(points=[point_id]),
                    wait=True,
                )
        finally:
            database.close()


def test_live_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["name"]
    assert response.json()["version"]


def test_live_liveness(client):
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json()["status"] == "alive"


def test_live_integrated_health(client):
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"

    assert all(
        data["services"][service]
        for service in [
            "ollama",
            "qdrant",
            "generation_model",
            "embedding_model",
        ]
    )


def test_live_model_availability(client, settings):
    response = client.get("/models")

    assert response.status_code == 200

    models = response.json()["models"]

    assert settings.generation_model in models
    assert settings.embedding_model in models


def test_live_generation(client, settings):
    response = client.post(
        "/generate",
        json={"prompt": ("Explain Docker Compose in one short sentence.")},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["model"] == settings.generation_model
    assert isinstance(data["response"], str)
    assert data["response"].strip()

    if data.get("eval_count") is not None:
        assert data["eval_count"] > 0


def test_live_embedding(client, settings):
    response = client.post(
        "/embed",
        json={"text": "Docker Compose container orchestration"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["model"] == settings.embedding_model
    assert data["dimensions"] == settings.embedding_dimension

    embedding = data["embedding"]

    assert len(embedding) == settings.embedding_dimension
    assert all(math.isfinite(value) for value in embedding)
    assert any(value != 0 for value in embedding)


def test_live_embedding_reproducibility(client):
    payload = {"text": "Reproducible local AI development environment"}

    first = client.post("/embed", json=payload)
    second = client.post("/embed", json=payload)

    assert first.status_code == 200
    assert second.status_code == 200

    first_vector = first.json()["embedding"]
    second_vector = second.json()["embedding"]

    assert first_vector == pytest.approx(
        second_vector,
        rel=1e-5,
        abs=1e-6,
    )


def test_live_document_insertion(test_document):
    data = test_document["response"]

    assert data["status"] == "upserted"

    assert data["document_id"] == (test_document["document_id"])

    assert data["point_id"] == test_document["point_id"]


def test_live_document_idempotency(client, settings, test_document):
    updated_text = "The blue whale is an enormous marine mammal."

    response = client.post(
        "/documents",
        json={
            "document_id": test_document["document_id"],
            "text": updated_text,
        },
    )

    assert response.status_code == 200

    assert response.json()["point_id"] == (test_document["point_id"])

    database = QdrantClient(
        url=settings.qdrant_url,
        api_key=settings.qdrant_api_key or None,
        timeout=120,
    )

    try:
        points = database.retrieve(
            collection_name=settings.collection_name,
            ids=[test_document["point_id"]],
            with_payload=True,
        )

        assert len(points) == 1
        assert points[0].payload["text"] == updated_text

    finally:
        database.close()


def test_live_semantic_search(client, test_document):
    response = client.post(
        "/search",
        json={
            "query": "What is the largest marine mammal?",
            "limit": 5,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["count"] >= 1

    results = data["results"]

    matching = [
        result
        for result in results
        if result["payload"]["document_id"] == test_document["document_id"]
    ]

    assert matching
    assert matching[0]["score"] > 0

    scores = [result["score"] for result in results]

    assert scores == sorted(scores, reverse=True)


@pytest.mark.parametrize(
    ("endpoint", "payload"),
    [
        ("/generate", {"prompt": ""}),
        ("/embed", {"text": ""}),
        ("/documents", {"document_id": "invalid"}),
        ("/search", {"query": "Docker", "limit": 0}),
    ],
)
def test_live_invalid_requests(client, endpoint, payload):
    response = client.post(
        endpoint,
        json=payload,
    )

    assert response.status_code == 422


def test_live_openapi_schema(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    for endpoint in [
        "/health",
        "/models",
        "/generate",
        "/embed",
        "/documents",
        "/search",
    ]:
        assert endpoint in paths
