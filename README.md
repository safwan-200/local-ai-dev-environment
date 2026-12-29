# Local AI Development Environment

![Python](https://img.shields.io/badge/Python-3.12.10-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688)
![Tests](https://img.shields.io/badge/tests-152%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)
![Platforms](https://img.shields.io/badge/platforms-Windows%20%7C%20Linux-blue)
![CI](https://github.com/safwan-200/local-ai-dev-environment/actions/workflows/ci.yml/badge.svg)

A reproducible, containerized local AI development
environment integrating FastAPI, Qdrant, Ollama,
VS Code Dev Containers, and optional GPU acceleration.

Developed as part of a DevOps internship project
at Springer Capital.

**Author:** Safwan Hussain

**Role:** DevOps Intern

**Project version:** 1.0

**Validation date:** December 29, 2026

---

## Overview

This project addresses the challenges of configuring
consistent AI development environments across different
operating systems and hardware configurations.

It provides a complete local AI infrastructure stack
that can be launched using Docker Compose.

The environment supports text generation, embedding
generation, vector storage, semantic search, automated
model provisioning, persistent storage, and consistent
development tooling.

The default configuration runs entirely on CPUs and
does not require dedicated GPU hardware or commercial
AI API credentials.

## Key Features

- Single-command Docker Compose deployment.
- Containerized FastAPI application.
- Local language model inference through Ollama.
- Qdrant vector database integration.
- 384-dimensional embedding generation.
- Semantic document search.
- Deterministic document identifiers.
- Reproducible database seed fixtures.
- Persistent model and database storage.
- Automated model provisioning.
- Service health checks and startup dependencies.
- VS Code Dev Containers integration.
- Uvicorn application live reload.
- Non-root application execution.
- Multi-stage Dockerfile.
- Optional NVIDIA GPU passthrough.
- Native macOS Ollama integration.
- Automated unit and live integration testing.
- Cross-platform GitHub Actions CI.
- Python dependency security auditing.
- Comprehensive technical documentation.

## Project Results

| Metric | Result |
|---|---|
| Unique automated tests | 152 |
| Unit tests | 137 passed |
| Live integration tests | 15 passed |
| Application statement coverage | 100% |
| Measured branch coverage | 100% |
| CI test executions | 441 |
| Successful CI jobs | 3 |
| Independent runtime platforms | 2 |
| Known Python dependency vulnerabilities | None detected at audit time |
| Supporting evidence files | 70 |
| Research report | 4,606 words |
| Contributor walkthrough | 2,119 words |

The 441 CI test executions include repeated execution
of the same 152 unique test cases across multiple jobs.

Coverage results reflect the measured application
modules and do not guarantee defect-free software.

## Architecture

```mermaid
flowchart TD
    U[Developer or API Client]
    V[VS Code Dev Container]
    A[FastAPI Application]
    O[Ollama Inference Engine]
    Q[Qdrant Vector Database]
    I[Model Initialization Service]
    M[(Persistent Model Volume)]
    D[(Persistent Vector Volume)]

    U --> A
    V --> A
    A --> O
    A --> Q
    I --> O
    O --> M
    Q --> D
```

The application communicates with Ollama and Qdrant
through an isolated Docker bridge network.

The model initialization service provisions the
required AI models before the application starts.

Named volumes preserve models and vector records
across container recreation.

Host-facing ports are restricted to the loopback
interface for local development.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.12.10 |
| Application framework | FastAPI |
| Application server | Uvicorn |
| Vector database | Qdrant 1.14.1 |
| Inference engine | Ollama 0.9.6 |
| Generation model | qwen2.5:1.5b |
| Embedding model | all-minilm:latest |
| Embedding dimensions | 384 |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Development environment | VS Code Dev Containers |
| Testing | pytest |
| Coverage | pytest-cov |
| Code quality | Ruff |
| Dependency auditing | pip-audit |
| Continuous integration | GitHub Actions |
| Optional GPU acceleration | NVIDIA CUDA |
| Optional macOS acceleration | Apple Metal |

## Repository Structure

```text
local-ai-dev-environment/
├── .devcontainer/
│   ├── devcontainer.json
│   └── compose.dev.yaml
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   └── services.py
├── docs/
│   ├── contributor-guide.md
│   ├── cross-platform-validation.md
│   ├── hardware-specifications.md
│   ├── macos-guide.md
│   ├── research-report.md
│   └── testing-report.md
├── evidence/
│   └── ci/
├── scripts/
│   ├── seed_data.py
│   └── verify-gpu.sh
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_config.py
│   ├── test_integration.py
│   ├── test_ollama_service.py
│   └── test_qdrant_service.py
├── .dockerignore
├── .env.example
├── .gitattributes
├── .gitignore
├── compose.yaml
├── compose.gpu.yaml
├── compose.macos.yaml
├── Dockerfile
├── PLAN.md
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Quick Start

### 1. Prerequisites

Install:

- Git.
- Docker Desktop or Docker Engine.
- Docker Compose v2.24.4 or newer.
- Visual Studio Code.
- VS Code Dev Containers extension.

Recommended host memory is 16 GB, with approximately
8 GB available to Docker.

At least 10 GB of available storage is recommended.

Dedicated GPU hardware is optional.

### 2. Clone the Repository

The repository is private and requires authorized
GitHub access.

```bash
git clone https://github.com/safwan-200/local-ai-dev-environment.git
cd local-ai-dev-environment
```

### 3. Configure Environment Variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Review the environment configuration before deployment.

Do not commit the local `.env` file.

### 4. Launch the Complete Stack

```bash
docker compose config --quiet
docker compose up -d --build
```

The initial startup automatically provisions the
required generation and embedding models.

Initial downloads and image builds may require
additional time.

### 5. Verify Service Status

```bash
docker compose ps -a
docker compose logs ollama-init
```

The model initialization service is expected to
exit successfully after downloading the models.

### 6. Verify Integrated Health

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

## Service Endpoints

| Service | Default URL |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| Integrated health | http://localhost:8000/health |
| Qdrant | http://localhost:6333 |
| Qdrant dashboard | http://localhost:6333/dashboard |
| Containerized Ollama | http://localhost:11435 |

Ollama uses host port 11435 to avoid conflicts with
native Ollama installations on port 11434.

Internal container communication uses port 11434.

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health/live` | Application liveness |
| GET | `/health` | Integrated service health |
| GET | `/models` | Available AI models |
| POST | `/generate` | Generate text |
| POST | `/embed` | Generate embeddings |
| POST | `/documents` | Insert or update documents |
| POST | `/search` | Perform semantic search |

Interactive API documentation is available through
Swagger UI.

### Text Generation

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

### Embedding Generation

```bash
curl -fsS \
  -X POST http://localhost:8000/embed \
  -H "Content-Type: application/json" \
  -d '{"text":"Reproducible AI development environments"}'
```

The embedding model generates 384-dimensional vectors.

### Document Insertion

```bash
curl -fsS \
  -X POST http://localhost:8000/documents \
  -H "Content-Type: application/json" \
  -d '{"document_id":"demo-001","text":"Kubernetes provides container orchestration, autoscaling, and self-healing."}'
```

### Semantic Search

```bash
curl -fsS \
  -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{"query":"Which platform automatically scales containers?","limit":3}'
```

The preceding curl examples use Bash-compatible syntax.

Windows contributors can use Swagger UI or the
PowerShell examples in the contributor guide.

## VS Code Development Container

The repository provides a dedicated development
container configuration with consistent Python
dependencies and development tools.

To begin development, stop the runtime stack while
preserving its volumes:

```bash
docker compose down
code .
```

Open the VS Code Command Palette and select:

`Dev Containers: Reopen in Container`

The development environment provides:

- Python 3.12.10.
- Pytest and coverage tools.
- Ruff formatting and linting.
- Pip-audit dependency scanning.
- Mounted application source code.
- Uvicorn live reload.
- Non-root application execution.
- Connectivity to Ollama and Qdrant.

The workspace is located at `/workspace`.

The application runs as `appuser` with UID and GID 10001.

### Development Environment Evidence

![VS Code Dev Container](evidence/25-vscode-devcontainer.png)

## Optional NVIDIA GPU Acceleration

The default Compose configuration is CPU-compatible.

Compatible NVIDIA-equipped systems can use the
optional GPU configuration.

First verify container GPU access:

```bash
bash scripts/verify-gpu.sh
```

The verification script executes:

```bash
docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
```

After successful GPU verification:

```bash
docker compose down

docker compose \
  -f compose.yaml \
  -f compose.gpu.yaml \
  up -d --build
```

Inspect the inference processor after loading a model:

```bash
docker compose exec ollama ollama ps
```

Native Linux systems require compatible NVIDIA drivers
and NVIDIA Container Toolkit configuration.

Windows GPU acceleration requires a compatible NVIDIA
GPU, supported Windows driver, and WSL2-based Docker
configuration.

GPU Compose configuration, script syntax, and CUDA
image manifest availability were validated.

Physical CUDA execution was not performed because
compatible NVIDIA hardware was unavailable.

## Native macOS Ollama

On compatible Apple systems, native Ollama can use
Apple Metal acceleration.

The macOS configuration runs FastAPI and Qdrant in
containers while Ollama executes directly on the host.

Install and start native Ollama, then provision:

```bash
ollama pull qwen2.5:1.5b
ollama pull all-minilm:latest
```

Stop the default stack and launch the macOS override:

```bash
docker compose down

docker compose \
  -f compose.yaml \
  -f compose.macos.yaml \
  up -d --build
```

FastAPI communicates with native Ollama through:

`http://host.docker.internal:11434`

NVIDIA Container Toolkit is not required on macOS.

See the [macOS integration guide](docs/macos-guide.md)
for detailed setup and troubleshooting.

The macOS configuration was structurally validated.
Physical macOS and Metal execution remain unverified.

## Reproducibility

The project incorporates the following reproducibility
mechanisms:

- Explicit container image versions.
- Version-pinned direct Python dependencies.
- Automated model provisioning.
- Persistent model storage.
- Persistent vector database storage.
- Deterministic document identifiers.
- Repeatable database seed fixtures.
- Consistent inference configuration.
- Shared development container configuration.
- Automated cross-platform validation.

Default inference settings:

| Parameter | Value |
|---|---|
| Temperature | 0.0 |
| Seed | 42 |
| Maximum generated tokens | 256 |
| Embedding dimensions | 384 |

The project provides practical development
reproducibility rather than strict bit-for-bit
reproducibility.

Container and model tags may change. Fully immutable
image digests, model identity enforcement, and hashed
transitive dependency lockfiles remain potential
future improvements.

## Automated Testing

The test suite includes:

| Test module | Responsibility |
|---|---|
| test_config.py | Configuration and validation |
| test_ollama_service.py | Inference service behavior |
| test_qdrant_service.py | Vector database behavior |
| test_api.py | FastAPI endpoint behavior |
| test_integration.py | Live end-to-end service validation |

Run the following commands inside the devcontainer.

### Unit Tests

```bash
python -m pytest -m unit -q
```

### Application Coverage

```bash
python -m pytest -m unit \
  --cov=app \
  --cov-branch \
  --cov-report=term-missing
```

### Code Quality

```bash
python -m ruff check app scripts tests
python -m ruff format --check app scripts tests
```

### Dependency Compatibility

```bash
python -m pip check
```

### Security Auditing

```bash
python -m pip_audit -r requirements.txt
python -m pip_audit -r requirements-dev.txt
python -m pip_audit
```

The complete live integration testing procedure is
defined in `.github/workflows/ci.yml`.

## Test Coverage Results

| Application module | Statements | Missed | Coverage |
|---|---:|---:|---:|
| app/config.py | 21 | 0 | 100% |
| app/main.py | 96 | 0 | 100% |
| app/services.py | 56 | 0 | 100% |
| Total | 173 | 0 | 100% |

All six measured application branches were covered.

Independent Linux complete-suite results:

```text
152 passed, 1 warning in 13.31s
Required test coverage of 100% reached.
Total coverage: 100.00%
```

The recorded warning concerns Starlette TestClient
and future HTTP client compatibility.

It did not cause test failures.

## Continuous Integration

GitHub Actions validates application quality and
infrastructure behavior.

The CI workflow includes:

1. Ubuntu 24.04 quality and unit tests.
2. Windows Server 2025 quality and unit tests.
3. Independent Ubuntu 24.04 full-stack integration.

The independent Linux job validates:

- Docker Compose configurations.
- Runtime container deployment.
- Automated model provisioning.
- Integrated service health.
- Development container image deployment.
- Live integration tests.
- Complete application test suite.
- Application coverage threshold.
- Machine-readable test reports.
- Infrastructure diagnostics.
- Artifact collection.
- Container and volume cleanup.

### Recorded CI Results

| Job or test suite | Passed | Failed |
|---|---:|---:|
| Ubuntu unit tests | 137 | 0 |
| Windows unit tests | 137 | 0 |
| Linux integration tests | 15 | 0 |
| Linux complete suite | 152 | 0 |
| Total executions | 441 | 0 |

Successful validation commit: `9abba3c`

Workflow duration: 2 minutes and 16 seconds.

### GitHub Actions Evidence

![Successful GitHub Actions Workflow](evidence/53-github-actions-success.png)

Detailed CI evidence is preserved in `evidence/ci/`.

## Cross-Platform Validation

| Environment | Validation | Result |
|---|---|---|
| Windows Docker Desktop with WSL2 | Complete local AI stack | Passed |
| Windows Docker Desktop with WSL2 | VS Code devcontainer | Passed |
| Windows Server 2025 CI | Native unit tests | Passed |
| Ubuntu 24.04 CI | Native unit tests | Passed |
| Independent Ubuntu 24.04 CI | Complete AI stack | Passed |
| Independent Ubuntu 24.04 CI | Development Compose configuration | Passed |
| NVIDIA GPU configuration | Structural validation | Passed |
| macOS native Ollama configuration | Structural validation | Passed |
| Physical NVIDIA CUDA | Hardware execution | Not tested |
| Physical Apple Metal | Hardware execution | Not tested |

Windows and its local WSL2 distribution are not
counted as independent Docker runtime environments.

The independent Ubuntu GitHub Actions runner
provides the second runtime validation environment.

## Performance Observations

The following results were recorded during a local
CPU-based Ollama generation request.

| Metric | Result |
|---|---|
| Generation model | qwen2.5:1.5b |
| Generated tokens | 49 |
| Total request duration | 12.98 seconds |
| Model loading duration | 10.72 seconds |
| Token evaluation duration | 1.65 seconds |
| Token generation throughput | 29.61 tokens/second |
| Execution processor | CPU |

These are single-workload observations, not a
comprehensive performance benchmark.

### Container Memory Utilization

| Service | Observed memory |
|---|---|
| FastAPI | 89.41 MiB |
| Qdrant | 59.88 MiB |
| Ollama | 1.156 GiB |

Memory utilization varies with workload and
model loading behavior.

### Semantic Search Experiment

The database was seeded with documents describing
Docker Compose, Kubernetes, and Terraform.

Example query:

"Which tool automatically scales containers and
provides self-healing?"

| Rank | Document | Similarity score |
|---|---|---|
| 1 | Kubernetes | 0.55217123 |
| 2 | Docker Compose | 0.37885776 |
| 3 | Terraform | 0.17410746 |

Kubernetes was returned as the highest-ranked result.

Similarity scores are not calibrated probabilities
or general accuracy measurements.

## Application Screenshots

### FastAPI Swagger UI

![FastAPI Swagger UI](evidence/09-swagger-ui.png)

### Qdrant Dashboard

![Qdrant Dashboard](evidence/15-qdrant-dashboard.png)

## Security Considerations

The project incorporates:

- Non-root application execution.
- Multi-stage container builds.
- Separation of runtime and development dependencies.
- Loopback-bound host service ports.
- Dedicated container networking.
- Input validation.
- Upstream service error handling.
- Environment configuration separation.
- Python dependency vulnerability auditing.
- Dependency compatibility checks.

The recorded runtime, development, and installed
Python dependency audits reported no known
vulnerabilities.

These findings are limited to the recorded audit
date and vulnerability database coverage.

They do not constitute a complete container image
or infrastructure security assessment.

This project is intended for trusted local
development and is not production-hardened.

Public deployment requires additional authentication,
authorization, TLS, rate limiting, and infrastructure
security controls.

## Technical Documentation

| Document | Description |
|---|---|
| [Research report](docs/research-report.md) | Comprehensive technical research and experimental results |
| [Contributor walkthrough](docs/contributor-guide.md) | Ten-minute onboarding target and development workflow |
| [Hardware specifications](docs/hardware-specifications.md) | Local host and environment assessment |
| [Cross-platform validation](docs/cross-platform-validation.md) | Independent Windows and Linux validation |
| [Testing report](docs/testing-report.md) | Automated testing, coverage, and security results |
| [macOS integration guide](docs/macos-guide.md) | Native Ollama and Metal configuration |
| [Project plan](PLAN.md) | Scope, architecture, milestones, and acceptance criteria |
| [Supporting evidence](evidence/) | Screenshots, logs, reports, and validation artifacts |

## Troubleshooting

### Docker or Compose is unavailable

Verify the Docker installation:

```bash
docker info
docker compose version
```

Start Docker Desktop or the native Linux Docker
service if necessary.

### Application is unhealthy

```bash
docker compose ps -a
docker compose logs --tail 100 api
docker compose logs --tail 100 ollama
docker compose logs --tail 100 qdrant
```

### Models are missing

```bash
docker compose logs ollama-init
docker compose exec ollama ollama list
```

### Port conflicts

Review port assignments in `.env`.

The default containerized Ollama host port is
11435 rather than 11434.

### Development permission errors

The application intentionally runs as a non-root user.

The Linux CI permission remediation redirects
coverage and pytest cache files to writable
temporary directories.

See the cross-platform validation document for
additional details.

## Shutdown and Persistence

Stop the default stack:

```bash
docker compose down
```

Downloaded models and vector records remain in
persistent Docker volumes.

Restart the environment:

```bash
docker compose up -d
```

For GPU, macOS, or development configurations,
use the same Compose file combination used to
start the environment.

For an intentional destructive reset only:

```bash
docker compose down -v
```

Warning: This deletes persistent volumes and their
stored models and vector database records.

## Known Limitations

- Physical NVIDIA CUDA execution was not tested.
- Physical Apple Metal execution was not tested.
- Model tags are not enforced as immutable digests.
- Transitive Python dependencies are not fully
  locked with package hashes.
- Jupyter integration is discussed but not deployed.
- Complete retrieval-augmented generation
  orchestration is outside the implemented scope.
- The contributor walkthrough duration is a target,
  not a measured fresh-install benchmark.
- Full container image vulnerability scanning is
  outside the recorded Python dependency audit.

## Future Improvements

Potential extensions include:

- Physical GPU benchmarking.
- Immutable image and model versioning.
- Fully resolved dependency lockfiles.
- Container image security scanning.
- Software bills of materials.
- Prometheus and Grafana monitoring.
- Jupyter notebook integration.
- Retrieval-augmented generation workflows.
- Concurrent inference benchmarking.
- Production authentication and authorization.

## Project Status

The core CPU-based environment has been implemented
and validated across Windows and independent Linux
runtime environments.

The application, infrastructure, automated tests,
CI pipeline, reproducibility mechanisms, and
technical documentation are available in this
repository.

Hardware-dependent GPU execution remains explicitly
unverified.

## Author

**Safwan Hussain**

DevOps Intern — Springer Capital

Information Technology — Florida International University

GitHub: https://github.com/safwan-200

---

Developed as a practical research and implementation
project focused on reproducible AI infrastructure,
container orchestration, cross-platform development,
and DevOps engineering practices.
