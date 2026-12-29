"""FastAPI entry point for the local AI development stack."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from app.config import get_settings
from app.services import OllamaService, VectorService


logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize services and release resources on shutdown."""
    ollama = OllamaService(settings)

    try:
        vector = VectorService(settings)

        try:
            app.state.ollama = ollama
            app.state.vector = vector
            yield
        finally:
            vector.close()
    finally:
        ollama.close()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Reproducible local AI development stack.",
    lifespan=lifespan,
)


class ValidatedRequest(BaseModel):
    """Shared request validation settings."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )


class GenerateRequest(ValidatedRequest):
    prompt: str = Field(min_length=1, max_length=8000)


class EmbedRequest(ValidatedRequest):
    text: str = Field(min_length=1, max_length=8000)


class DocumentRequest(ValidatedRequest):
    document_id: str = Field(min_length=1, max_length=128)
    text: str = Field(min_length=1, max_length=8000)


class SearchRequest(ValidatedRequest):
    query: str = Field(min_length=1, max_length=8000)
    limit: int = Field(default=5, ge=1, le=20)


@app.get("/")
def root():
    """Return application information."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "documentation": "/docs",
        "health": "/health",
    }


@app.get("/health/live")
def liveness():
    """Check whether the API process is running."""
    return {"status": "alive"}


@app.get("/health")
def health(request: Request):
    """Check service connectivity and model availability."""
    checks = {
        "ollama": False,
        "qdrant": False,
        "generation_model": False,
        "embedding_model": False,
    }

    try:
        models = request.app.state.ollama.list_models()
        checks["ollama"] = True
        checks["generation_model"] = settings.generation_model in models
        checks["embedding_model"] = settings.embedding_model in models
    except Exception as exc:
        logger.warning("Ollama health check failed: %s", type(exc).__name__)

    try:
        checks["qdrant"] = request.app.state.vector.health()
    except Exception as exc:
        logger.warning("Qdrant health check failed: %s", type(exc).__name__)

    healthy = all(checks.values())

    return JSONResponse(
        status_code=200 if healthy else 503,
        content={
            "status": "healthy" if healthy else "degraded",
            "services": checks,
        },
    )


@app.get("/models")
def models(request: Request):
    """List available local models."""
    try:
        return {"models": request.app.state.ollama.list_models()}
    except Exception as exc:
        logger.error("Model discovery failed: %s", type(exc).__name__)
        raise HTTPException(
            status_code=503,
            detail="Ollama service unavailable.",
        ) from exc


@app.post("/generate")
def generate(body: GenerateRequest, request: Request):
    """Generate text using the configured local LLM."""
    try:
        result = request.app.state.ollama.generate(body.prompt)

        return {
            "model": settings.generation_model,
            "response": result["response"],
            "eval_count": result.get("eval_count"),
            "eval_duration_ns": result.get("eval_duration"),
            "total_duration_ns": result.get("total_duration"),
        }

    except Exception as exc:
        logger.error("Generation failed: %s", type(exc).__name__)
        raise HTTPException(
            status_code=502,
            detail="Local inference failed.",
        ) from exc


@app.post("/embed")
def embed(body: EmbedRequest, request: Request):
    """Generate a numerical representation of text."""
    try:
        embedding = request.app.state.ollama.embed(body.text)

        return {
            "model": settings.embedding_model,
            "dimensions": len(embedding),
            "embedding": embedding,
        }

    except Exception as exc:
        logger.error("Embedding failed: %s", type(exc).__name__)
        raise HTTPException(
            status_code=502,
            detail="Embedding generation failed.",
        ) from exc


@app.post("/documents")
def upsert_document(body: DocumentRequest, request: Request):
    """Insert or update a document in Qdrant."""
    try:
        embedding = request.app.state.ollama.embed(body.text)

        point_id = request.app.state.vector.upsert(
            document_id=body.document_id,
            text=body.text,
            embedding=embedding,
        )

        return {
            "status": "upserted",
            "document_id": body.document_id,
            "point_id": point_id,
        }

    except Exception as exc:
        logger.error("Document upsert failed: %s", type(exc).__name__)
        raise HTTPException(
            status_code=502,
            detail="Document storage failed.",
        ) from exc


@app.post("/search")
def search(body: SearchRequest, request: Request):
    """Retrieve documents using semantic similarity."""
    try:
        embedding = request.app.state.ollama.embed(body.query)

        results = request.app.state.vector.search(
            embedding=embedding,
            limit=body.limit,
        )

        return {
            "query": body.query,
            "count": len(results),
            "results": results,
        }

    except Exception as exc:
        logger.error("Vector search failed: %s", type(exc).__name__)
        raise HTTPException(
            status_code=502,
            detail="Vector search failed.",
        ) from exc
