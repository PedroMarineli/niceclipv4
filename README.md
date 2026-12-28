# NiceClip Studio v4 · Workspace & Submodules

[![CI/CD](https://github.com/PedroMarineli/niceclipv4/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/PedroMarineli/niceclipv4/actions/workflows/ci-cd.yml) [![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE) [![Go](https://img.shields.io/badge/Go-services-00ADD8?logo=go&logoColor=white)](https://github.com/PedroMarineli/go-niceclip-gateway) [![Kubernetes](https://img.shields.io/badge/Kubernetes-Helm-326CE5?logo=kubernetes&logoColor=white)](infra-niceclip-platform/helm/niceclip-v4) [![Docker](https://img.shields.io/badge/Docker-GHCR-2496ED?logo=docker&logoColor=white)](https://github.com/PedroMarineli?tab=packages)  #

## DevOps highlights 

- **Kubernetes & Helm:** chart em `infra-niceclip-platform/helm/niceclip-v4` com KEDA ScaledObjects para autoscaling dos workers por fila.
- **CI/CD (GitHub Actions):** testes Go em matrix, Python, Flutter analyze e Helm lint/template em um único workflow.
- **Container security:** build Docker em matrix de 6 imagens, scan Trivy bloqueante para CRITICAL/HIGH e publicação no GHCR.
- **Observability:** métricas Prometheus (`/metrics`) e dashboards Grafana provisionados.
- **Local-first:** stack completa sobe com Docker Compose a partir do repo de infra.

Orquestrador e workspace de microsserviços do **NiceClip Studio v4**.

Este repositório centraliza os submódulos Git dos 8 microsserviços do ecossistema NiceClip, os testes de integração/E2E e o arquivo de workspace Go (`go.work`).

---

## 📦 Estrutura dos Submódulos

| Submódulo | Descrição | Tecnologia |
| :--- | :--- | :--- |
| [**`flutter-niceclip-studio`**](https://github.com/PedroMarineli/flutter-niceclip-studio) | Frontend Web Creator Suite (ES Modules, Nginx, SPA 9:16) | Vanilla ES Modules / CSS3 |
| [**`go-niceclip-gateway`**](https://github.com/PedroMarineli/go-niceclip-gateway) | API Gateway REST (35 endpoints), HTTP 206 Streaming e Hub WebSocket | Go 1.22 |
| [**`go-niceclip-curator`**](https://github.com/PedroMarineli/go-niceclip-curator) | Motor de pontuação viral, NMS, detecção multimodal e integração LLM | Go 1.22 / Ollama |
| [**`go-niceclip-ingest`**](https://github.com/PedroMarineli/go-niceclip-ingest) | Downloader yt-dlp, cache SHA256, extração de áudio 16kHz e RMS | Go 1.22 / yt-dlp |
| [**`go-niceclip-pkg`**](https://github.com/PedroMarineli/go-niceclip-pkg) | Modelos compartilhados, pool Postgres e cliente Redis | Go 1.22 / pgx / redis |
| [**`go-niceclip-render`**](https://github.com/PedroMarineli/go-niceclip-render) | Pipeline FFmpeg GPU/CPU, legendas karaokê (.ass) e corte 9:16 | Go 1.22 / FFmpeg |
| [**`infra-niceclip-platform`**](https://github.com/PedroMarineli/infra-niceclip-platform) | Docker Compose, Postgres 16, Redis 7 e volumes de dados | Docker / Compose |
| [**`py-niceclip-ai`**](https://github.com/PedroMarineli/py-niceclip-ai) | Transcrição Faster-Whisper, VAD e enquadramento de Facecam | Python 3.10 / OpenCV |

---

## 🚀 Como Clonar com Submódulos

Para clonar o projeto completo com todos os microsserviços baixados automaticamente:

```bash
git clone --recurse-submodules https://github.com/PedroMarineli/niceclipv4.git
cd niceclipv4
```

Se já clonou sem a flag `--recurse-submodules`:

```bash
git submodule update --init --recursive
```

---

## 🏗️ Arquitetura DevOps & Pipeline Orientado a Eventos

O **NiceClip v4** adota uma arquitetura de microsserviços desacoplada por filas no **Redis**, permitindo escalonamento elástico (*scale-to-zero*) via **KEDA** no Kubernetes, observabilidade SRE com **Prometheus + Grafana** e entrega contínua via **GitHub Actions**.

```mermaid
flowchart LR
  User["Browser / Studio (Nginx :3000)"] -->|"REST / WS / HTTP 206"| GW["go-niceclip-gateway (:8000)"]
  GW -->|"Enqueue"| R[("Redis 7 (Queues)")]
  GW -->|"State"| PG[("PostgreSQL 16")]
  R -->|"niceclip:queue:ingest"| ING["go-niceclip-ingest"]
  ING -->|"niceclip:queue:ai"| AI["py-niceclip-ai (Whisper/OpenCV)"]
  AI -->|"niceclip:queue:curate"| CUR["go-niceclip-curator (:8002)"]
  CUR -->|"niceclip:queue:render"| REN["go-niceclip-render (:8001)"]
  KEDA["KEDA ScaledObjects"] -.->|"Autoscale 0..N"| ING & AI & CUR & REN
  PROM["Prometheus (:9090)"] -->|"Scrape /metrics"| GW
  PROM -->|"Exporters"| R & PG
  GRAF["Grafana (:3001)"] --> PROM
```

### Destaques de Infraestrutura & SRE
- **Kubernetes & Helm ([`infra-niceclip-platform/helm/niceclip-v4`](infra-niceclip-platform/helm/niceclip-v4))**: Chart completo (`Deployment`s, `StatefulSet` PostgreSQL, `Service`s, `Ingress`, `ConfigMap`, `Secret`, `PVC` compartilhado e `ScaledObject`s do KEDA).
- **CI/CD ([`.github/workflows/ci-cd.yml`](.github/workflows/ci-cd.yml))**: `go vet` + `go test -race` nos 5 módulos Go, `ruff` + `py_compile` no worker Python, `helm lint` + `kubeconform`, build Docker multi-stage com cache GHA, scan **Trivy** (`CRITICAL`/`HIGH`) e push para **GHCR**.
- **Observabilidade ([`infra-niceclip-platform/grafana`](infra-niceclip-platform/grafana))**: Prometheus + `redis-exporter` + `postgres-exporter` + Grafana com datasource e dashboard SRE provisionados automaticamente.
- **Container Hardening**: Imagens multi-stage enxutas executando com usuário non-root (`niceclip`, UID `10001`).

### Quick Start (Docker Compose)

```bash
# Subir stack completa (App + Workers + Prometheus + Grafana)
docker compose -f infra-niceclip-platform/docker-compose.yml --profile full up -d
```

- **Studio Web**: `http://localhost:3000`
- **API Gateway / Metrics**: `http://localhost:8000/metrics`
- **Prometheus**: `http://localhost:9090`
- **Grafana**: `http://localhost:3001` (dashboard *NiceClip v4 — Platform & Queue SRE Overview*)

### Deploy Kubernetes (Helm + KEDA)

```bash
helm lint infra-niceclip-platform/helm/niceclip-v4
helm upgrade --install niceclip infra-niceclip-platform/helm/niceclip-v4 \
  --namespace niceclip --create-namespace
```

---

## 🧪 Testes de Ponta a Ponta (E2E)

Os testes automatizados que validam a integração de todos os serviços ficam na pasta `tests/`:

```bash
# Testes unitários e de integração do frontend
python -m unittest discover -s tests/e2e_frontend

# Testes de ponta a ponta dos serviços
python -m unittest discover -s tests/e2e
```

