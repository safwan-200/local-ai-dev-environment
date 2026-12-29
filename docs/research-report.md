
# Local AI Development Environments

## Devcontainers, Docker Compose, and GPU Passthrough

**Author:** Safwan Hussain\
**Role:** DevOps Intern\
**Organization:** Springer Capital\
**Date:** December 29, 2026\
**Project:** Local AI Development Environment\
**Version:** 1.0

---

## 1. Executive Summary

This research investigates the design and implementation
of reproducible local artificial intelligence development
environments using VS Code devcontainers, Docker Compose,
containerized inference services, vector databases, and
optional hardware acceleration.

A functional AI development stack was implemented using
FastAPI, Qdrant, and Ollama. The environment supports
local text generation, embedding generation, document
storage, and semantic vector search.

The implementation prioritizes reproducibility,
cross-platform compatibility, persistent storage,
developer productivity, automated testing, and secure
non-root application execution.

The complete stack was validated on Windows Docker
Desktop with WSL2 and an independent Ubuntu 24.04
GitHub Actions runner.

Key results include:

- 152 unique automated tests passed.
- 137 unit tests and 15 live integration tests.
- 100% measured application statement and branch coverage.
- 441 successful test executions across four CI reports.
- Successful independent Windows and Linux validation.
- Three successful GitHub Actions jobs.
- No known Python dependency vulnerabilities detected
  during the recorded security audits.
- Optional NVIDIA GPU passthrough configuration.
- Native macOS Ollama integration configuration.
- 70 supporting technical evidence files.

Physical NVIDIA CUDA and Apple Metal execution were not
tested because compatible hardware was unavailable.

## 2. Research Objectives

The objectives of this research are to:

1. Investigate VS Code devcontainers and their role in
   reproducible development environments.
2. Evaluate Docker Compose for multi-service AI stacks.
3. Understand NVIDIA Container Toolkit and GPU passthrough
   on Linux and Windows WSL2.
4. Compare NVIDIA CUDA with Apple Metal acceleration.
5. Establish reproducible dependency, model, and database
   initialization workflows.
6. Implement a working local AI development environment.
7. Validate the implementation across independent
   operating system environments.
8. Provide practical onboarding documentation for
   new contributors.

## 3. Background and Problem Statement

AI development environments frequently require multiple
software components, including Python libraries, model
inference engines, databases, system dependencies,
and hardware-specific acceleration libraries.

Installing these components directly on individual
developer machines can introduce inconsistencies in
dependency versions, configuration, operating system
behavior, and available hardware.

These inconsistencies contribute to the common
"works on my machine" problem.

Containerization addresses many of these challenges by
packaging application dependencies and runtime
configuration into reusable environments.

However, containerization alone does not guarantee
complete reproducibility. Model versions, persistent
data, external dependencies, hardware differences,
and initialization procedures must also be considered.

This project combines containerization, development
environment configuration, automated provisioning,
testing, and continuous integration to address these
challenges.

## 4. VS Code Development Containers

### 4.1 Overview

VS Code Dev Containers allow developers to use a
container as their development environment.

The development environment can define:

- Operating system and runtime dependencies.
- Programming language versions.
- Development tools.
- Editor extensions.
- Environment variables.
- Workspace mounts.
- Port forwarding.
- Container users.
- Supporting services.

The configuration is stored alongside application
source code, allowing contributors to share a
consistent development environment.

### 4.2 Development Container Architecture

The implemented development environment uses:

- A dedicated Dockerfile development stage.
- Python 3.12.10.
- VS Code Dev Containers.
- Docker Compose service integration.
- A bind-mounted source workspace.
- Non-root application user.
- Automated development dependency installation.
- Uvicorn application live reload.

The primary configuration files are:

    .devcontainer/devcontainer.json
    .devcontainer/compose.dev.yaml
    Dockerfile

The development Compose override extends the base
application service without duplicating the entire
AI infrastructure configuration.

### 4.3 Benefits

Development containers provide:

- Consistent developer tooling.
- Reduced manual environment configuration.
- Faster contributor onboarding.
- Isolation from host Python installations.
- Reusable development environments.
- Improved alignment between development and CI.
- Simplified access to supporting AI services.

### 4.4 Development Container Limitations

Development containers introduce additional resource
consumption and require a functioning container engine.

Bind-mounted filesystem behavior may differ between
Windows, Linux, and macOS.

Container user permissions must also be considered,
particularly when development tools write temporary
files into host-mounted workspaces.

These limitations were observed during independent
Linux CI validation and addressed through writable
temporary directories.

### 4.5 Implementation Validation

The development environment successfully demonstrated:

- VS Code attachment to the development container.
- Python and development tool availability.
- Non-root execution using UID and GID 10001.
- Workspace file access.
- Connectivity to Ollama and Qdrant.
- Integrated application health.
- Automatic Uvicorn application reload.

Supporting evidence is available in evidence files
25 through 29 and the independent Linux CI artifacts.

## 5. Docker Compose for AI Development Stacks

### 5.1 Overview

Docker Compose defines and manages multi-container
applications using declarative YAML configuration.

An AI development environment commonly requires
multiple cooperating services.

Docker Compose provides a mechanism for configuring:

- Application services.
- Container images.
- Service dependencies.
- Networking.
- Persistent volumes.
- Health checks.
- Environment variables.
- Optional hardware acceleration.

### 5.2 Implemented Services

| Service | Technology | Responsibility |
|---|---|---|
| API | FastAPI | Application interface |
| Vector database | Qdrant | Vector storage and similarity search |
| Inference engine | Ollama | Local model execution |
| Model initialization | Ollama CLI | Automated model provisioning |

The primary stack is defined in compose.yaml.

### 5.3 Architecture

    Developer / API Client
             |
             v
       FastAPI :8000
          /       \
         v         v
      Ollama      Qdrant
      :11434      :6333
         |           |
         v           v
    Model Volume  Vector Volume

The model initialization service provisions the
required models before the application starts.

The services communicate through a dedicated Docker
bridge network using internal service names.

Host-facing ports are bound to the loopback interface
to reduce unnecessary network exposure.

### 5.4 Service Configuration

| Component | Version |
|---|---|
| Python | 3.12.10 |
| Qdrant | 1.14.1 |
| Ollama | 0.9.6 |
| Generation model | qwen2.5:1.5b |
| Embedding model | all-minilm:latest |
| Embedding dimensions | 384 |

The host-facing Ollama port is 11435 by default in
this project to avoid conflicts with an existing
native Ollama installation.

Internal Ollama communication continues to use
port 11434.

### 5.5 Health Checks and Startup Dependencies

Service health checks reduce startup ordering problems.

The API waits for Qdrant and Ollama to become healthy
and for model initialization to complete successfully.

The application additionally exposes liveness and
integrated health endpoints.

This separates basic process availability from
the availability of required AI dependencies.

### 5.6 Persistent Storage

The implementation uses named Docker volumes for:

- Ollama model storage.
- Qdrant vector database storage.

Named volumes preserve application data when containers
are stopped, removed, or recreated.

Persistence was verified by stopping and restarting
the Compose environment without deleting its volumes.

The models and stored documents remained available
after the restart.

Removing volumes using docker compose down -v is
destructive and should only be performed when a
complete environment reset is intended.

### 5.7 Optional Jupyter Integration

Jupyter provides an interactive notebook environment
for data exploration, model experimentation, and
AI workflow development.

A future Compose extension could introduce a dedicated
Jupyter service connected to the existing AI network.

Potential uses include:

- Calling the FastAPI application from notebooks.
- Experimenting with embedding generation.
- Visualizing vector search results.
- Comparing model responses.
- Performing exploratory data analysis.

Jupyter is discussed as an optional extension and was
not deployed or validated in the implemented stack.

Any future Jupyter service should use authentication,
restricted network exposure, and version-pinned images.

## 6. Application and AI Service Integration

### 6.1 FastAPI Application

FastAPI provides the HTTP interface for interacting
with the local AI infrastructure.

Implemented endpoints include:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application information |
| GET | /health/live | Process liveness |
| GET | /health | Integrated service health |
| GET | /models | Model availability |
| POST | /generate | Text generation |
| POST | /embed | Embedding generation |
| POST | /documents | Document insertion |
| POST | /search | Semantic vector search |

The application validates request data and handles
upstream service failures.

Interactive API documentation is available through
the automatically generated OpenAPI interface.

### 6.2 Ollama Inference

Ollama provides local model execution through an
HTTP API.

The implementation uses separate models for text
generation and embedding generation.

The generation model is qwen2.5:1.5b.

The embedding model is all-minilm:latest.

The relatively small model sizes were selected to
support CPU-based development on modest hardware.

### 6.3 Qdrant Vector Database

Qdrant stores document embeddings and associated
metadata.

The implemented collection uses 384-dimensional
vectors and cosine similarity.

Document identifiers are transformed into deterministic
UUIDs to support repeatable insertion.

The application validates existing collection
configuration before performing vector operations.

### 6.4 Semantic Search Workflow

The semantic search workflow consists of:

1. Accepting a natural-language search query.
2. Generating an embedding through Ollama.
3. Sending the embedding to Qdrant.
4. Comparing it with stored document vectors.
5. Returning ranked results and associated metadata.

This demonstrates retrieval functionality commonly
used in retrieval-augmented generation systems.

The implemented application provides retrieval and
generation endpoints independently. It does not
implement a complete retrieval-augmented generation
orchestration pipeline.

## 7. NVIDIA GPU Passthrough

### 7.1 GPU Acceleration Background

AI inference involves computational operations that
can benefit from parallel execution.

Compatible GPUs can accelerate supported model
operations compared with CPU-only execution.

Actual performance depends on:

- GPU architecture.
- Available video memory.
- Model size.
- Model quantization.
- Runtime compatibility.
- Driver versions.
- CPU and system memory.
- Workload characteristics.

GPU acceleration should not be assumed to provide
identical improvements for every workload.

### 7.2 NVIDIA CUDA

CUDA is NVIDIA's parallel computing platform and
programming model.

Compatible NVIDIA GPUs can execute CUDA workloads
using supported drivers and runtime libraries.

Containerized CUDA applications require access to
the underlying GPU devices and compatible host
driver functionality.

### 7.3 NVIDIA Container Toolkit

NVIDIA Container Toolkit enables supported container
engines to expose NVIDIA GPU resources to containers.

On native Linux, a typical installation requires:

1. Compatible NVIDIA GPU hardware.
2. A supported NVIDIA host driver.
3. Docker Engine.
4. NVIDIA Container Toolkit.
5. Container runtime configuration.
6. GPU accessibility verification.

After installing the toolkit using NVIDIA's official
distribution-specific instructions, a typical
Docker runtime configuration command is:

    sudo nvidia-ctk runtime configure --runtime=docker

The Docker service is then restarted:

    sudo systemctl restart docker

These commands are intended for supported native
Linux installations and should not be applied
indiscriminately to Docker Desktop environments.

### 7.4 GPU Passthrough on Windows WSL2

Windows GPU acceleration through WSL2 requires:

- Compatible NVIDIA GPU hardware.
- A supported Windows NVIDIA driver with WSL support.
- WSL2.
- A compatible Docker environment.
- A CUDA-compatible container workload.

Docker Desktop provides GPU support through its
WSL2 backend on supported Windows systems.

The Windows host driver provides the necessary
GPU integration with WSL2.

A separate Linux NVIDIA display driver should not
be installed inside WSL2 merely to enable CUDA.

Docker Desktop-managed GPU support and a separately
installed Docker Engine inside WSL2 have different
configuration requirements.

### 7.5 Implemented GPU Configuration

The project provides an optional Compose override:

    compose.gpu.yaml

The override requests NVIDIA GPU resources for
the Ollama service.

GPU-enabled startup is performed using:

    docker compose -f compose.yaml -f compose.gpu.yaml up -d --build

The base Compose configuration remains CPU-compatible.

This design prevents GPU requirements from blocking
contributors who do not have NVIDIA hardware.

### 7.6 GPU Verification Script

The project provides:

    scripts/verify-gpu.sh

The GPU verification command is:

    docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi

This command checks whether a CUDA container can
access NVIDIA GPU information.

A successful nvidia-smi result confirms GPU
visibility but does not independently prove that
Ollama is accelerating a particular model workload.

Actual model execution should also be inspected
using Ollama runtime information.

### 7.7 GPU Validation Results

The following checks were completed:

- Host GPU detection.
- Docker runtime inspection.
- GPU Compose configuration validation.
- GPU device reservation verification.
- GPU verification script syntax validation.
- CUDA container image manifest verification.
- CPU fallback validation.

The development host contains Intel Iris Xe graphics
rather than a compatible NVIDIA GPU.

Physical CUDA execution was therefore not performed.

The GPU configuration is validated structurally,
but actual hardware acceleration remains unverified.

## 8. macOS Metal versus Linux CUDA

### 8.1 Apple Metal

Metal is Apple's graphics and compute API.

Supported AI runtimes can use Metal to accelerate
model execution on compatible Apple hardware.

Apple Silicon systems use a unified memory architecture,
allowing supported workloads to access memory shared
between CPU and GPU resources.

Available memory and model requirements remain
important constraints.

### 8.2 Docker Desktop on macOS

Docker Desktop runs Linux containers inside a Linux
virtual machine on macOS.

A standard Linux Docker container cannot directly
use the macOS Metal API as though it were running
natively on the Apple host.

For this reason, the project uses a native Ollama
installation on macOS when Metal acceleration is desired.

### 8.3 Native macOS Ollama Architecture

    FastAPI Container
           |
           | host.docker.internal:11434
           v
    Native macOS Ollama
           |
           v
       Apple Metal

Qdrant continues to run as a Docker container.

The macOS Compose override disables the default
containerized Ollama and model initialization services.

The FastAPI application connects to the native
host Ollama installation.

The contributor must start native Ollama and
provision the required models before launching
the macOS Compose configuration.

### 8.4 Platform Comparison

| Feature | Linux CUDA | Windows WSL2 CUDA | macOS Metal |
|---|---|---|---|
| Hardware | NVIDIA GPU | NVIDIA GPU | Supported Apple hardware |
| Compute API | CUDA | CUDA | Metal |
| Inference location | Container | Container | Native host |
| NVIDIA Toolkit | Native Linux setup | Depends on Docker setup | Not required |
| Base CPU mode | Supported | Supported | Supported |
| Physical GPU test | Not performed | Not performed | Not performed |

### 8.5 macOS Configuration Validation

The project provides:

    compose.macos.yaml
    docs/macos-guide.md

The macOS Compose override was successfully validated
using Docker Compose configuration inspection.

The resulting configuration enables FastAPI and
Qdrant while directing inference requests to native
host Ollama.

Physical macOS execution and Metal acceleration
were not tested.

No comparative CUDA-versus-Metal performance claims
are made because equivalent hardware benchmarks
were not available.

## 9. Reproducibility Strategy

### 9.1 Version-Pinned Container Images

The project uses explicit container image versions
rather than unrestricted latest image tags.

Examples include:

    python:3.12.10-slim-bookworm
    qdrant/qdrant:v1.14.1
    ollama/ollama:0.9.6

Version pinning reduces unexpected changes between
development environments.

However, image tags can potentially be reassigned.

Digest pinning would provide stronger image
identity guarantees and is recommended for future
production-oriented hardening.

### 9.2 Python Dependency Management

Runtime and development dependencies are separated into:

    requirements.txt
    requirements-dev.txt

Direct dependencies are version-pinned.

Dependency compatibility is validated using pip check.

Security audits are performed using pip-audit.

A fully resolved dependency lockfile with package
hashes would provide stronger reproducibility for
transitive dependencies.

### 9.3 Automated Model Provisioning

The model initialization service automatically
downloads the configured generation and embedding
models.

This reduces manual contributor setup requirements.

Model storage persists through a named Docker volume.

The recorded model identifiers are:

| Model | Observed identifier |
|---|---|
| qwen2.5:1.5b | 65ec06548149 |
| all-minilm:latest | 1b226e2802db |

Model tags may change over time, particularly
the latest tag.

The observed identifiers provide evidence of the
models used during validation but do not enforce
immutable model provisioning.

Future improvements should include model digest
verification or another immutable model versioning
strategy supported by the inference runtime.

### 9.4 Deterministic Inference Settings

The application defines consistent inference
configuration, including:

- Temperature: 0.0.
- Seed: 42.
- Maximum generated tokens: 256.
- Embedding dimensions: 384.

These settings improve experimental consistency.

They do not guarantee bit-for-bit identical model
outputs across different hardware, runtime versions,
or numerical implementations.

### 9.5 Reproducible Seed Fixtures

The project includes a database seeding script:

    scripts/seed_data.py

The seed fixtures contain predefined documents
covering Docker Compose, Kubernetes, and Terraform.

Deterministic document identifiers support
repeatable insertion.

Seed idempotency was verified by executing the
initialization workflow multiple times without
creating duplicate fixture records.

### 9.6 Configuration Management

The project includes:

    .env.example

Contributors can create a local .env file from
the example configuration.

The actual .env file is excluded from Git.

This separates environment-specific settings from
version-controlled application code.

### 9.7 Reproducibility Limitations

The current implementation provides practical
development reproducibility rather than strict
bit-for-bit reproducible builds.

Remaining limitations include:

- Mutable container image tags.
- Mutable model tags.
- Transitive dependency resolution.
- Hardware-specific numerical differences.
- External registry availability.
- Operating system and container runtime differences.

These limitations should be considered when
extending the project into production environments.

## 10. Security and Isolation

### 10.1 Non-Root Application Execution

The application container uses a dedicated
non-root user with UID and GID 10001.

This reduces unnecessary application privileges.

Both runtime and development environments preserve
non-root execution.

### 10.2 Multi-Stage Dockerfile

The Dockerfile separates common dependencies,
development tooling, and runtime application
requirements.

The runtime image excludes development-only tools
installed by the development stage.

This reduces unnecessary runtime dependencies
and image size.

### 10.3 Network Exposure

Host-facing application and AI service ports are
bound to the loopback interface.

Internal service communication occurs through
the dedicated Docker network.

The project is designed for trusted local development,
not direct exposure to untrusted public networks.

Production deployment would require additional
authentication, authorization, TLS, rate limiting,
monitoring, and network security controls.

### 10.4 Dependency Security Audits

Recorded Python dependency audits reported:

- Runtime requirements: no known vulnerabilities.
- Development requirements: no known vulnerabilities.
- Installed environment: no known vulnerabilities.
- Dependency compatibility: no broken requirements.

These results reflect the recorded audit date and
available vulnerability database information.

They do not guarantee that the complete container
images or underlying infrastructure are free
from security vulnerabilities.

### 10.5 Linux CI Permission Remediation

An independent Linux CI execution encountered
filesystem permission errors while generating
pytest cache and coverage database files.

The bind-mounted workspace was not writable by
the non-root application user.

The development Compose configuration was updated
to use:

    COVERAGE_FILE: /tmp/.coverage
    PYTEST_ADDOPTS: "-o cache_dir=/tmp/pytest-cache"

The remediation resolved the issue without
running the application as root or introducing
unrestricted filesystem permissions.

The corrected CI workflow completed successfully.

## 11. Experimental Results

### 11.1 Local CPU Inference Benchmark

A direct Ollama generation request was executed
using the qwen2.5:1.5b model.

The prompt requested a short explanation of
Docker Compose.

| Metric | Observed result |
|---|---|
| Generated tokens | 49 |
| Total request duration | 12.98 seconds |
| Model loading duration | 10.72 seconds |
| Token evaluation duration | 1.65 seconds |
| Token generation throughput | 29.61 tokens/second |
| Execution processor | CPU |

The token generation throughput excludes model
loading and other request overhead.

These measurements represent a single observed
local workload and should not be interpreted as
a comprehensive performance benchmark.

### 11.2 Resource Utilization

The following container memory usage was observed
after inference execution:

| Service | Observed memory |
|---|---|
| FastAPI | 89.41 MiB |
| Qdrant | 59.88 MiB |
| Ollama | 1.156 GiB |

The measurements are point-in-time observations
and may change with model loading, request volume,
and workload characteristics.

### 11.3 Embedding Validation

The embedding model successfully generated
384-dimensional vectors.

Embedding reproducibility was validated through
automated live integration tests.

### 11.4 Semantic Search Results

The vector database was seeded with documents
describing Docker Compose, Kubernetes, and Terraform.

The search query asked which tool automatically
scales containers and provides self-healing.

| Rank | Document | Similarity score |
|---|---|---|
| 1 | Kubernetes | 0.55217123 |
| 2 | Docker Compose | 0.37885776 |
| 3 | Terraform | 0.17410746 |

Kubernetes was correctly returned as the highest
ranked document for the recorded query.

These similarity scores are not calibrated
probabilities or general accuracy measurements.

### 11.5 Persistence and Idempotency

The following scenarios were successfully validated:

- Model availability after container recreation.
- Vector database persistence after restart.
- Semantic search after restart.
- Repeatable fixture initialization.
- Deterministic document identifiers.
- Integration test cleanup.
- Preservation of seeded database records.

## 12. Automated Testing Methodology

### 12.1 Unit Testing

The unit testing suite isolates application components
from external AI services.

Coverage includes:

- Application configuration.
- Environment variable handling.
- Input validation.
- Ollama service communication.
- Qdrant service operations.
- FastAPI endpoint behavior.
- Error handling.
- Connection cleanup.

A total of 137 unit tests passed.

### 12.2 Live Integration Testing

The integration suite executes actual requests
against the running AI infrastructure.

The suite validates:

- Application availability.
- Integrated service health.
- Model availability.
- Real text generation.
- Embedding generation.
- Embedding reproducibility.
- Document insertion.
- Document insertion idempotency.
- Semantic search.
- Invalid request handling.
- OpenAPI schema availability.

All 15 live integration tests passed.

### 12.3 Application Coverage

| Module | Statements | Missed | Coverage |
|---|---|---|---|
| app/config.py | 21 | 0 | 100% |
| app/main.py | 96 | 0 | 100% |
| app/services.py | 56 | 0 | 100% |
| Total | 173 | 0 | 100% |

All six measured branches were covered.

The measured coverage threshold is enforced in CI.

High coverage improves confidence in tested behavior
but does not guarantee the absence of software defects.

## 13. Cross-Platform Validation

### 13.1 Windows Development Environment

The primary implementation was developed and
validated using Windows Docker Desktop with WSL2.

The environment successfully supported:

- Docker Compose deployment.
- CPU-based inference.
- Vector database operations.
- Persistent storage.
- VS Code devcontainer development.
- Automated testing.
- Security auditing.

Windows and its local WSL2 distribution share the
same Docker Desktop engine and are not counted
as two independent runtime environments.

### 13.2 Independent Ubuntu Environment

An Ubuntu 24.04 GitHub Actions runner independently
validated the complete containerized AI stack.

| Specification | Value |
|---|---|
| Architecture | AMD64 |
| Logical CPUs | 2 |
| RAM | 7.7 GiB |
| Swap | 3.0 GiB |
| Docker Engine | 28.0.4 |
| Docker Compose | 2.38.2 |
| Python | 3.12.10 |
| Inference mode | CPU |

Both runtime and development deployments returned
healthy integrated service status.

### 13.3 CI Results

The successful CI workflow is associated with
commit 9abba3c.

| Test suite | Passed | Failed |
|---|---|---|
| Ubuntu unit tests | 137 | 0 |
| Windows unit tests | 137 | 0 |
| Linux integration tests | 15 | 0 |
| Linux complete suite | 152 | 0 |
| Total executions | 441 | 0 |

The 441 executions include repeated execution
of the same 152 unique test cases.

The complete Linux suite finished in 13.31 seconds.

The successful GitHub Actions workflow finished
in 2 minutes and 16 seconds.

Detailed evidence is preserved in:

    docs/cross-platform-validation.md
    docs/testing-report.md
    evidence/ci/

## 14. Technical Challenges and Resolutions

| Challenge | Resolution |
|---|---|
| Existing native Ollama port conflict | Host port changed to 11435 |
| Initial WSL Docker availability | Docker Desktop WSL integration enabled |
| Development workspace permissions | Non-root workspace ownership configured |
| Python dependency advisories | Dependencies upgraded and audited |
| Linux CI coverage database permissions | Temporary files redirected to /tmp |
| NVIDIA hardware unavailable | CPU default and optional GPU override |
| macOS hardware unavailable | Native Ollama configuration documented |
| Evidence trailing whitespace | Text formatting normalized |

These challenges demonstrate the importance of
validating infrastructure behavior in addition
to application functionality.

## 15. Recommended Contributor Workflow

A new contributor should:

1. Install Git, Docker, and VS Code.
2. Install the VS Code Dev Containers extension.
3. Clone the project repository.
4. Create .env from .env.example.
5. Validate the Docker Compose configuration.
6. Start the AI stack.
7. Wait for model provisioning.
8. Verify integrated application health.
9. Open the project using the development container.
10. Run automated tests and inspect the API.

The dedicated contributor guide provides a
targeted ten-minute onboarding walkthrough.

Initial image and model downloads may extend
the onboarding duration depending on network
speed and available system resources.

## 16. Limitations and Future Improvements

### 16.1 Hardware Validation

Physical NVIDIA CUDA and Apple Metal execution
remain unverified.

Future validation should use compatible NVIDIA
and Apple hardware to measure actual acceleration,
memory utilization, and model throughput.

### 16.2 Stronger Reproducibility

Recommended improvements include:

- Immutable container image digests.
- Model identity verification.
- Fully resolved dependency lockfiles.
- Dependency package hashes.
- Automated reproducibility checks.

### 16.3 Additional Security Controls

Future production-oriented improvements include:

- Container image vulnerability scanning.
- Software bills of materials.
- Secret management.
- API authentication and authorization.
- TLS termination.
- Rate limiting.
- Network segmentation.
- Automated dependency update monitoring.

### 16.4 Observability

Future extensions could introduce:

- Prometheus metrics.
- Grafana dashboards.
- Structured application logs.
- Distributed tracing.
- Model latency monitoring.
- Resource utilization alerts.

### 16.5 AI Workflow Extensions

Potential AI extensions include:

- Complete retrieval-augmented generation pipelines.
- Jupyter notebook integration.
- Additional embedding models.
- Larger generation models.
- GPU performance comparison.
- Concurrent inference benchmarking.

### 16.6 Dependency Maintenance

A non-blocking Starlette TestClient deprecation
warning was observed regarding httpx compatibility.

Future maintenance should evaluate the recommended
httpx2 migration in an isolated environment before
changing the validated dependency configuration.

## 17. Acceptance Criteria

| Requirement | Validation status |
|---|---|
| Research into VS Code devcontainers | Documented |
| Docker Compose AI stack research | Documented |
| NVIDIA Container Toolkit research | Documented |
| Linux and WSL2 GPU passthrough | Documented |
| macOS Metal versus Linux CUDA | Documented |
| Reproducibility strategy | Implemented and documented |
| Working FastAPI, Qdrant, Ollama stack | Validated |
| Single Compose startup workflow | Validated |
| Working VS Code devcontainer | Validated |
| GPU verification script | Implemented |
| Native macOS Ollama configuration | Configuration validated |
| Two independent host platforms | Validated |
| Physical NVIDIA GPU execution | Hardware-limited |
| Physical Apple Metal execution | Hardware-limited |
| Ten-minute contributor walkthrough | Separate deliverable |

## 18. Conclusion

This project demonstrates that a reproducible local
AI development environment can be implemented using
Docker Compose, VS Code devcontainers, FastAPI,
Qdrant, and Ollama.

The implementation supports local text generation,
embedding generation, semantic vector search,
persistent storage, automated model provisioning,
and repeatable development workflows.

Successful Windows and independent Linux validation
demonstrates practical cross-platform compatibility.

The automated test suite achieved 100% measured
application statement and branch coverage, and the
corrected continuous integration workflow completed
successfully.

The CPU-compatible default configuration enables
development without dedicated GPU hardware.

Optional NVIDIA GPU and native macOS Ollama
configurations provide documented paths toward
hardware-accelerated inference.

Physical GPU validation remains an explicit
limitation rather than an assumed capability.

Overall, the project establishes a functional,
tested, and extensible foundation for local AI
development and future infrastructure improvements.

## 19. Technical References

The following official documentation provides
technical background and implementation guidance.

1. VS Code Dev Containers
   https://code.visualstudio.com/docs/devcontainers/containers

2. Development Container Specification
   https://containers.dev/

3. Docker Compose Documentation
   https://docs.docker.com/compose/

4. Docker Compose Startup Order
   https://docs.docker.com/compose/how-tos/startup-order/

5. Docker Volumes
   https://docs.docker.com/engine/storage/volumes/

6. Docker Multi-Stage Builds
   https://docs.docker.com/build/building/multi-stage/

7. NVIDIA Container Toolkit
   https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/

8. NVIDIA CUDA on WSL
   https://docs.nvidia.com/cuda/wsl-user-guide/index.html

9. Docker Desktop GPU Support
   https://docs.docker.com/desktop/features/gpu/

10. Apple Metal
    https://developer.apple.com/metal/

11. Ollama Documentation
    https://docs.ollama.com/

12. Qdrant Documentation
    https://qdrant.tech/documentation/

13. FastAPI Documentation
    https://fastapi.tiangolo.com/

14. Jupyter Documentation
    https://docs.jupyter.org/

15. GitHub Actions Documentation
    https://docs.github.com/en/actions

16. pytest Documentation
    https://docs.pytest.org/

17. Coverage.py Documentation
    https://coverage.readthedocs.io/

18. pip-audit
    https://github.com/pypa/pip-audit

## 20. Project Evidence

The repository includes implementation source code,
configuration files, automated tests, screenshots,
benchmark results, security audit results, and
independent CI validation artifacts.

Primary supporting documents:

- PLAN.md
- docs/hardware-specifications.md
- docs/macos-guide.md
- docs/testing-report.md
- docs/cross-platform-validation.md

Repository:

https://github.com/safwan-200/local-ai-dev-environment

The repository contains 70 supporting evidence
files as of commit 7f7075c.
