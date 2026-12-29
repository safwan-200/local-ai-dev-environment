"""Populate the local AI stack with reproducible document fixtures."""

import os

import httpx

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")

DOCUMENTS = [
    {
        "document_id": "11111111-1111-4111-8111-111111111111",
        "text": (
            "Docker Compose defines and manages multi-container "
            "applications using YAML configuration files."
        ),
    },
    {
        "document_id": "22222222-2222-4222-8222-222222222222",
        "text": (
            "Kubernetes provides container orchestration, automatic "
            "scaling, service discovery and self-healing capabilities."
        ),
    },
    {
        "document_id": "33333333-3333-4333-8333-333333333333",
        "text": (
            "Terraform is an infrastructure as code tool used "
            "to provision and manage cloud resources."
        ),
    },
]


def main() -> None:
    """Insert deterministic fixtures through the FastAPI service."""
    with httpx.Client(base_url=API_URL, timeout=180.0) as client:
        health = client.get("/health")
        health.raise_for_status()

        if health.json().get("status") != "healthy":
            raise RuntimeError("AI development stack is not healthy.")

        print("AI development stack is healthy.")
        print(f"Seeding {len(DOCUMENTS)} documents...")

        for document in DOCUMENTS:
            response = client.post("/documents", json=document)
            response.raise_for_status()
            print(f"Upserted: {document['document_id']}")

        print("Database seeding completed successfully.")


if __name__ == "__main__":
    main()
