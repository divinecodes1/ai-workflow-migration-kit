# Production Checklist

## Security

- [ ] Replace default API key.
- [ ] Use TLS.
- [ ] Store secrets outside Git.
- [ ] Restrict CORS.
- [ ] Add OAuth2/OIDC for real users.
- [ ] Enable audit logs.

## Reliability

- [ ] Use PostgreSQL.
- [ ] Configure backups.
- [ ] Add readiness and liveness probes.
- [ ] Add horizontal scaling.
- [ ] Define rollback process.

## Observability

- [ ] Ship logs to central logging.
- [ ] Add metrics endpoint.
- [ ] Add tracing.
- [ ] Add SLOs for API latency and availability.

## Delivery

- [ ] CI tests pass.
- [ ] Lint passes.
- [ ] Type checks pass.
- [ ] Container builds successfully.
- [ ] Kubernetes manifests reviewed.
