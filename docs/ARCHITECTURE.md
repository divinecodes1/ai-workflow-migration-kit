# Architecture

## Context

The platform manages AI workflow migration from a source AI platform to a target AI platform.

## Main components

1. **Prompt Audit Service**
   - Checks platform-specific language.
   - Checks whether prompts have clear Role, Context, Task, Constraints, and Output sections.
   - Checks whether answer length and format are controlled.

2. **Workflow Risk Service**
   - Scores workflow migration risk.
   - Considers criticality, shared assets, integrations, testing, and parallel run plan.

3. **Evaluation Service**
   - Compares mock old-platform and new-platform outputs.
   - Can later be extended to real model provider APIs.

4. **Report Service**
   - Produces stakeholder-ready Markdown migration reports.

5. **API Layer**
   - FastAPI routes with OpenAPI documentation.

6. **CLI Layer**
   - Allows engineers to run audits and reports in CI/CD.

7. **Database Layer**
   - SQLAlchemy models for prompt templates, workflow inventory, integration inventory, and reports.

## Extension points

- Add real LLM provider adapters.
- Add RBAC and OAuth2/OIDC.
- Add frontend dashboard.
- Add quality evaluation metrics.
- Add workflow approval states.
