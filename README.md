# DevOps Assessment Submission

## Overview

This repository contains solutions for the assigned DevOps assessment tasks.

The work is organized into separate folders for each problem statement to keep the repository structured and easy to review.

Repository structure:

```text
DevOps-Assignment/
├── PS1-Wisecow/
├── PS2-Automation/
└── PS3-KubeArmor/
```

---

# Problem Statement 1 — Wisecow Containerization and Kubernetes Deployment

Folder:

```text
PS1-Wisecow/
```

## Objective

The goal of this task was to containerize the Wisecow application and deploy it to a Kubernetes environment with automated deployment support and secure communication.

## Solution Summary

This implementation includes:

- Docker-based containerization
- Kubernetes deployment manifests
- Kubernetes service exposure
- NGINX Ingress configuration
- TLS-enabled communication
- CI/CD pipeline using GitHub Actions

## Files and Purpose

| File / Folder | Description |
|---|---|
| `Dockerfile` | Builds the Wisecow container image |
| `wisecow.sh` | Application startup script |
| `generate-tls.sh` | Script used for TLS certificate generation |
| `k8s/` | Kubernetes deployment configuration |
| `ci-cd.yml` | GitHub Actions workflow for build and deployment |
| `README.md` | Project-specific documentation |

### Kubernetes Manifests

Located in:

```text
PS1-Wisecow/k8s/
```

Includes:

| File | Purpose |
|---|---|
| `deployment.yaml` | Deploys Wisecow pods |
| `service.yaml` | Exposes the application internally |
| `ingress.yaml` | Routes external traffic and manages TLS |

## Deployment Components

The deployment uses:

- Docker
- Kubernetes
- Minikube
- NGINX Ingress Controller
- TLS
- GitHub Actions

## Outcome

The Wisecow application is:

- Containerized using Docker
- Deployed on Kubernetes
- Exposed using Kubernetes Service and Ingress
- Configured for TLS communication
- Integrated with CI/CD automation

---

# Problem Statement 2 — Automation Scripts

Folder:

```text
PS2-Automation/
```

## Objective

This section contains automation scripts developed to address two operational monitoring tasks.

Implemented tasks:

1. System Health Monitoring Script  
2. Application Health Checker

## Files and Purpose

| File | Description |
|---|---|
| `health_monitor.py` | Monitors system resource usage and logs alerts |
| `app_health_checker.py` | Checks application availability using HTTP response codes |
| `*.log` | Log files generated during script execution |

## Script 1 — System Health Monitoring

### Purpose

This script monitors key Linux system health indicators.

Checks include:

- CPU usage
- Memory usage
- Disk utilization
- Running processes

If defined thresholds are exceeded, the script records alerts in log output.

### Features

- Continuous monitoring
- Threshold-based alerts
- Console and log reporting
- Lightweight implementation

## Script 2 — Application Health Checker

### Purpose

This script checks whether an application is functioning correctly by validating HTTP response codes.

It determines whether the application is:

- **Up** — responding correctly
- **Down** — unavailable or returning unexpected responses

### Features

- HTTP status validation
- Availability checks
- Log generation
- Simple execution workflow

## Outcome

These scripts automate monitoring tasks and provide visibility into system and application health.

---

# Problem Statement 3 — KubeArmor Policy (Optional)

Folder:

```text
PS3-KubeArmor/
```

## Objective

This section is reserved for the optional KubeArmor implementation.

The goal is to apply a zero-trust security policy to the Kubernetes workload deployed in Problem Statement 1.

Expected contents may include:

- KubeArmor policy YAML
- Policy validation results
- Violation screenshots
- Supporting documentation

## Status

Implementation status:

```text
Optional / In Progress
```

---

# Repository Structure

```text
DevOps-Assignment/
│
├── PS1-Wisecow/
│   ├── Dockerfile
│   ├── ci-cd.yml
│   ├── generate-tls.sh
│   ├── k8s/
│   ├── README.md
│   └── wisecow.sh
│
├── PS2-Automation/
│   ├── health_monitor.py
│   ├── app_health_checker.py
│   └── log files
│
└── PS3-KubeArmor/
```

---

# Technologies Used

- Docker
- Kubernetes
- Minikube
- NGINX Ingress
- TLS
- GitHub Actions
- Python
- Shell Scripting

---

# Submission Notes

- Repository is maintained as a public GitHub repository as required.
- Each problem statement is separated for easier navigation and evaluation.
- Supporting configuration and automation files are included within their respective folders.