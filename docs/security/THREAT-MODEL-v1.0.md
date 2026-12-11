# MCore initial threat model v1.0

Scope: initial repository/API scaffold. Static design baseline, not penetration testing.

Assets: identity tokens, tenant/domain metadata, provider credentials, inventory, policy, audit, workflow requests, model/tool outputs, build artifacts and deployment configuration.

Trust boundaries: client→API; API→identity/policy; control plane→adapters; agent/MCP→tools; tenant/domain→tenant/domain; CI→artifact/runtime.

| Threat | Required control | State |
|---|---|---|
| Unauthenticated API | OIDC/JWT issuer/audience/expiry validation, key rotation, negative tests | Not implemented; keep local |
| Cross-tenant/domain access | Explicit context, deny-by-default authorization, isolation tests | Not implemented |
| Secret leakage | Secret manager, redaction, scanning, no secrets in Git | Policy documented |
| SSRF/metadata access | Egress allowlist, DNS/IP and redirect controls, deny metadata/private targets by default | Not implemented |
| Malicious provider response | Typed schema, size/time limits, safe errors | Partial |
| MCP tool abuse | Inventory, risk, scoped identity, output validation, human approval | Specified only |
| Prompt injection | Treat retrieved/tool output as untrusted data; constrained tools | Policy specified |
| Supply-chain compromise | Lockfiles, pinned actions, SBOM, dependency/container scans | Pending |
| Audit tampering | Append-only/protected audit store, correlation and retention | Not implemented |
| Unsafe writes | Read-only default; approval, idempotency, audit and rollback | No write endpoints |
| Availability/cost abuse | Rate limits, quotas, budgets, backpressure | Not implemented |

Do not expose API to untrusted networks until authentication and authorization are enforced. Do not enable provider writes until controls and tests exist. Production requires staging, restore, incident and rollback evidence.
