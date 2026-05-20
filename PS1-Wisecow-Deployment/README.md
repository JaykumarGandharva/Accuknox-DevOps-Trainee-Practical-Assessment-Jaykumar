# Wisecow Kubernetes Deployment

## Overview

This project focuses on containerizing and deploying the Wisecow application on Kubernetes with TLS-enabled access and CI/CD automation.

The deployment includes Docker-based packaging, Kubernetes manifests, ingress-based routing, and GitHub Actions integration for automated image build and deployment workflows.

---

## Project Structure

```text
PS1-Wisecow/
├── Dockerfile
├── ci-cd.yml
├── generate-tls.sh
├── README.md
├── wisecow.sh
└── k8s/
    ├── deployment.yaml
    ├── ingress.yaml
    └── service.yaml
```

---

## Objective

The goal of this implementation is to:

- Containerize the Wisecow application using Docker
- Deploy the application to Kubernetes
- Expose the workload using Kubernetes Service and Ingress
- Enable secure TLS communication
- Automate build and deployment using GitHub Actions

---

## Components

### Dockerfile

The Dockerfile defines the application runtime environment.

Responsibilities include:

- Using Ubuntu as the base image
- Installing application dependencies
- Copying the Wisecow startup script
- Configuring runtime execution
- Exposing the application port

Container port:

```text
4499
```

---

### Application Script

File:

```text
wisecow.sh
```

This script serves the Wisecow application by generating fortune output and returning responses over HTTP.

The application uses:

- `fortune-mod`
- `cowsay`
- `netcat`

---

### TLS Certificate Generation

File:

```text
generate-tls.sh
```

This script generates TLS assets required for HTTPS communication.

Generated certificates are intended for Kubernetes TLS secret creation and ingress configuration.

---

## Kubernetes Deployment

Kubernetes manifests are located in:

```text
k8s/
```

### Deployment

File:

```text
deployment.yaml
```

Defines:

- Replica configuration
- Container image
- Resource requests and limits
- Readiness probe
- Liveness probe
- Pod lifecycle configuration

The deployment maintains multiple pod replicas for availability and workload distribution.

---

### Service

File:

```text
service.yaml
```

The Kubernetes Service provides internal access to Wisecow pods.

Configuration includes:

- ClusterIP service type
- Port mapping
- Pod label selection

Traffic flow:

```text
Service Port 80 → Container Port 4499
```

---

### Ingress

File:

```text
ingress.yaml
```

Ingress is used to expose the application externally.

Features include:

- Host-based routing
- TLS termination
- NGINX ingress integration
- HTTPS redirection

Configured host:

```text
wisecow.local
```

---

## CI/CD Pipeline

Workflow file:

```text
ci-cd.yml
```

GitHub Actions automates container build and deployment activities.

Pipeline stages include:

### Build Stage

- Repository checkout
- Docker authentication
- Image build
- Registry push

### Deployment Stage

- Kubernetes authentication
- Deployment image update
- Rollout verification
- Cluster status validation

The workflow is triggered on commits pushed to the configured branch.

---

## Deployment Workflow

High-level deployment flow:

```text
Source Code
    ↓
Docker Build
    ↓
Container Registry
    ↓
GitHub Actions
    ↓
Kubernetes Deployment
    ↓
Service + Ingress
    ↓
TLS-secured Application Access
```

---

## Technology Stack

This implementation uses:

- Docker
- Kubernetes
- Minikube
- NGINX Ingress Controller
- GitHub Actions
- TLS / HTTPS
- Shell scripting

---

## Result

The Wisecow application is:

- Containerized using Docker
- Deployed on Kubernetes
- Exposed through Service and Ingress
- Secured with TLS
- Integrated with CI/CD automation

This project demonstrates an end-to-end deployment workflow covering packaging, orchestration, secure access, and delivery automation.