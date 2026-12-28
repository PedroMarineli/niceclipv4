# Contributing to NiceClip

Thanks for your interest in NiceClip. This repository is the orchestrator; the services live in their own repositories (linked from the README table). Please open issues and pull requests in the repository that owns the code you want to change.

## Getting started

```bash
git clone --recurse-submodules https://github.com/PedroMarineli/niceclipv4.git
cd niceclipv4
# Bring up the local stack (see README for details)
docker compose -f infra-niceclip-platform/docker-compose.yml up -d --build
```

You will need a `.env` based on `infra-niceclip-platform/.env.example` with your own values. Never commit real secrets.

## Workflow

1. Fork the repository and create a branch from `main`.
2. Make your change, keeping it focused and small.
3. Run the relevant tests (Go: `go test ./...`, Python: `pytest`, Flutter: `flutter analyze`, Helm: `helm lint`).
4. Open a pull request describing what changed and why. CI must pass, including the Trivy image scan gate.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `ci:`, `chore:`, `security:`.

## Code of conduct

Participation is governed by our [Code of Conduct](CODE_OF_CONDUCT.md).

## Security issues

Do not open public issues for vulnerabilities — see [SECURITY.md](SECURITY.md).
