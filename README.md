# AI Workflow Migration Platform

Project inspired by **Migrating AI Workflows Across Platforms (LFEL1008)**.

This project turns the certification topic into a deployable engineering project: a secure API, CLI, migration reporting engine, prompt portability checker, workflow risk scorer, and deployment-ready platform for managing AI platform migrations.

## Why this project exists

AI platform migration is not just exporting chats. Teams must migrate:

- canonical prompts
- system prompts
- reusable prompt templates
- shared workflows
- generated images and other assets
- API integrations
- permissions and ownership
- conversation history
- evaluation benchmarks
- rollback plans

This platform gives teams a structured way to inventory, audit, test, and report AI workflow migrations.

## Production-grade features

| Area | Included |
|---|---|
| API | FastAPI REST API with OpenAPI docs |
| CLI | Typer-based command line tool |
| Security | API-key middleware, secret-safe config, security checklist |
| Config | Environment-based settings using `pydantic-settings` |
| Data | SQLAlchemy models, async database session, Alembic migrations |
| Reports | Markdown migration report generator |
| Quality | Unit tests, API tests, Ruff, MyPy, Pytest |
| DevOps | Dockerfile, Docker Compose, GitHub Actions CI |
| Deployment | Kubernetes manifests and Helm chart skeleton |
| Observability | JSON logging, health endpoint, request correlation ID |
| Docs | Architecture, API usage, runbook, migration checklist |

## Architecture

```text
                 ┌────────────────────┐
                 │      CLI / API      │
                 └─────────┬──────────┘
                           │
          ┌────────────────┼────────────────┐
          │                │                │
          v                v                v
 ┌────────────────┐ ┌───────────────┐ ┌────────────────┐
 │ Prompt Auditor │ │ Risk Scoring  │ │ Report Engine  │
 └───────┬────────┘ └───────┬───────┘ └───────┬────────┘
         │                  │                 │
         v                  v                 v
 ┌──────────────────────────────────────────────────────┐
 │ Prompt Vault + Workflow Inventory + Integration Data │
 └──────────────────────────────────────────────────────┘
                           │
                           v
                  ┌────────────────┐
                  │ PostgreSQL/SQL │
                  └────────────────┘
```

## Repository structure

```text
ai-workflow-migration-platform/
├── src/ai_migration_platform/
│   ├── main.py
│   ├── cli.py
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── services/
│   ├── schemas.py
│   └── repositories.py
├── tests/
├── docs/
├── deploy/
│   ├── k8s/
│   └── helm/
├── migrations/
├── prompt_vault/
├── samples/
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
└── README.md
```

## Quick start

### 1. Create environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install

```bash
pip install -e ".[dev]"
```

### 3. Copy environment file

```bash
cp .env.example .env
```

### 4. Run API locally

```bash
uvicorn ai_migration_platform.main:create_app --factory --reload
```

Open:

```text
http://localhost:8000/docs
```

### 5. Run CLI audit

```bash
ai-migrate audit --vault prompt_vault/prompts.yml
```

### 6. Generate migration report

```bash
ai-migrate report \
  --vault prompt_vault/prompts.yml \
  --workflows samples/workflows.yml \
  --integrations samples/integrations.yml \
  --output migration_report.md
```

## Run with Docker Compose

```bash
docker compose up --build
```

API:

```text
http://localhost:8000
```

Docs:

```text
http://localhost:8000/docs
```

PostgreSQL:

```text
localhost:5432
```

## Example API request

```bash
curl -X POST http://localhost:8000/v1/prompts/audit \
  -H "Content-Type: application/json" \
  -H "X-API-Key: change-me" \
  -d '{
    "id": "prompt-001",
    "title": "Support Summary",
    "owner": "Support",
    "use_case": "Summarize customer support chat",
    "content": "Role: You are a support assistant. Task: Summarize. Context: chat transcript. Output: 3 bullets.",
    "expected_output": "3 bullets",
    "tags": ["support"]
  }'
```

## Main CLI commands

```bash
ai-migrate audit --vault prompt_vault/prompts.yml
ai-migrate risk --workflows samples/workflows.yml
ai-migrate evaluate --vault prompt_vault/prompts.yml
ai-migrate report --vault prompt_vault/prompts.yml --workflows samples/workflows.yml --integrations samples/integrations.yml
```

## Production deployment checklist

Before deploying:

- Change `APP_API_KEY`
- Use PostgreSQL, not local SQLite
- Enable TLS at ingress/load balancer
- Configure secrets through Kubernetes Secrets or cloud secret manager
- Enable logs shipping to your observability stack
- Configure backups for database
- Define migration owners
- Add real LLM provider adapters if needed
- Run CI checks: tests, lint, type check, container build



## License

MIT
