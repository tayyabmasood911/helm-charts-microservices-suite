# 📦 Enterprise Helm Charts Microservices Suite

<div align="center">

[![Status](https://img.shields.io/badge/status-production--ready-brightgreen?style=for-the-badge&logo=git)]()
[![Domain](https://img.shields.io/badge/domain-Kubernetes--Packaging--%26--GitOps-blueviolet?style=for-the-badge)]()
[![Helm](https://img.shields.io/badge/Helm-v3.12%2B-0F1689?style=for-the-badge&logo=helm)](https://helm.sh)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-v1.27%2B-326CE5?style=for-the-badge&logo=kubernetes)](https://kubernetes.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Security Hardened](https://img.shields.io/badge/security-hardened-red?style=for-the-badge&logo=shield)]()

**Engineered by [Tayyab Masood](https://github.com/tayyabmasood911)**  
*Cloud Solutions Architect & DevOps Platform Engineer*

</div>

---

## 📋 Executive Overview

**helm-charts-microservices-suite** provides a battle-tested, modular Kubernetes Helm 3 library chart tailored for enterprise microservices. It eliminates boilerplate across application teams while strictly enforcing **Kubernetes Restricted Pod Security Standards (PSS)**, **Zero-Downtime Rolling Updates**, **Horizontal Pod Autoscaling (HPA v2)**, **Pod Disruption Budgets (PDB)**, **Ingress TLS automation**, and **Prometheus Operator ServiceMonitor** telemetry out-of-the-box.

### Key Architectural Tenets
- **Restricted Pod Security Standard (PSS):** Containers run strictly as non-root (`runAsUser: 10001`), with read-only root filesystems, dropped capabilities (`drop: ALL`), and a mounted ephemeral `tmpfs` volume for scratch files.
- **High Availability & Fault Resilience:** Multi-AZ pod spread via `topologySpreadConstraints` paired with a strict `PodDisruptionBudget` ensures zero downtime during cluster drain, node autoscaling, or rolling kernel upgrades.
- **Standardized Observability Contract:** Native `monitoring.coreos.com/v1` ServiceMonitor resources ensure automatic discovery by Prometheus Operator and immediate metric visualization in Grafana.
- **GitOps & Multi-Environment Ready:** Engineered for seamless consumption via ArgoCD, Flux, or Helmfile, with dedicated production overlay configurations (`values-production.yaml`).

---

## 🏛️ Architecture Blueprint

The diagram below details the Helm templating pipeline, workload runtime hardening, and telemetry integration:

![Architecture Blueprint](docs/architecture.svg)

---

## 🚀 Key Features

| Capability | Implementation | Architectural Value |
| :--- | :--- | :--- |
| **Zero-Downtime Deployments** | `maxSurge: 25%`, `maxUnavailable: 0` | Guarantees service continuity during code updates and rollbacks |
| **Hardened Security Context** | `readOnlyRootFilesystem`, non-root UID 10001 | Mitigates container breakout and local privilege escalation vectors |
| **Elastic Autoscaling** | HPA v2 dual metrics (CPU 70%, Memory 75%) | Automatically scales between 3 and 10+ pod replicas based on workload demand |
| **High Availability SLA** | `PodDisruptionBudget` (`minAvailable: 1`) | Prevents simultaneous eviction of pods during node maintenance |
| **Prometheus Telemetry** | CoreOS `ServiceMonitor` CRD integration | Out-of-the-box metric collection without manual scraper configuration |
| **Microservice Isolation** | Ingress & Egress `NetworkPolicy` | Prevents unauthorized lateral movement within the cluster |

---

## 📂 Repository Structure

```tree
helm-charts-microservices-suite/
├── .github/
│   └── workflows/
│       └── ci.yml                 # Helm lint and template test pipeline
├── config/
│   └── production.env.example     # Configuration template
├── docs/
│   └── architecture.svg           # High-clarity vector architecture visual (White theme)
├── scripts/
│   └── healthcheck.sh             # Runtime chart verification script
├── templates/
│   ├── _helpers.tpl               # Template helper functions and standard labels
│   ├── configmap.yaml             # Application configuration map
│   ├── deployment.yaml            # Hardened rolling deployment specification
│   ├── hpa.yaml                   # Autoscaling v2 CPU & Memory metrics
│   ├── ingress.yaml               # TLS-enabled Ingress controller manifest
│   ├── networkpolicy.yaml         # Zero-trust microsegmentation firewall
│   ├── pdb.yaml                   # PodDisruptionBudget high availability guard
│   ├── service.yaml               # Kubernetes ClusterIP service
│   ├── service-monitor.yaml       # Prometheus Operator ServiceMonitor
│   └── serviceaccount.yaml        # ServiceAccount definition
├── tests/
│   └── test_validation.py         # Automated pytest test validation suite
├── .gitattributes                 # Linguist overrides and line ending standardization
├── Chart.yaml                     # Helm v2 package metadata
├── LICENSE                        # MIT License
├── Makefile                       # Developer lifecycle command targets
├── values.yaml                    # Base configurable values
├── values-production.yaml         # Production overlay values
└── README.md                      # Comprehensive production documentation
```

---

## ⚡ Quick Start Guide

### Prerequisites
- [Helm CLI](https://helm.sh/docs/intro/install/) (`>= 3.10.0`)
- Kubernetes cluster (`>= 1.25`) with `kubectl` configured

### Step 1: Clone Repository
```bash
git clone https://github.com/tayyabmasood911/helm-charts-microservices-suite.git
cd helm-charts-microservices-suite
```

### Step 2: Lint Chart Syntax
```bash
helm lint .
```

### Step 3: Render Manifests Locally
```bash
helm template test-release . -f values.yaml
```

### Step 4: Deploy to Kubernetes
```bash
helm upgrade --install payment-service . \
  --namespace production \
  --create-namespace \
  -f values-production.yaml \
  --set image.repository="myregistry.azurecr.io/payment-service" \
  --set image.tag="v2.1.0"
```

### Step 5: Verify Deployment Status
```bash
kubectl get deployments,pods,hpa,pdb,svc,ingress -n production
```

---

## ⚙️ Configuration Reference

### Key Parameters (`values.yaml`)

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `replicaCount` | `int` | `3` | Base number of pod replicas |
| `image.repository` | `string` | `"nginx"` | Container image repository |
| `image.tag` | `string` | `"1.25.4-alpine"` | Container image tag |
| `podSecurityContext.runAsNonRoot` | `bool` | `true` | Prevents root execution at pod level |
| `securityContext.readOnlyRootFilesystem` | `bool` | `true` | Mounts root filesystem as read-only |
| `autoscaling.enabled` | `bool` | `true` | Enables HorizontalPodAutoscaler |
| `autoscaling.minReplicas` | `int` | `3` | Minimum autoscaling pod capacity |
| `autoscaling.maxReplicas` | `int` | `10` | Maximum autoscaling pod capacity |
| `podDisruptionBudget.minAvailable` | `int` | `1` | Guaranteed available replicas during disruption |
| `serviceMonitor.enabled` | `bool` | `true` | Creates Prometheus Operator ServiceMonitor |

---

## 🧪 Verification & Automated Testing

Run the automated test suite via `make` or `pytest`:

```bash
# Run automated validation test suite
make test

# Or run pytest directly
pytest tests/test_validation.py -v
```

### Healthcheck Script
Run the automated runtime health check:
```bash
bash scripts/healthcheck.sh
```

---

## 🔒 Security & Compliance Standards

1. **Kubernetes Restricted PSS:** Fully compliant with the strictest Kubernetes Pod Security Standards; disallows root privilege, drops all kernel capabilities, and enforces runtime default seccomp profiles.
2. **Ephemeral Mounts:** Scratch and buffer writes are isolated to an in-memory `emptyDir` mount (`/tmp`), preventing disk pollution and rootfs modification.
3. **Responsible Disclosure:** Review [SECURITY.md](SECURITY.md) to report vulnerabilities.

---

## 👤 Author & Maintainer

**Tayyab Masood**
- GitHub: [@tayyabmasood911](https://github.com/tayyabmasood911)
- LinkedIn: [Tayyab Masood](https://www.linkedin.com/in/tayyabmasood911)
- Portfolio Showcase: [cloud-devops-portfolio](https://github.com/tayyabmasood911/cloud-devops-portfolio)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
