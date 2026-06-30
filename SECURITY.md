# Security Policy

## Supported versions

This is a portfolio/certification project. Security fixes should target the latest main branch.

## Security controls included

- API-key authentication middleware
- Environment-based configuration
- No hardcoded production secrets
- Secret-safe `.env.example`
- Health endpoint separated from protected business endpoints
- Docker non-root user
- Kubernetes Secret manifest template
- Migration checklist for ownership, access, and rollback

## Production recommendations

- Use a managed secret store such as Azure Key Vault, AWS Secrets Manager, GCP Secret Manager, or HashiCorp Vault.
- Enable TLS at ingress.
- Rotate API keys regularly.
- Add OAuth2/OIDC for real enterprise usage.
- Restrict CORS origins.
- Add audit logging for prompt and workflow changes.
- Encrypt database backups.
- Enable Kubernetes NetworkPolicies.
