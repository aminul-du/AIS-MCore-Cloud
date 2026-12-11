# Security Threat Model
## Protected assets
Provider credentials, cloud inventory, network topology, workload metadata, operational actions, approvals, audit evidence, telemetry, predictions and tenant identity.

## Trust boundaries
Browser/edge; edge/API; API/identity-policy; control plane/adapter; adapter/provider API; telemetry/analytics; MCP client/gateway; approval/executor.

## Threat/control matrix
| Threat | Required controls |
|---|---|
| Credential theft | External secret manager, short-lived credentials, rotation, no secret logs |
| Cross-tenant access | Tenant-scoped authorization and negative tests |
| MCP tool abuse | Tool allowlist, strict schemas, per-tool scopes, rate limits, approval for writes |
| SSRF | Provider endpoint allowlists, DNS/IP validation, restricted egress |
| Replay / duplicate job | Idempotency key, expiry, signed approval context |
| Privilege escalation | Least privilege, RBAC/ABAC, separation of duties |
| Stale/poisoned telemetry | Provenance, timestamps, freshness windows, validation |
| Unsafe failover | Human approval, health/quorum checks, fencing and rollback drills |
| Supply-chain compromise | Pinned dependencies, SBOM, image scan, signed artifacts |
| Audit tampering | Append-only audit, restricted deletion, external backup |

## Release gates
No secrets in Git; read-only provider scopes; authentication and authorization tests for UI/API/MCP; request-to-job-to-provider audit correlation; rate limits and circuit breakers; verified backup restore and rollback. Automated production failover is out of scope for v1.0.