# Test and Acceptance
## Test layers
Static analysis, dependency and secret scanning; domain unit tests; adapter contract fixtures; API/database/queue integration; authentication and tenant isolation; MCP authorization; SSRF and injection tests; timeout/retry/circuit-breaker tests; UI accessibility and state tests; backup restore and rollback; Ganeti lab acceptance.

## Acceptance criteria
- Provider outage is isolated from other providers.
- Every resource has provider, native ID, source, observed_at and freshness.
- Unsupported capabilities return explicit typed results.
- All API and MCP routes enforce identity and authorization.
- Read-only mode cannot perform provider writes.
- Metrics include units, window and provenance.
- Predictions include explanation, confidence, input window and limitations.
- Privileged operations record actor, reason, approval, idempotency key, result and audit trail.
- Backup restore and rollback are demonstrated before production.

Definition of done: reviewed code, passing automated tests, security checks, updated docs, attached evidence, version/checksum recorded and owner acceptance. A demo is not production acceptance.