# Hardware and Software Specifications

## 1. Primary Development Environment

- Developer: Safwan Hussain
- Verification date: December 29, 2026
- Architecture: x86_64
- Inference strategy: CPU-first

## 2. Host Hardware

| Component | Specification |
|---|---|
| CPU | 12th Gen Intel Core i7-1255U |
| Physical cores | 10 |
| Logical processors | 12 |
| Total RAM | 16 GB |
| Memory configuration | 2 x 8 GB |
| Reported memory speed | 3200 |
| GPU | Intel Iris Xe Graphics |
| GPU driver | 32.0.101.5542 |
| NVIDIA GPU | Not detected |

## 3. Windows Software Environment

| Component | Version |
|---|---|
| Operating system | Windows 11 Home |
| OS version | 10.0.26300 |
| OS build | 26300 |
| PowerShell | 7.7.1 |
| Docker Desktop | 4.84.0 |
| Docker Desktop build | 234817 |
| Docker CLI | 29.6.2 |
| Docker Engine | 29.6.2 |
| Docker API | 1.55 |
| Docker Compose | 5.3.1 |
| containerd | 2.2.5 |
| runc | 1.3.6 |
| Docker init | 0.19.0 |
| Git | 2.55.0.windows.3 |
| Python | 3.12.10 |
| VS Code | 1.144.0 |
| Docker context | desktop-linux |

## 4. Ubuntu WSL2 Environment

| Component | Specification |
|---|---|
| Distribution | Ubuntu 26.04 LTS |
| Codename | Resolute Raccoon |
| WSL version | 2 |
| Kernel | 6.18.33.2-microsoft-standard-WSL2 |
| Architecture | x86_64 |
| Total visible memory | 7.6 GiB |
| Available memory at inspection | 6.6 GiB |
| Swap | 2.0 GiB |
| Docker CLI | 29.6.2 |
| Docker Engine | 29.6.2 |
| Docker Compose | 5.3.1 |
| Git | 2.53.0 |
| Python | 3.14.4 |

The application will use a pinned Python 3.12 container
runtime rather than relying on the host Python version.

## 5. Verification Methodology

### Windows PowerShell

```powershell
Get-CimInstance Win32_Processor |
Select-Object Name, NumberOfCores, NumberOfLogicalProcessors

Get-CimInstance Win32_PhysicalMemory |
Select-Object Capacity, Speed

Get-CimInstance Win32_VideoController |
Select-Object Name, DriverVersion

Get-CimInstance Win32_OperatingSystem |
Select-Object Caption, Version, BuildNumber

docker version
docker compose version
docker info
docker run --rm hello-world
git --version
python --version
code --version
wsl --list --verbose
nvidia-smi
```

### Linux / Ubuntu

```bash
cat /etc/os-release
uname -a
free -h
docker --version
docker compose version
docker info
docker run --rm hello-world
git --version
python3 --version
```

## 6. Environment Verification Results

| Test | Result |
|---|---|
| Windows Docker connectivity | Passed |
| Docker Hub image download | Passed |
| Windows hello-world execution | Passed |
| Ubuntu WSL2 startup | Passed |
| Ubuntu Docker integration | Passed |
| Ubuntu hello-world execution | Passed |
| Git repository initialization | Passed |
| GitHub remote push | Passed |
| NVIDIA GPU verification | Unavailable |
| Independent Linux stack validation | Pending |
| macOS stack validation | Not performed |

The hello-world image was successfully downloaded and
executed using Docker Desktop.

Observed image digest:

sha256:8c1bdbe92e92a6c632bd8ece95b3547a40c7607df1e44fd91f649a030a4abdd1

## 7. Troubleshooting Record

### Issue 1: Docker Engine unavailable

The Docker CLI could not connect to the
dockerDesktopLinuxEngine named pipe.

Root cause:
Docker Desktop was not running.

Resolution:
Started Docker Desktop and verified server connectivity.

Status: Resolved.

### Issue 2: Docker Desktop executable not found

The standard Program Files installation path did
not contain the Docker Desktop executable.

Root cause:
Docker Desktop was installed in a user-specific
application directory.

Resolution:
Located the executable using PowerShell and launched
Docker Desktop from the actual installation path.

Status: Resolved.

### Issue 3: Docker unavailable inside Ubuntu

Docker commands initially failed inside Ubuntu WSL2.

Resolution:
Enabled Ubuntu integration in Docker Desktop settings
and repeated the container execution test.

Status: Resolved.

### Issue 4: NVIDIA GPU unavailable

The nvidia-smi command was unavailable, and hardware
inspection identified Intel Iris Xe integrated graphics.

Resolution:
Adopt a CPU-first architecture with optional NVIDIA
GPU passthrough for compatible development machines.

Status: Documented hardware limitation.

## 8. Architecture Decisions

| Decision | Rationale |
|---|---|
| CPU-first inference | No detected NVIDIA GPU |
| Qwen2.5 1.5B | Lightweight initial generation model |
| all-minilm | Lightweight embedding model |
| Qdrant | Dedicated vector storage and retrieval |
| Python 3.12 container | Consistent application runtime |
| Optional GPU override | Avoid mandatory GPU dependencies |
| Persistent Docker volumes | Retain models and vector data |
| Optional JupyterLab | Reduce default resource consumption |

Model suitability will be validated through actual
application execution and resource measurements.

Exact container image versions and model digests
will be recorded during implementation.

## 9. Validation Limitations

Windows and Ubuntu WSL2 currently share the same
Docker Desktop Linux Engine.

Successful container execution from both environments
demonstrates CLI and WSL2 integration compatibility,
but does not establish independent two-OS validation.

A separate Linux host, VM, or suitable CI runner will
be used for independent Linux stack testing.

NVIDIA GPU execution has not been verified because
compatible hardware is not currently available.

Access to macOS hardware has not been confirmed.

No application performance benchmarks have been
performed at this stage.