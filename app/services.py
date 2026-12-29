"""Service integrations for Ollama and Qdrant."""

from uuid import NAMESPACE_URL, uuid5

import httpx
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from app.config import Settings


class OllamaService:
    """Manage local inference and text embeddings."""

    def __init__(self, settings: Settings):
        self.settings = settings
        self.client = httpx.Client(
            base_url=settings.ollama_url,
            timeout=settings.request_timeout,
        )

    def health(self) -> bool:
        """Check whether Ollama is reachable."""
        response = self.client.get("/api/tags")
        response.raise_for_status()
        return True

    def list_models(self) -> list[str]:
        """Return locally available models."""
        response = self.client.get("/api/tags")
        response.raise_for_status()

        return [model["name"] for model in response.json().get("models", [])]

    def generate(self, prompt: str) -> dict:
        """Generate a response using the configured model."""
        response = self.client.post(
            "/api/generate",
            json={
                "model": self.settings.generation_model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": self.settings.temperature,
                    "seed": self.settings.seed,
                    "num_predict": self.settings.max_tokens,
                },
            },
        )

        response.raise_for_status()
        return response.json()

    def embed(self, text: str) -> list[float]:
        """Generate and validate a text embedding."""
        response = self.client.post(
            "/api/embed",
            json={
                "model": self.settings.embedding_model,
                "input": text,
            },
        )

        response.raise_for_status()
        embedding = response.json()["embeddings"][0]

        if len(embedding) != self.settings.embedding_dimension:
            raise ValueError(
                f"Expected {self.settings.embedding_dimension} "
                f"dimensions, received {len(embedding)}."
            )

        return embedding

    def close(self) -> None:
        """Release HTTP connections."""
        self.client.close()


class VectorService:
    """Manage Qdrant collections and vector retrieval."""

    def __init__(self, settings: Settings):
        self.settings = settings
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key or None,
            timeout=settings.request_timeout,
        )

    def health(self) -> bool:
        """Check whether Qdrant is reachable."""
        self.client.get_collections()
        return True

    def ensure_collection(self) -> None:
        """Create the vector collection if it does not exist."""
        name = self.settings.collection_name

        if not self.client.collection_exists(name):
            self.client.create_collection(
                collection_name=name,
                vectors_config=VectorParams(
                    size=self.settings.embedding_dimension,
                    distance=Distance.COSINE,
                ),
            )

        collection = self.client.get_collection(name)
        vectors = collection.config.params.vectors

        if (
            not isinstance(vectors, VectorParams)
            or vectors.size != self.settings.embedding_dimension
            or vectors.distance != Distance.COSINE
        ):
            raise ValueError("Existing collection has incompatible vector settings.")

    def upsert(
        self,
        document_id: str,
        text: str,
        embedding: list[float],
    ) -> str:
        """Insert or update a document using a deterministic ID."""
        self.ensure_collection()

        point_id = str(uuid5(NAMESPACE_URL, document_id))

        self.client.upsert(
            collection_name=self.settings.collection_name,
            points=[
                PointStruct(
                    id=point_id,
                    vector=embedding,
                    payload={
                        "document_id": document_id,
                        "text": text,
                    },
                )
            ],
            wait=True,
        )

        return point_id

    def search(
        self,
        embedding: list[float],
        limit: int = 5,
    ) -> list[dict]:
        """Retrieve documents using cosine similarity."""
        self.ensure_collection()

        results = self.client.query_points(
            collection_name=self.settings.collection_name,
            query=embedding,
            limit=limit,
            with_payload=True,
        ).points

        return [
            {
                "id": str(point.id),
                "score": point.score,
                "payload": point.payload or {},
            }
            for point in results
        ]

    def close(self) -> None:
        """Release Qdrant client connections."""
        self.client.close()
