# NiceClip Studio v4 · Workspace & Submodules

Orquestrador e workspace de microsserviços do **NiceClip Studio v4**.

Este repositório centraliza os submódulos Git dos 8 microsserviços do ecossistema NiceClip, os testes de integração/E2E e o arquivo de workspace Go (`go.work`).

---

## 📦 Estrutura dos Submódulos

| Submódulo | Descrição | Tecnologia |
| :--- | :--- | :--- |
| **`flutter-niceclip-studio`** | Frontend Web Creator Suite (ES Modules, Nginx, SPA 9:16) | Vanilla ES Modules / CSS3 |
| **`go-niceclip-gateway`** | API Gateway REST (35 endpoints), HTTP 206 Streaming e Hub WebSocket | Go 1.22 |
| **`go-niceclip-curator`** | Motor de pontuação viral, NMS, detecção multimodal e integração LLM | Go 1.22 / Ollama |
| **`go-niceclip-ingest`** | Downloader yt-dlp, cache SHA256, extração de áudio 16kHz e RMS | Go 1.22 / yt-dlp |
| **`go-niceclip-pkg`** | Modelos compartilhados, pool Postgres e cliente Redis | Go 1.22 / pgx / redis |
| **`go-niceclip-render`** | Pipeline FFmpeg GPU/CPU, legendas karaokê (.ass) e corte 9:16 | Go 1.22 / FFmpeg |
| **`infra-niceclip-platform`** | Docker Compose, Postgres 16, Redis 7 e volumes de dados | Docker / Compose |
| **`py-niceclip-ai`** | Transcrição Faster-Whisper, VAD e enquadramento de Facecam | Python 3.10 / OpenCV |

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

## 🧪 Testes de Ponta a Ponta (E2E)

Os testes automatizados que validam a integração de todos os serviços ficam na pasta `tests/`:

```bash
# Testes unitários e de integração do frontend
python -m unittest discover -s tests/e2e_frontend

# Testes de ponta a ponta dos serviços
python -m unittest discover -s tests/e2e
```
