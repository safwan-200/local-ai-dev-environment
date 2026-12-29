
# Cross-Platform Validation Report

## 1. Executive Summary

The Local AI Development Environment was successfully
implemented and validated on Windows Docker Desktop with WSL2
and an independent Ubuntu 24.04 GitHub Actions runner.

The validation confirms that the containerized FastAPI,
Qdrant, and Ollama stack can operate consistently across
independent host environments.

Validation date: December 29, 2026.

## 2. Validation Objectives

- Verify cross-platform application compatibility.
- Validate reproducible Docker Compose deployments.
- Confirm runtime and development container functionality.
- Execute automated unit and live integration tests.
- Measure statement and branch coverage.
- Validate actual AI inference and semantic vector search.
- Preserve non-root container execution.
- Collect reproducible technical evidence.

## 3. Platform One: Windows Docker Desktop

The primary development environment uses Windows with
Docker Desktop and its WSL2 Linux backend.

Validated functionality includes:

- Docker Compose deployment.
- FastAPI application endpoints.
- Ollama generation and embedding models.
- Qdrant vector database operations.
- Persistent model and database storage.
- Reproducible database seed fixtures.
- VS Code devcontainer integration.
- Live application reloading.
- Non-root container execution.
- Automated unit and integration testing.
- Python dependency security audits.

Windows and its local WSL2 distribution share the Docker
Desktop engine and are not counted as independent runtime
environments.

## 4. Platform Two: Independent Ubuntu Runner

An independent GitHub Actions runner was used to validate
the complete AI stack on Ubuntu 24.04.

| Specification | Value |
|---|---|
| Operating system | Ubuntu 24.04 |
| Architecture | AMD64 |
| Logical CPUs | 2 |
| Virtualization | AMD-V |
| Hypervisor | Microsoft |
| RAM | 7.7 GiB |
| Available memory at measurement | 6.9 GiB |
| Swap | 3.0 GiB |
| Docker Engine | 28.0.4 |
| Docker Compose | 2.38.2 |
| Python | 3.12.10 |
| pytest | 9.0.3 |
| Inference mode | CPU |

The runner independently built the application images,
downloaded the required AI models, initialized the
services, and executed the automated test suites.

## 5. GitHub Actions Pipeline

The CI workflow is defined in:

.github/workflows/ci.yml

The workflow contains three jobs:

1. Quality and unit tests on Ubuntu 24.04.
2. Quality and unit tests on Windows Server 2025.
3. Independent Linux integration testing.

The pipeline validates dependency compatibility,
code quality, automated tests, coverage, and Python
dependency security.

The independent Linux job additionally validates
Docker Compose configurations, runtime deployment,
development deployment, model provisioning, live
integration tests, and infrastructure diagnostics.

## 6. Successful Workflow Execution

| Metric | Result |
|---|---|
| Workflow run | Local AI Environment CI #2 |
| Commit | 9abba3c |
| Branch | main |
| Workflow status | Success |
| Successful jobs | 3 of 3 |
| Total duration | 2 minutes 16 seconds |
| Linux integration duration | 2 minutes 12 seconds |
| Uploaded artifacts | 3 |

## 7. Automated Test Results

| Test suite | Passed | Failures | Errors |
|---|---:|---:|---:|
| Ubuntu unit tests | 137 | 0 | 0 |
| Windows unit tests | 137 | 0 | 0 |
| Linux live integration | 15 | 0 | 0 |
| Linux complete suite | 152 | 0 | 0 |
| Total executions | 441 | 0 | 0 |

The project contains 152 unique automated test cases.

The total of 441 executions includes repeated execution
of the same test cases across different CI jobs.

The Linux live integration suite completed in 8.49 seconds.

The complete Linux test suite completed in 13.31 seconds.

Execution times are specific to the recorded runner
and should not be interpreted as guaranteed performance.

## 8. Application Coverage

| Module | Statements | Missed | Coverage |
|---|---:|---:|---:|
| app/__init__.py | 0 | 0 | 100% |
| app/config.py | 21 | 0 | 100% |
| app/main.py | 96 | 0 | 100% |
| app/services.py | 56 | 0 | 100% |
| Total | 173 | 0 | 100% |

All six measured branches were covered.

The CI pipeline successfully enforced its configured
100% application coverage threshold.

Coverage metrics do not guarantee the absence of defects
or exhaustive testing of every runtime condition.

## 9. Live Integration Validation

The following integration scenarios passed:

- Application root endpoint.
- Application liveness.
- Integrated service health.
- Ollama model availability.
- Actual AI text generation.
- Embedding generation.
- Embedding reproducibility.
- Document insertion.
- Document insertion idempotency.
- Semantic vector search.
- Invalid generation request handling.
- Invalid embedding request handling.
- Invalid document request handling.
- Invalid search request handling.
- OpenAPI schema availability.

All 15 live integration tests passed.

## 10. Runtime and Development Health

Both the runtime and development Compose deployments
returned healthy application status.

The integrated health endpoint confirmed availability
of Ollama, Qdrant, the generation model, and the
embedding model.

## 11. CI Filesystem Permission Remediation

The initial Linux CI execution successfully ran all
application tests but encountered a coverage reporting
failure.

The non-root application user could not write temporary
pytest and coverage files into the bind-mounted
GitHub Actions workspace.

The coverage database failed with SQLITE_CANTOPEN.

The development Compose configuration was updated with:

    COVERAGE_FILE: /tmp/.coverage
    PYTEST_ADDOPTS: "-o cache_dir=/tmp/pytest-cache"

This redirects temporary testing files to writable
container directories.

The remediation preserved:

- Non-root application execution.
- UID and GID 10001.
- Existing workspace ownership.
- Persistent model and database storage.
- Application functionality.

No unrestricted filesystem permissions or elevated
container privileges were introduced.

The corrected workflow completed successfully.

## 12. Security Validation

The recorded Python dependency audits reported no known
vulnerabilities in the runtime requirements, development
requirements, or installed Python environment.

Dependency compatibility checks reported no broken
requirements.

These results are specific to the recorded audit date
and vulnerability databases.

They do not constitute a comprehensive operating system,
CPU, hypervisor, or container image security assessment.

## 13. Known Maintenance Items

Starlette TestClient emits a non-blocking deprecation
warning concerning its use of httpx instead of httpx2.

The existing dependency is retained to preserve the
validated application configuration.

Future maintenance should evaluate httpx2 compatibility
in an isolated development environment.

The warning does not cause test failures.

## 14. GPU and macOS Validation Limitations

The optional NVIDIA GPU Compose configuration passed
configuration validation.

The NVIDIA CUDA verification image was confirmed to
be available for Linux AMD64 and ARM64.

The macOS native Ollama configuration also passed
Docker Compose configuration validation.

Physical NVIDIA CUDA execution and Apple Metal
acceleration were not tested because compatible
hardware was unavailable.

These configurations must not be described as physically
validated GPU deployments.

## 15. Supporting Evidence

Primary evidence includes:

- evidence/52-ci-permission-remediation.txt
- evidence/53-github-actions-success.png
- evidence/ci/linux/linux-runner.txt
- evidence/ci/linux/integration-tests.txt
- evidence/ci/linux/complete-test-suite.txt
- evidence/ci/linux/runtime-health.json
- evidence/ci/linux/development-health.json
- evidence/ci/linux/integration-results.xml
- evidence/ci/linux/complete-results.xml
- evidence/ci/linux/coverage.xml
- evidence/ci/ubuntu-unit/
- evidence/ci/windows-unit/

## 16. Conclusion

The project successfully demonstrated application
compatibility and complete AI stack execution across
Windows Docker Desktop and an independent Ubuntu
Linux environment.

All automated tests passed, measured application
coverage reached 100%, and the cross-platform CI
pipeline completed successfully.

The independent runtime validation addresses the
requirement to test the environment on at least two
host operating system platforms.

Physical GPU acceleration remains a documented
hardware-dependent validation limitation.
