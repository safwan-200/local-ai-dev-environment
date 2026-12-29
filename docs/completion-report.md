# Final Project Completion Report

## Local AI Development Environments: Devcontainers, Docker Compose, and GPU Passthrough

**Author:** Safwan Hussain

**Position:** DevOps Intern

**Organization:** Springer Capital

**Supervisor:** Friendy Tan

**Completion date:** December 29, 2026

**Project version:** 1.0

---

## 1. Executive Summary

The Local AI Development Environment project has been
implemented and technically validated.

The project delivers a reproducible, containerized AI
development environment integrating FastAPI, Qdrant,
Ollama, Docker Compose, and VS Code Dev Containers.

The implementation supports local text generation,
embedding generation, semantic vector search, persistent
storage, automated model provisioning, and consistent
development tooling.

The default environment operates on CPUs, with optional
configuration for NVIDIA GPU passthrough and native
macOS Ollama integration.

The complete CPU-based infrastructure was successfully
validated on Windows Docker Desktop with WSL2 and an
independent Ubuntu 24.04 GitHub Actions runner.

## 2. Project Objectives

The project was designed to accomplish the following:

- Research modern local AI development environments.
- Standardize development dependencies and tooling.
- Simplify multi-container AI infrastructure deployment.
- Support local inference and vector database operations.
- Improve development environment reproducibility.
- Document GPU acceleration across supported platforms.
- Validate functionality across independent environments.
- Provide an accessible contributor onboarding workflow.
- Establish automated testing and continuous integration.

## 3. Completed Deliverables

| Deliverable | Status |
|---|---|
| Comprehensive Markdown research report | Completed |
| FastAPI application | Implemented and tested |
| Qdrant vector database | Implemented and tested |
| Ollama inference engine | Implemented and tested |
| Single-command Docker Compose deployment | Validated |
| VS Code development container | Validated |
| Automated model provisioning | Validated |
| Persistent model and vector storage | Validated |
| Reproducible seed fixtures | Validated |
| NVIDIA GPU Compose override | Configuration validated |
| One-line GPU verification script | Implemented |
| Native macOS Ollama configuration | Configuration validated |
| Independent cross-platform testing | Completed |
| Automated CI pipeline | Successfully validated |
| Ten-minute contributor walkthrough | Completed |
| Professional repository README | Completed |
| Consolidated technical audit | Passed |

## 4. Technical Implementation

The implemented environment consists of:

- FastAPI application and REST API endpoints.
- Qdrant vector database with cosine similarity search.
- Ollama local language model inference.
- Docker Compose service orchestration.
- Automated model initialization.
- Persistent Docker volumes.
- Dedicated Docker bridge networking.
- Multi-stage Docker application images.
- Non-root application execution.
- VS Code development container configuration.
- Optional platform-specific Compose overrides.

### Technology Versions

| Component | Version |
|---|---|
| Python | 3.12.10 |
| Qdrant | 1.14.1 |
| Ollama | 0.9.6 |
| Pytest | 9.0.3 |
| Ruff | 0.11.8 |
| Pip-audit | 2.9.0 |
| Application | 0.1.0 |

### AI Models

| Purpose | Model |
|---|---|
| Text generation | qwen2.5:1.5b |
| Embedding generation | all-minilm:latest |
| Embedding dimensions | 384 |

## 5. Application Functionality

The following API endpoints were implemented:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application information |
| GET | /health/live | Application liveness |
| GET | /health | Integrated service health |
| GET | /models | Available AI models |
| POST | /generate | Text generation |
| POST | /embed | Embedding generation |
| POST | /documents | Document insertion and updates |
| POST | /search | Semantic vector search |

Application functionality was verified through direct
requests, interactive API documentation, automated unit
tests, and live integration tests.

## 6. Development Environment

The VS Code development container provides:

- Consistent Python runtime and dependencies.
- Automated development environment provisioning.
- Non-root development user.
- Mounted source code workspace.
- Uvicorn live reload.
- Pytest and coverage tools.
- Ruff linting and formatting.
- Python dependency security auditing.
- Connectivity to Qdrant and Ollama.

The development container was opened successfully in
VS Code and validated through terminal commands,
application health checks, and live reload testing.

## 7. Reproducibility

The project incorporates:

- Version-pinned container image tags.
- Version-pinned direct Python dependencies.
- Automated model provisioning.
- Persistent model and database volumes.
- Deterministic document identifiers.
- Idempotent database seed fixtures.
- Consistent inference settings.
- Shared development container configuration.
- Automated cross-platform validation.

The persistence of models and vector database records
was verified after stopping and recreating containers.

Strict bit-for-bit reproducibility is not guaranteed
because container tags, model tags, and transitive
dependencies are not fully immutable.

## 8. Automated Testing Results

| Metric | Result |
|---|---:|
| Unit tests | 137 passed |
| Live integration tests | 15 passed |
| Unique automated tests | 152 |
| Complete test suite | 152 passed |
| Application statements measured | 173 |
| Application statements missed | 0 |
| Application branches measured | 6 |
| Application branches missed | 0 |
| Statement coverage | 100% |
| Branch coverage | 100% |

The automated test suite validates configuration,
application endpoints, Ollama service behavior,
Qdrant service behavior, error handling, input
validation, and live infrastructure connectivity.

The measured coverage applies to the application
modules included in the coverage configuration.

Coverage does not guarantee the absence of defects.

## 9. Continuous Integration

A GitHub Actions workflow was implemented to validate
application quality and infrastructure functionality.

The workflow includes:

1. Ubuntu 24.04 quality and unit testing.
2. Windows Server 2025 quality and unit testing.
3. Independent Ubuntu 24.04 full-stack integration.

### Recorded Successful CI Results

| Test execution | Passed | Failed |
|---|---:|---:|
| Ubuntu unit tests | 137 | 0 |
| Windows unit tests | 137 | 0 |
| Linux integration tests | 15 | 0 |
| Linux complete suite | 152 | 0 |
| Total executions | 441 | 0 |

The 441 executions include repeated execution of the
same unique tests across different CI jobs.

Recorded successful workflow duration: 2 minutes
and 16 seconds.

Successful infrastructure validation commit:

`9abba3c`

All three jobs completed successfully during the
recorded validation run.

Machine-readable test results, coverage reports,
service logs, and infrastructure diagnostics were
preserved in the repository.

## 10. Cross-Platform Validation

| Platform | Validation | Result |
|---|---|---|
| Windows Docker Desktop with WSL2 | Complete AI stack | Passed |
| Windows Docker Desktop with WSL2 | VS Code devcontainer | Passed |
| Windows Server 2025 CI | Unit testing | Passed |
| Ubuntu 24.04 CI | Unit testing | Passed |
| Independent Ubuntu 24.04 CI | Complete AI stack | Passed |
| Independent Ubuntu 24.04 CI | Development configuration | Passed |
| NVIDIA GPU override | Structural validation | Passed |
| macOS native Ollama override | Structural validation | Passed |
| Physical NVIDIA CUDA | Hardware execution | Not tested |
| Physical Apple Metal | Hardware execution | Not tested |

The local Windows host and its WSL2 distribution share
the Docker Desktop engine and are not counted as
independent Docker runtime environments.

The independent Ubuntu GitHub Actions runner provides
the second runtime validation environment.

## 11. GPU Acceleration

### NVIDIA CUDA

An optional GPU Compose override was implemented to
request compatible NVIDIA GPU devices.

The GPU verification script executes:

```bash
docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
```

The following were verified:

- GPU Compose configuration validity.
- GPU device reservation configuration.
- Verification script syntax.
- Executable script permissions.
- CUDA container image manifest availability.

Physical CUDA execution was not performed because
compatible NVIDIA hardware was unavailable.

### Apple Metal

A separate macOS configuration was implemented to
connect containerized FastAPI and Qdrant services
with native Ollama running on the macOS host.

The configuration uses:

`http://host.docker.internal:11434`

The macOS guide explains native Ollama installation,
model provisioning, Metal acceleration, and
troubleshooting.

Physical macOS and Metal execution remain unverified
because compatible Apple hardware was unavailable.

## 12. Performance Observations

A local CPU-based inference request produced the
following recorded observations:

| Metric | Result |
|---|---|
| Generation model | qwen2.5:1.5b |
| Generated tokens | 49 |
| Total request duration | 12.98 seconds |
| Model loading duration | 10.72 seconds |
| Token evaluation duration | 1.65 seconds |
| Generation throughput | 29.61 tokens/second |
| Execution processor | CPU |

### Container Memory Observations

| Service | Observed memory |
|---|---|
| FastAPI | 89.41 MiB |
| Qdrant | 59.88 MiB |
| Ollama | 1.156 GiB |

These observations represent a specific local
workload and should not be interpreted as a
comprehensive performance benchmark.

## 13. Semantic Search Validation

The vector database was seeded with documents
describing Docker Compose, Kubernetes, and Terraform.

The following query was evaluated:

"Which tool automatically scales containers and
provides self-healing?"

| Rank | Document | Similarity score |
|---|---|---:|
| 1 | Kubernetes | 0.55217123 |
| 2 | Docker Compose | 0.37885776 |
| 3 | Terraform | 0.17410746 |

Kubernetes was correctly returned as the highest
ranked document for this example query.

The experiment demonstrates functional embedding
generation, vector storage, and semantic retrieval.

The similarity scores do not represent calibrated
probabilities or general retrieval accuracy.

## 14. Security and Code Quality

The project incorporates:

- Non-root application execution.
- Multi-stage Docker builds.
- Runtime and development dependency separation.
- Loopback-bound host service ports.
- Dedicated Docker networking.
- Application input validation.
- Environment configuration protection.
- Python dependency compatibility checks.
- Automated dependency vulnerability auditing.
- Ruff linting and formatting.

Recorded runtime, development, and installed Python
dependency audits reported no known vulnerabilities.

These findings are limited to the recorded audit
date and vulnerability database coverage.

A comprehensive container image and operating system
security assessment was not performed.

The application is intended for trusted local
development rather than public production deployment.

## 15. Technical Challenges and Resolutions

| Challenge | Resolution |
|---|---|
| Docker unavailable inside WSL2 | Enabled Docker Desktop WSL integration |
| Native Ollama port conflict | Assigned containerized Ollama host port 11435 |
| Development workspace permissions | Configured non-root workspace ownership |
| Python dependency advisories | Updated affected dependencies and repeated audits |
| Linux CI coverage permission failure | Redirected coverage files and test caches to writable temporary directories |
| Dedicated NVIDIA hardware unavailable | Implemented optional GPU configuration and documented hardware limitations |
| macOS hardware unavailable | Implemented native Ollama override and documented validation boundaries |
| Cross-platform line endings | Configured Git attributes and normalized evidence files |

The Linux CI permission remediation preserved non-root
execution while enabling successful coverage collection.

## 16. Final Consolidated Technical Audit

The final audit was conducted on December 29, 2026.

Validated repository commit:

`dffade9`

| Verification | Result |
|---|---|
| Default CPU Compose configuration | Exit code 0 |
| Development Compose configuration | Exit code 0 |
| NVIDIA GPU Compose configuration | Exit code 0 |
| macOS Compose configuration | Exit code 0 |
| Integrated FastAPI health | Healthy |
| Ollama connectivity | Passed |
| Qdrant connectivity | Passed |
| Generation model availability | Passed |
| Embedding model availability | Passed |
| GPU verification script permissions | 100755 |
| Local .env ignored | Passed |
| Local .env untracked | Passed |
| README relative file links | Passed |
| Git synchronization | Passed |
| Git whitespace validation | Exit code 0 |
| Git working tree | Clean |

### Integrated Health Response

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

### Repository Statistics at Audit Time

| Metric | Result |
|---|---:|
| Git commits | 15 |
| Tracked repository files | 104 |
| Supporting evidence files | 70 |
| Technical documentation files | 6 |
| Research report word count | 4606 |
| Contributor guide word count | 2119 |
| README word count | 3106 |

These statistics describe the repository immediately
before the final completion documentation was added.

## 17. Documentation and Deliverables

| Document | Location |
|---|---|
| Project README | [README.md](../README.md) |
| Project plan | [PLAN.md](../PLAN.md) |
| Research report | [research-report.md](research-report.md) |
| Contributor walkthrough | [contributor-guide.md](contributor-guide.md) |
| Hardware assessment | [hardware-specifications.md](hardware-specifications.md) |
| Testing report | [testing-report.md](testing-report.md) |
| Cross-platform validation | [cross-platform-validation.md](cross-platform-validation.md) |
| macOS integration guide | [macos-guide.md](macos-guide.md) |
| Final completion report | [completion-report.md](completion-report.md) |
| Supporting evidence | [Evidence directory](../evidence/) |

The documentation provides implementation details,
technical research, experimental results, setup
instructions, troubleshooting guidance, and
validation evidence.

## 18. Acceptance Criteria Assessment

| Original requirement | Assessment |
|---|---|
| Research VS Code devcontainers | Completed |
| Research Docker Compose AI stacks | Completed |
| Research NVIDIA Container Toolkit for Linux and WSL2 | Completed |
| Compare Apple Metal and Linux CUDA | Completed |
| Research reproducibility mechanisms | Completed |
| Working FastAPI, vector database, and Ollama stack | Validated |
| Single-command Docker Compose startup | Validated |
| Working development container | Validated |
| GPU verification one-liner | Implemented |
| Native macOS Ollama integration | Configuration validated |
| Testing on at least two operating environments | Validated |
| Markdown research report | Completed |
| Ten-minute contributor walkthrough | Completed |

The contributor walkthrough targets approximately
ten minutes of active setup time, excluding initial
downloads and image builds.

The duration has not been independently measured
with a new contributor.

Physical GPU execution remains a hardware-dependent
validation limitation.

## 19. Known Limitations and Future Improvements

The following limitations remain documented:

- Physical NVIDIA CUDA execution was not tested.
- Physical Apple Metal execution was not tested.
- Container and model tags are not fully immutable.
- Transitive Python dependencies are not fully
  locked with package hashes.
- Comprehensive container image security scanning
  was not performed.
- Jupyter integration was researched but not deployed.
- Complete retrieval-augmented generation orchestration
  is outside the implemented scope.
- Contributor onboarding duration has not been
  independently benchmarked.
- One non-blocking Starlette TestClient deprecation
  warning remains documented.

Potential future improvements include:

- Physical GPU benchmarking.
- Immutable image and model identity enforcement.
- Fully resolved dependency lockfiles.
- Container image vulnerability scanning.
- Software bills of materials.
- Infrastructure monitoring and observability.
- Concurrent inference benchmarking.
- Jupyter notebook integration.
- Retrieval-augmented generation workflows.
- Production authentication and authorization.

## 20. Repository and Submission

GitHub repository:

https://github.com/safwan-200/local-ai-dev-environment

GitHub Actions:

https://github.com/safwan-200/local-ai-dev-environment/actions

The repository contains the complete application,
infrastructure configuration, automated tests,
CI workflow, technical documentation, and supporting
validation evidence.

The repository is private and requires authorized
GitHub access.

## 21. Final Conclusion

The project successfully demonstrates a practical,
reproducible local AI development environment using
modern containerization and DevOps engineering
practices.

The core CPU-based implementation has been validated
on Windows and an independent Linux environment.

The project demonstrates local model inference,
embedding generation, semantic vector retrieval,
persistent storage, automated provisioning,
development container integration, and continuous
integration.

All 152 unique automated tests passed during the
recorded complete-suite validation, with 100%
measured application statement and branch coverage.

The consolidated technical audit confirmed healthy
service connectivity, valid Compose configurations,
correct script permissions, environment file
protection, and a clean repository.

The implemented deliverables are ready for
supervisor review, subject to the documented
hardware-dependent validation limitations.

## 22. Submission Status

**Core implementation:** Completed

**Automated testing:** Completed

**Cross-platform CPU validation:** Completed

**Technical documentation:** Completed

**Final technical audit:** Passed

**Physical GPU validation:** Hardware unavailable

**Supervisor review:** Pending

---

Prepared by Safwan Hussain

DevOps Intern

Springer Capital

December 29, 2026
