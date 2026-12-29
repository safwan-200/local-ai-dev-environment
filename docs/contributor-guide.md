# 10-Minute New Contributor Walkthrough

**Project:** Local AI Development Environment

**Author:** Safwan Hussain

**Organization:** Springer Capital

**Last updated:** December 29, 2026

## 1. Introduction

This guide helps new contributors configure and launch a
reproducible local AI development environment using:

- FastAPI for application development.
- Qdrant for vector storage and semantic search.
- Ollama for local language model inference and embeddings.
- Docker Compose for service orchestration.
- VS Code Dev Containers for consistent development tooling.
- Pytest for automated application validation.
- GitHub Actions for continuous integration.

The default environment runs on CPUs and does not require
a dedicated GPU or a commercial AI API subscription.

The walkthrough targets approximately 10 minutes of active
setup time. Initial Docker image downloads, model downloads,
and image builds may require additional time depending on
network speed and available hardware.

## 2. Prerequisites

Install the following tools before starting:

- Git.
- Docker Desktop on Windows or macOS, or Docker Engine on Linux.
- Docker Compose v2.24.4 or newer.
- Visual Studio Code.
- VS Code Dev Containers extension.

Recommended system resources:

| Resource | Recommendation |
|---|---|
| CPU | 4 logical processors or more |
| RAM | 16 GB host memory recommended |
| Docker memory | Approximately 8 GB |
| Storage | At least 10 GB available |
| GPU | Optional |
| Internet | Required for initial provisioning |

Windows contributors should enable the WSL2 backend and
Docker Desktop integration with their Linux distribution.

The repository is private. Contributors must have authorized
GitHub access before cloning it.

## 3. Walkthrough Schedule

| Time | Activity |
|---|---|
| Minute 0-1 | Verify prerequisites |
| Minute 1-2 | Clone the repository |
| Minute 2-3 | Configure environment variables |
| Minute 3-5 | Launch Docker Compose |
| Minute 5-6 | Verify service health |
| Minute 6-7 | Execute an AI inference request |
| Minute 7-8 | Seed and query the vector database |
| Minute 8-9 | Open the VS Code devcontainer |
| Minute 9-10 | Execute tests and review the workflow |

Download and build times are excluded from these estimates.

## 4. Minute 0-1: Verify Prerequisites

Open PowerShell on Windows or a terminal on Linux/macOS.

Run:

```bash
git --version
docker --version
docker compose version
docker info
```

Verify that Docker is running:

```bash
docker run --rm hello-world
```

If Docker is unavailable, start Docker Desktop or the Linux
Docker service before continuing.

## 5. Minute 1-2: Clone the Repository

```bash
git clone https://github.com/safwan-200/local-ai-dev-environment.git
cd local-ai-dev-environment
```

Open the project in Visual Studio Code:

```bash
code .
```

All subsequent Compose commands should be executed from
the repository root unless otherwise specified.

## 6. Minute 2-3: Configure the Environment

Create the local environment configuration.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Review the configuration before starting the environment.

Default service endpoints:

| Service | Host endpoint |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| Qdrant | http://localhost:6333 |
| Qdrant dashboard | http://localhost:6333/dashboard |
| Containerized Ollama | http://localhost:11435 |

The containerized Ollama service uses host port 11435 to
avoid conflicts with native Ollama installations commonly
using port 11434.

Internal container communication uses Docker service names.

Do not commit the local .env file or credentials.

## 7. Minute 3-5: Launch the AI Stack

Validate the Compose configuration:

```bash
docker compose config --quiet
```

Launch the complete environment:

```bash
docker compose up -d --build
```

Docker Compose automatically:

1. Builds the FastAPI application image.
2. Starts the Qdrant vector database.
3. Starts the Ollama inference service.
4. Downloads the required AI models.
5. Waits for service readiness.
6. Starts the FastAPI application.

The default models are:

- qwen2.5:1.5b for text generation.
- all-minilm:latest for 384-dimensional embeddings.

Model files are stored in a persistent Docker volume and
are reused during subsequent launches.

Monitor startup:

```bash
docker compose ps -a
docker compose logs ollama-init
```

The model initialization container is expected to exit
successfully after provisioning.

An exited initialization container with exit code 0 is
normal and does not indicate a failure.

## 8. Minute 5-6: Verify Service Health

Windows PowerShell:

```powershell
Invoke-RestMethod http://localhost:8000/health |
    ConvertTo-Json -Depth 5
```

Linux/macOS:

```bash
curl -fsS http://localhost:8000/health
```

Expected response:

```json
{
  "status": "healthy",
  "services": {
    "ollama": true,
    "qdrant": true,
    "generation_model": true,
    "embedding_model": true
  }
}
```

Verify the installed AI models:

```bash
docker compose exec ollama ollama list
```

Open the interactive API documentation:

http://localhost:8000/docs

Open the Qdrant dashboard:

http://localhost:6333/dashboard

## 9. Minute 6-7: Execute an AI Inference Request

Windows PowerShell:

```powershell
$body = @{
    prompt = "Explain Docker Compose in two short sentences."
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri http://localhost:8000/generate `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

Linux/macOS:

```bash
curl -fsS \
  -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Explain Docker Compose in two short sentences."}'
```

The API forwards the request to Ollama and returns a
generated response.

The first request may take longer because the model must
be loaded into memory.

Exact generated text may vary across platforms and
inference implementations.

## 10. Minute 7-8: Seed and Query the Vector Database

Insert a sample document through the FastAPI interface.

Windows PowerShell:

```powershell
$document = @{
    document_id = "contributor-demo"
    text = "Docker Compose manages multi-container applications."
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri http://localhost:8000/documents `
    -Method Post `
    -ContentType "application/json" `
    -Body $document
```

Linux/macOS:

```bash
curl -fsS \
  -X POST http://localhost:8000/documents \
  -H "Content-Type: application/json" \
  -d '{"document_id":"contributor-demo","text":"Docker Compose manages multi-container applications."}'
```

The application generates an embedding and stores the
document in Qdrant using a deterministic point identifier.

Perform a semantic search.

Windows PowerShell:

```powershell
$query = @{
    query = "How do I manage multiple containers?"
    limit = 3
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri http://localhost:8000/search `
    -Method Post `
    -ContentType "application/json" `
    -Body $query |
    ConvertTo-Json -Depth 10
```

Linux/macOS:

```bash
curl -fsS \
  -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{"query":"How do I manage multiple containers?","limit":3}'
```

The API returns matching documents ranked by vector
similarity.

Repeating the document insertion with the same document
identifier updates the existing record rather than
creating duplicate records.

The repository also includes a reusable seed script at:

`scripts/seed_data.py`

The demonstration document is stored persistently. Use a
disposable development environment when experimenting with
test data.

## 11. Minute 8-9: Open the VS Code Devcontainer

Stop the runtime environment while preserving its volumes:

```bash
docker compose down
```

Open the repository in VS Code:

```bash
code .
```

Open the Command Palette:

- Windows/Linux: Ctrl+Shift+P
- macOS: Cmd+Shift+P

Select:

`Dev Containers: Reopen in Container`

VS Code builds the development image and attaches to the
FastAPI development container.

The development environment includes:

- Python 3.12.10.
- Pytest.
- Pytest-cov.
- Ruff.
- Pip-audit.
- Application dependencies.
- Uvicorn live reload.
- Connectivity to Qdrant and Ollama.

Open a new integrated terminal inside the devcontainer.

Verify the environment:

```bash
pwd
whoami
python --version
python -m pip check
```

The expected workspace is `/workspace`.

The development container runs using the non-root
`appuser` account.

Changes to application source files are reflected through
the mounted workspace and Uvicorn live reload.

## 12. Minute 9-10: Run Automated Tests

Execute the following commands inside the devcontainer.

Run code quality checks:

```bash
python -m ruff check app scripts tests
python -m ruff format --check app scripts tests
```

Run isolated unit tests:

```bash
python -m pytest -m unit -q
```

The repository contains 137 unit tests and 15 live
integration tests.

Run application coverage:

```bash
python -m pytest -m unit \
  --cov=app \
  --cov-branch \
  --cov-report=term-missing
```

The recorded independent Linux CI validation achieved:

- 137 passing unit tests.
- 15 passing live integration tests.
- 152 passing tests in the complete suite.
- 100% measured application statement and branch coverage.

Coverage measures executed application code and does not
guarantee the absence of defects.

Review `.github/workflows/ci.yml` for the complete
integration test execution procedure and CI configuration.

## 13. Optional NVIDIA GPU Acceleration

GPU acceleration is not required for the default workflow.

On a compatible NVIDIA-equipped Linux or Windows WSL2
system, verify container GPU access using:

```bash
bash scripts/verify-gpu.sh
```

After successful verification, stop the existing stack:

```bash
docker compose down
```

Start the GPU-enabled configuration:

```bash
docker compose \
  -f compose.yaml \
  -f compose.gpu.yaml \
  up -d --build
```

Inspect model execution:

```bash
docker compose exec ollama ollama ps
```

GPU passthrough configuration and CUDA image availability
were validated during project development.

Physical NVIDIA GPU execution was not tested because
compatible hardware was unavailable.

## 14. Optional Native macOS Ollama

macOS contributors can run Ollama natively to access
supported Apple Metal acceleration.

Install Ollama on the macOS host and ensure its server
is running.

Provision the required models:

```bash
ollama pull qwen2.5:1.5b
ollama pull all-minilm:latest
```

Stop the default containerized stack before switching:

```bash
docker compose down
```

Start the macOS configuration:

```bash
docker compose \
  -f compose.yaml \
  -f compose.macos.yaml \
  up -d --build
```

The FastAPI container communicates with native Ollama
through `host.docker.internal:11434`.

NVIDIA Container Toolkit is not required on macOS.

Refer to `docs/macos-guide.md` for detailed instructions.

Physical macOS and Metal execution remain unverified.

## 15. Troubleshooting

### Docker is not running

Start Docker Desktop or the Linux Docker service.

Verify:

```bash
docker info
```

### A service port is already occupied

Review the port configuration in `.env`.

The default Ollama host port is 11435 to avoid conflicts
with native Ollama.

Restart the stack after changing port assignments.

### Models are unavailable

Inspect the model initialization logs:

```bash
docker compose logs ollama-init
docker compose exec ollama ollama list
```

Check internet connectivity and available disk space.

### FastAPI is unhealthy

Inspect service status and application logs:

```bash
docker compose ps -a
docker compose logs --tail 100 api
docker compose logs --tail 100 ollama
docker compose logs --tail 100 qdrant
```

Verify that the model initialization process completed.

### Permission errors in development or CI

The application intentionally runs as a non-root user.

Ensure development workspace permissions permit necessary
writes and use writable temporary directories for
test caches and coverage output where appropriate.

Refer to `docs/cross-platform-validation.md` for the
documented Linux CI permission remediation.

Do not disable non-root execution merely to bypass
permission errors.

### Slow inference

CPU inference performance depends on available memory,
processor capabilities, and model size.

Allow additional time for initial model loading.

Avoid running multiple large models simultaneously on
resource-constrained systems.

## 16. Daily Development Workflow

A typical contributor workflow consists of:

1. Pulling the latest repository changes.
2. Opening the VS Code devcontainer.
3. Checking integrated service health.
4. Implementing application changes.
5. Running Ruff and automated tests.
6. Reviewing changes before committing.
7. Pushing changes and monitoring GitHub Actions.

Useful Git commands:

```bash
git status
git diff
git diff --check
```

Run the relevant tests before committing changes.

Never commit credentials, private environment files,
local model binaries, or sensitive application data.

## 17. Shutdown and Data Persistence

Stop the default environment:

```bash
docker compose down
```

This preserves the named volumes containing downloaded
models and Qdrant data.

For the development or platform-specific configurations,
use the corresponding Compose file combination when
shutting down.

To restart the default environment:

```bash
docker compose up -d
```

For an intentional complete reset only:

```bash
docker compose down -v
```

WARNING: The `-v` option deletes persistent volumes,
including downloaded containerized models and stored
vector database records.

Do not execute this command unless data removal is intended.

## 18. Contributor Acceptance Checklist

- [ ] Repository cloned successfully.
- [ ] Local environment configuration created.
- [ ] Docker Compose configuration validated.
- [ ] FastAPI service running.
- [ ] Qdrant service running.
- [ ] Ollama service running.
- [ ] Required models available.
- [ ] Integrated health endpoint returns healthy.
- [ ] Text generation request succeeds.
- [ ] Document insertion succeeds.
- [ ] Semantic search succeeds.
- [ ] VS Code devcontainer opens successfully.
- [ ] Unit tests pass.
- [ ] Code quality checks pass.
- [ ] Contributor understands volume persistence.

## 19. Additional Documentation

- [Research report](research-report.md)
- [Hardware specifications](hardware-specifications.md)
- [Testing report](testing-report.md)
- [Cross-platform validation](cross-platform-validation.md)
- [Native macOS guide](macos-guide.md)
- [Project acceptance criteria](../PLAN.md)
- [Supporting evidence](../evidence/)

## 20. Validation Summary

The project was validated using a Windows host with
Docker Desktop and WSL2, and an independent Ubuntu 24.04
GitHub Actions runner.

Native Windows and Ubuntu unit test jobs also completed
successfully.

The default CPU-based stack is the recommended starting
point for new contributors.

Physical NVIDIA CUDA and Apple Metal acceleration remain
hardware-dependent validation items.

This guide provides a consistent onboarding workflow for
local AI application development without requiring
external commercial AI services.
