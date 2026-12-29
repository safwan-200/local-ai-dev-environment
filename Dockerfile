# Pinned Python runtime
FROM python:3.12.10-slim-bookworm AS base

# Python runtime configuration
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /workspace

# Create a non-root application user
RUN groupadd --gid 10001 appuser \
    && useradd --uid 10001 \
       --gid appuser \
       --create-home \
       --shell /bin/bash appuser

# Upgrade pip to address known security vulnerabilities
RUN python -m pip install --upgrade pip==26.2

# Install application dependencies
COPY requirements.txt requirements-dev.txt ./

RUN python -m pip install -r requirements.txt

# Development image
FROM base AS development

RUN python -m pip install -r requirements-dev.txt

COPY --chown=appuser:appuser . .

# Ensure development workspace is writable
RUN chown -R appuser:appuser /workspace

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# Default runtime image
FROM base AS runtime

COPY --chown=appuser:appuser app/ ./app/

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/live', timeout=3)"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]