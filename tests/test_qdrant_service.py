"""Unit tests for the Qdrant vector service."""

from types import SimpleNamespace
from unittest.mock import MagicMock, patch
from uuid import NAMESPACE_URL, uuid5

import pytest
from qdrant_client.models import Distance, VectorParams

from app.config import Settings
from app.services import VectorService

pytestmark = pytest.mark.unit


@pytest.fixture
def settings():
    return Settings(
        _env_file=None,
        qdrant_url="http://qdrant:6333",
        qdrant_api_key=None,
        collection_name="test_documents",
        embedding_dimension=384,
        request_timeout=120,
    )


@pytest.fixture
def service(settings):
    """Create a vector service without network connections."""
    with patch("app.services.QdrantClient") as constructor:
        client = constructor.return_value

        client.collection_exists.return_value = True

        client.get_collection.return_value = SimpleNamespace(
            config=SimpleNamespace(
                params=SimpleNamespace(
                    vectors=VectorParams(
                        size=384,
                        distance=Distance.COSINE,
                    )
                )
            )
        )

        instance = VectorService(settings)

        yield instance

        instance.close()


@pytest.fixture
def embedding():
    return [0.1] * 384


def test_service_initialization(settings):
    with patch("app.services.QdrantClient") as constructor:
        instance = VectorService(settings)

        constructor.assert_called_once_with(
            url="http://qdrant:6333",
            api_key=None,
            timeout=120,
        )

        assert instance.settings is settings
        assert instance.client is constructor.return_value

        instance.close()


def test_api_key_configuration(settings):
    settings.qdrant_api_key = "test-api-key"

    with patch("app.services.QdrantClient") as constructor:
        instance = VectorService(settings)

        constructor.assert_called_once_with(
            url="http://qdrant:6333",
            api_key="test-api-key",
            timeout=120,
        )

        instance.close()


def test_health_success(service):
    assert service.health() is True

    service.client.get_collections.assert_called_once_with()


def test_health_failure(service):
    service.client.get_collections.side_effect = ConnectionError("Qdrant unavailable")

    with pytest.raises(ConnectionError):
        service.health()


def test_existing_collection(service):
    service.ensure_collection()

    service.client.collection_exists.assert_called_once_with("test_documents")

    service.client.create_collection.assert_not_called()

    service.client.get_collection.assert_called_once_with("test_documents")


def test_create_missing_collection(service):
    service.client.collection_exists.return_value = False

    service.ensure_collection()

    service.client.create_collection.assert_called_once_with(
        collection_name="test_documents",
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE,
        ),
    )


@pytest.mark.parametrize(
    "vectors",
    [
        VectorParams(
            size=768,
            distance=Distance.COSINE,
        ),
        VectorParams(
            size=384,
            distance=Distance.EUCLID,
        ),
        {
            "named_vector": VectorParams(
                size=384,
                distance=Distance.COSINE,
            )
        },
    ],
)
def test_incompatible_collection(service, vectors):
    service.client.get_collection.return_value = SimpleNamespace(
        config=SimpleNamespace(params=SimpleNamespace(vectors=vectors))
    )

    with pytest.raises(
        ValueError,
        match="incompatible vector settings",
    ):
        service.ensure_collection()


def test_collection_creation_failure(service):
    service.client.collection_exists.return_value = False

    service.client.create_collection.side_effect = RuntimeError(
        "Collection creation failed"
    )

    with pytest.raises(RuntimeError):
        service.ensure_collection()


def test_document_upsert(service, embedding):
    document_id = "docker-compose"
    text = "Docker Compose manages multi-container applications."

    point_id = service.upsert(
        document_id=document_id,
        text=text,
        embedding=embedding,
    )

    expected_id = str(uuid5(NAMESPACE_URL, document_id))

    assert point_id == expected_id

    service.client.upsert.assert_called_once()

    arguments = service.client.upsert.call_args.kwargs

    assert arguments["collection_name"] == "test_documents"
    assert arguments["wait"] is True
    assert len(arguments["points"]) == 1

    point = arguments["points"][0]

    assert str(point.id) == expected_id
    assert point.vector == embedding
    assert point.payload == {
        "document_id": document_id,
        "text": text,
    }


def test_deterministic_document_id(service, embedding):
    first = service.upsert(
        "same-document",
        "Original text",
        embedding,
    )

    second = service.upsert(
        "same-document",
        "Updated text",
        embedding,
    )

    assert first == second
    assert service.client.upsert.call_count == 2

    latest_point = service.client.upsert.call_args.kwargs["points"][0]

    assert latest_point.payload["text"] == "Updated text"


def test_distinct_document_ids(service, embedding):
    first = service.upsert(
        "document-one",
        "Same content",
        embedding,
    )

    second = service.upsert(
        "document-two",
        "Same content",
        embedding,
    )

    assert first != second


def test_upsert_failure(service, embedding):
    service.client.upsert.side_effect = RuntimeError("Database write failed")

    with pytest.raises(RuntimeError):
        service.upsert(
            "test-document",
            "Test content",
            embedding,
        )


def test_semantic_search(service, embedding):
    service.client.query_points.return_value = SimpleNamespace(
        points=[
            SimpleNamespace(
                id="point-one",
                score=0.95,
                payload={
                    "document_id": "kubernetes",
                    "text": "Kubernetes orchestrates containers.",
                },
            ),
            SimpleNamespace(
                id="point-two",
                score=0.72,
                payload={
                    "document_id": "docker",
                    "text": "Docker runs containers.",
                },
            ),
        ]
    )

    results = service.search(
        embedding=embedding,
        limit=2,
    )

    assert len(results) == 2
    assert results[0]["id"] == "point-one"
    assert results[0]["score"] == 0.95
    assert results[0]["payload"]["document_id"] == "kubernetes"

    assert results[1]["score"] == 0.72

    service.client.query_points.assert_called_once_with(
        collection_name="test_documents",
        query=embedding,
        limit=2,
        with_payload=True,
    )


def test_default_search_limit(service, embedding):
    service.client.query_points.return_value = SimpleNamespace(points=[])

    service.search(embedding)

    arguments = service.client.query_points.call_args.kwargs

    assert arguments["limit"] == 5


def test_empty_search_results(service, embedding):
    service.client.query_points.return_value = SimpleNamespace(points=[])

    assert service.search(embedding) == []


def test_search_result_without_payload(service, embedding):
    service.client.query_points.return_value = SimpleNamespace(
        points=[
            SimpleNamespace(
                id="point-one",
                score=0.8,
                payload=None,
            )
        ]
    )

    results = service.search(embedding)

    assert results[0]["payload"] == {}


def test_search_failure(service, embedding):
    service.client.query_points.side_effect = RuntimeError("Vector search failed")

    with pytest.raises(RuntimeError):
        service.search(embedding)


def test_incompatible_collection_prevents_upsert(service, embedding):
    service.client.get_collection.return_value = SimpleNamespace(
        config=SimpleNamespace(
            params=SimpleNamespace(
                vectors=VectorParams(
                    size=768,
                    distance=Distance.COSINE,
                )
            )
        )
    )

    with pytest.raises(ValueError):
        service.upsert(
            "test-document",
            "Test content",
            embedding,
        )

    service.client.upsert.assert_not_called()


def test_connection_cleanup(settings):
    with patch("app.services.QdrantClient") as constructor:
        instance = VectorService(settings)

        assert isinstance(instance.client, MagicMock)

        instance.close()

        constructor.return_value.close.assert_called_once_with()
