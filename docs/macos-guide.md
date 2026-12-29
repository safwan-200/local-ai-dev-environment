
# macOS Native Ollama and Metal Integration

## 1. Overview

The Local AI Development Environment supports a native
Ollama execution path for macOS contributors.

FastAPI and Qdrant run inside Docker Desktop, while Ollama
runs directly on the macOS host.

On supported Apple Silicon systems, native Ollama can use
Metal GPU acceleration without NVIDIA CUDA or NVIDIA
Container Toolkit.

## 2. Prerequisites

- Supported macOS version
- Apple Silicon Mac recommended
- Docker Desktop with Docker Compose v2.24.4 or newer
- Git
- Native Ollama installation
- VS Code (optional)
- Internet connectivity for initial model downloads
- At least 8 GB RAM recommended; 16 GB preferred

## 3. Architecture

| Component | Execution environment |
|---|---|
| FastAPI | Docker container |
| Qdrant | Docker container |
| Ollama | Native macOS application |
| GPU acceleration | Apple Metal |
| Model storage | Native Ollama storage |
| Vector storage | Persistent Docker volume |

FastAPI communicates with native Ollama through:

    http://host.docker.internal:11434

Qdrant remains accessible through the internal Docker network.

## 4. Install Native Ollama

Download and install Ollama from:

https://ollama.com/download/mac

Alternatively, contributors using Homebrew can install it:

    brew install ollama

Start Ollama using the application or the following command:

    ollama serve

Do not start a second Ollama server if one is already running.

Verify availability:

    curl http://127.0.0.1:11434/api/version

## 5. Provision Required Models

In a separate terminal, download the required models:

    ollama pull qwen2.5:1.5b
    ollama pull all-minilm:latest

Verify model availability:

    ollama list

The generation model provides local text inference.
The embedding model produces 384-dimensional vectors.

Model tags can change upstream. Record model identifiers
when performing reproducibility tests.

## 6. Clone and Configure the Project

    git clone https://github.com/safwan-200/local-ai-dev-environment.git
    cd local-ai-dev-environment
    cp .env.example .env

Repository access is required while the repository is private.

The macOS Compose override replaces the default Ollama URL
with the native host endpoint.

## 7. Start the macOS Stack

Validate the configuration:

    docker compose -f compose.yaml -f compose.macos.yaml config --quiet

Start FastAPI and Qdrant:

    docker compose -f compose.yaml -f compose.macos.yaml up -d --build

Check container status:

    docker compose -f compose.yaml -f compose.macos.yaml ps

The containerized Ollama and model initialization services
are disabled by default in this configuration.

Use a fresh Compose deployment when switching execution modes,
or stop the previous stack before starting the macOS stack.

## 8. Verify Service Connectivity

Check the integrated health endpoint:

    curl http://127.0.0.1:8000/health

The expected response reports healthy Ollama and Qdrant
connections and availability of both required models.

Open the FastAPI Swagger interface:

http://127.0.0.1:8000/docs

Open the Qdrant dashboard:

http://127.0.0.1:6333/dashboard

## 9. Verify Metal Acceleration

Run a generation request:

    ollama run qwen2.5:1.5b "Explain Docker Compose briefly."

While the model is loaded, run:

    ollama ps

Inspect the PROCESSOR column to determine whether the model
is running on the GPU, CPU, or a combination of both.

GPU utilization can also be inspected using Activity Monitor.

Actual acceleration depends on hardware, model size,
available memory and Ollama configuration.

## 10. Metal vs CUDA

| Feature | Apple Metal | NVIDIA CUDA |
|---|---|---|
| Hardware | Supported Apple GPUs | NVIDIA GPUs |
| Typical platform | macOS | Linux and Windows WSL2 |
| Ollama execution | Native macOS | Native or containerized |
| NVIDIA Container Toolkit | Not required | Required for supported Linux GPU containers |
| Memory architecture | Unified memory on Apple Silicon | Typically dedicated GPU memory |

Standard Docker Desktop Linux containers on macOS do not
provide direct access to Apple Metal through NVIDIA-style
GPU passthrough.

Native Ollama is therefore the selected macOS execution path.

## 11. Troubleshooting

### Ollama connection failure

Verify that native Ollama is running:

    curl http://127.0.0.1:11434/api/tags

Inspect application logs:

    docker compose -f compose.yaml -f compose.macos.yaml logs api

Verify the effective Ollama URL:

    docker compose -f compose.yaml -f compose.macos.yaml exec api printenv OLLAMA_URL

If Docker cannot reach the native server, review Docker Desktop
host networking and Ollama's listening address.

Avoid exposing the Ollama API to untrusted networks.
Ollama's local API does not require authentication by default.

### Missing models

Run:

    ollama pull qwen2.5:1.5b
    ollama pull all-minilm:latest

### Insufficient memory

Close unnecessary applications and reduce concurrent inference
requests. Use smaller compatible models when necessary.

### Port conflicts

Check whether another application is using ports 8000, 6333,
6334 or 11434.

Update the relevant configuration if necessary.

## 12. Stop the Environment

    docker compose -f compose.yaml -f compose.macos.yaml down

This preserves Qdrant's persistent Docker volume.

Native Ollama and its downloaded models remain independent
of the Docker Compose lifecycle.

## 13. Validation Status

The macOS Compose configuration was validated on December 29,
2026, using Windows Docker Desktop.

Verified:

- Compose configuration syntax
- Native Ollama endpoint configuration
- FastAPI dependency override
- FastAPI and Qdrant service selection
- Containerized Ollama exclusion

Not verified:

- Native execution on physical macOS hardware
- Apple Metal GPU acceleration
- macOS inference performance
- End-to-end native Ollama connectivity on macOS

These tests require access to a compatible Mac.

Configuration validation must not be interpreted as successful
physical macOS or Metal runtime validation.

## 14. References

- https://docs.ollama.com/
- https://docs.ollama.com/gpu
- https://docs.docker.com/desktop/features/networking/
- https://docs.docker.com/reference/compose-file/merge/
- https://developer.apple.com/metal/
