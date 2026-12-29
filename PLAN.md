# Local AI Development Environments — Project Plan

## Project Information

- Author: Safwan Hussain
- Role: DevOps Intern
- Organization: Springer Capital / Acumen
- Mentor: Friendy Tan

## 1. Objective

Build a reproducible, cross-platform local AI development
environment using VS Code Dev Containers, Docker Compose,
FastAPI, Qdrant, and Ollama.

The core stack must start using a single docker compose up
command and support CPU-based inference with optional
NVIDIA GPU acceleration.

## 2. Technology Selection

| Component | Technology |
|---|---|
| API | FastAPI |
| Runtime | Python 3.12 |
| Vector database | Qdrant |
| Inference engine | Ollama |
| Generation model | qwen2.5:1.5b |
| Embedding model | all-minilm |
| Orchestration | Docker Compose |
| Development | VS Code Dev Containers |
| Notebooks | JupyterLab (optional) |
| Testing | pytest |
| CI | GitHub Actions |
| NVIDIA acceleration | NVIDIA Container Toolkit |
| macOS acceleration | Native Ollama with Metal |

Exact image versions, dependency versions, and model
digests will be verified and pinned during implementation.

## 3. Verified Development Hardware

- CPU: Intel Core i7-1255U
- Physical cores: 10
- Logical processors: 12
- RAM: 16 GB (2 x 8 GB)
- Reported RAM speed: 3200
- GPU: Intel Iris Xe Graphics
- GPU driver: 32.0.101.5542
- OS: Windows 11 Home, build 26300
- Architecture: x86_64

### Software Environment

- Docker Desktop: 4.84.0
- Docker Engine: 29.6.2
- Docker Compose: 5.3.1
- Python: 3.12.10
- Git: 2.55.0.windows.3
- VS Code: 1.144.0
- PowerShell: 7.7.1

### Linux Environment

- Distribution: Ubuntu 26.04 LTS
- Environment: WSL2
- Kernel: 6.18.33.2-microsoft-standard-WSL2
- Allocated memory: 7.6 GiB
- Swap: 2 GiB
- Python: 3.14.4
- Git: 2.53.0

Docker connectivity and hello-world container execution
have been verified from both Windows and Ubuntu WSL2.

## 4. Proposed Architecture

Contributor
    |
    v
VS Code Dev Container
    |
    v
FastAPI Application
    |
    +---- Qdrant Vector Database
    |
    +---- Ollama Inference Engine

Optional components:

- JupyterLab development environment.
- NVIDIA GPU Compose override.
- Native macOS Ollama integration.

The default configuration will use CPU inference.

## 5. Functional Requirements

- Single-command Docker Compose startup.
- FastAPI application with health and readiness endpoints.
- Qdrant vector storage and semantic retrieval.
- Ollama text generation and embedding generation.
- Automated model initialization.
- Deterministic and idempotent seed fixtures.
- Persistent model and vector database storage.
- Service health checks and startup dependencies.
- Working VS Code devcontainer.
- Optional JupyterLab environment.
- Optional NVIDIA GPU passthrough.
- Native Ollama integration on macOS.

## 6. Proposed API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Application liveness |
| GET | /ready | Dependency readiness |
| POST | /documents | Store documents and embeddings |
| POST | /search | Semantic vector search |
| POST | /generate | Local LLM inference |

Invalid requests and unavailable dependencies will
return appropriate HTTP error responses.

## 7. Reproducibility

- Pin container images and record image digests.
- Pin Python dependencies.
- Record exact model tags and resolved digests.
- Automate model pulls and verify model identity.
- Use deterministic fixture identifiers.
- Make seed initialization idempotent.
- Document hardware and software specifications.
- Provide exact startup and shutdown commands.
- Avoid undocumented manual configuration.

## 8. Security

- Never commit credentials or secrets.
- Use environment variables for configuration.
- Provide .env.example with safe defaults.
- Exclude local secrets through .gitignore.
- Bind development ports to localhost where practical.
- Avoid unnecessary privileged containers.
- Document that this is a development environment,
  not a production-ready deployment.

## 9. Cross-Platform Support

### Windows

Use Docker Desktop with the WSL2 backend.

Validate startup and application functionality from
PowerShell and Ubuntu WSL2.

### Linux

Use Docker Engine and Docker Compose.

Perform independent Linux validation using a separate
Linux host, VM, or suitable GitHub Actions runner.

### macOS

Use Docker Desktop for containerized services.

Use native Ollama for Metal acceleration and connect
the containerized API to the host inference service.

NVIDIA Container Toolkit is not required on macOS.

Documentation and actual runtime verification will
be reported separately.

## 10. GPU Passthrough

Provide an optional NVIDIA GPU Compose override.

Document:

- NVIDIA driver prerequisites.
- NVIDIA Container Toolkit installation on Linux.
- Windows WSL2 GPU requirements.
- Docker GPU configuration.
- One-line GPU verification command.
- CUDA versus Apple Metal.
- CPU fallback behavior.

Actual GPU execution will only be marked as verified
if compatible hardware is available for testing.

## 11. Automated Testing

### Unit Tests

- Configuration validation.
- API request validation.
- Service response handling.
- Error handling.

### Integration Tests

- Application startup and readiness.
- Ollama model availability.
- Embedding generation.
- Qdrant collection initialization.
- Document insertion and retrieval.
- Text generation.
- Seed fixture idempotency.
- Persistent storage.

### Negative Tests

- Invalid request payloads.
- Empty input.
- Unavailable Ollama service.
- Unavailable Qdrant service.
- Missing models.
- Dependency timeouts.

### Continuous Integration

GitHub Actions will run on push and pull requests.

- Windows, Linux, and macOS unit test matrix.
- Linux containerized integration tests.
- Automated service startup.
- Readiness checks.
- Automatic cleanup.
- Test result reporting.

Unit test compatibility will not be presented as
complete Docker stack validation.

## 12. Research Report

The Markdown research report will cover:

1. VS Code Dev Containers.
2. Docker Compose for AI development.
3. Local inference engines and vector databases.
4. Jupyter development workflows.
5. NVIDIA Container Toolkit on Linux and WSL2.
6. Apple Metal versus NVIDIA CUDA.
7. Pinned images and reproducible model pulls.
8. Deterministic seed fixtures.
9. Hardware requirements and platform limitations.
10. Architecture recommendations and trade-offs.

## 13. Deliverables

- PLAN.md
- README.md
- FastAPI application
- Dockerfile
- compose.yaml
- compose.gpu.yaml
- macOS configuration
- VS Code devcontainer
- Optional JupyterLab environment
- Model initialization configuration
- Seed fixture script
- GPU verification script
- Automated pytest tests
- GitHub Actions workflow
- Markdown research report
- Ten-minute contributor walkthrough
- Hardware specifications document
- Cross-platform testing report
- Known limitations document
- Progress log
- Execution evidence

## 14. Implementation Milestones

| Phase | Description | Status |
|---|---|---|
| 1 | Environment verification | Completed |
| 2 | Repository setup and planning | In progress |
| 3 | FastAPI implementation | Pending |
| 4 | Docker Compose and Qdrant | Pending |
| 5 | Ollama integration | Pending |
| 6 | Devcontainer and Jupyter | Pending |
| 7 | GPU and macOS configuration | Pending |
| 8 | Automated tests and CI | Pending |
| 9 | Cross-platform validation | Pending |
| 10 | Documentation and submission | Pending |

## 15. Acceptance Criteria

- Core stack starts using docker compose up.
- FastAPI communicates with Qdrant and Ollama.
- Model initialization is reproducible.
- Seed fixtures are deterministic and idempotent.
- Positive and negative automated tests pass.
- Contributor walkthrough is complete and validated.
- GPU configuration and verification are documented.
- Native macOS Ollama integration is documented.
- The stack is tested on at least two operating systems.
- Actual results and limitations are documented.
- Git history contains meaningful incremental commits.

## 16. Known Limitations

- No NVIDIA GPU detected on the primary host.
- WSL2 has limited allocated memory.
- Windows and Ubuntu WSL2 share a Docker Engine.
- Independent Linux stack validation remains pending.
- Access to macOS hardware is not confirmed.
- GPU runtime validation remains pending.

A lightweight generation model is selected to support
contributors using CPU-only development machines.

## 17. Progress and Communication

Maintain one check-in per working day containing:

- Specific files modified.
- Work completed.
- Technical decisions and rationale.
- Commands executed.
- Actual test results.
- Commit references and evidence.
- Blockers and resolutions.
- Actual working hours.
- Next planned actions.

Commit each meaningful implementation milestone
separately and communicate blockers early.

All implementation and testing claims must be
supported by actual execution evidence.