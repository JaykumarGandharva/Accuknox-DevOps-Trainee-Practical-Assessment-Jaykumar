# KubeArmor Zero-Trust Policy

## Overview

This project focuses on applying a zero-trust security approach to the Kubernetes workload deployed in Problem Statement 1 using KubeArmor.

KubeArmor provides runtime security enforcement for Kubernetes workloads by monitoring and restricting application behavior through policy-based controls.

This implementation is intended to demonstrate workload protection and policy validation in a Kubernetes environment.

---

## Project Structure

```text
PS3-KubeArmor/
├── policy.yaml
├── screenshots/
└── README.md
```

---

## Objective

The goal of this task is to:

- Create a KubeArmor security policy
- Apply the policy to the Kubernetes cluster
- Enforce workload-level restrictions
- Observe and capture policy violations
- Document policy behavior and results

The protected workload is the Wisecow application deployed in Problem Statement 1.

---

## KubeArmor Overview

KubeArmor is a runtime security enforcement system for Kubernetes.

It enables:

- Process restrictions
- File access control
- Network access policies
- Runtime behavior monitoring
- Zero-trust workload protection

Policies are defined using Kubernetes YAML manifests and enforced at runtime.

---

## Policy Configuration

File:

```text
policy.yaml
```

The KubeArmor policy defines security controls applied to the Wisecow workload.

Typical policy objectives may include:

- Restricting unauthorized process execution
- Limiting filesystem access
- Enforcing workload-level security boundaries
- Monitoring restricted actions

Policies are applied using Kubernetes-native workflows.

---

## Policy Deployment

General workflow:

```text
Create Policy
        ↓
Apply to Cluster
        ↓
KubeArmor Enforcement
        ↓
Monitor Events
        ↓
Capture Violations
```

The policy is enforced against the Kubernetes deployment running in the cluster.

---

## Validation and Testing

Policy validation involves generating restricted activity and observing KubeArmor responses.

Validation may include:

- Attempted unauthorized process execution
- Restricted file access
- Runtime policy violation monitoring
- Security event verification

---

## Evidence Collection

Policy behavior and enforcement results are documented using screenshots.

Location:

```text
screenshots/
```

Captured evidence may include:

- Policy enforcement logs
- Violation alerts
- Runtime restriction events
- Cluster validation output

---

## Technology Used

This implementation uses:

- Kubernetes
- KubeArmor
- YAML-based security policies
- Runtime security enforcement
- Zero-trust workload protection

---

## Result

This project demonstrates the use of KubeArmor to implement zero-trust security controls for Kubernetes workloads.

The implementation focuses on:

- Runtime policy enforcement
- Workload protection
- Security monitoring
- Policy validation and documentation

## Troubleshooting Notes

KubeArmor was installed successfully and the required Custom Resource Definitions (CRDs) were available in the cluster. The zero-trust policy (`wisecow-zero-trust`) was applied successfully.

During runtime validation on the local Minikube environment, the KubeArmor init container encountered an architecture compatibility issue:

```bash
Fatal glibc error: CPU does not support x86-64-v3
```

As a result, policy enforcement validation could not be completed in this specific local environment.

Screenshots and logs have been included for reference.