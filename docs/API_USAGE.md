# API Usage

## Authentication

Protected endpoints require:

```text
X-API-Key: change-me
```

The key is configured using:

```text
APP_API_KEY
```

## Health

```bash
curl http://localhost:8000/health
```

## Prompt audit

```bash
curl -X POST http://localhost:8000/v1/prompts/audit \
  -H "X-API-Key: change-me" \
  -H "Content-Type: application/json" \
  -d @docs/examples/prompt_audit_request.json
```

## Workflow risk

```bash
curl -X POST http://localhost:8000/v1/workflows/risk \
  -H "X-API-Key: change-me" \
  -H "Content-Type: application/json" \
  -d @docs/examples/workflow_risk_request.json
```

## Migration report

```bash
curl -X POST http://localhost:8000/v1/reports/migration \
  -H "X-API-Key: change-me" \
  -H "Content-Type: application/json" \
  -d @docs/examples/report_request.json
```
