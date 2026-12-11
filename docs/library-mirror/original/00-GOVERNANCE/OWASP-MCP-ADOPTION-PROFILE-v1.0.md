# AIS-MCore-Cloud MCP Governance Adoption Profile v1.0

**Status:** Proposed internal policy baseline  
**Effective date:** 2026-12-11  
**Applies to:** MCore control plane, AI agents, MCP hosts/clients/servers, provider adapters, AIgov Bangladesh profile, and hack32 Sovereignty Cloud profile.

## 1. Decision

Adopt the OWASP MCP Governance & Risk Framework v1.0 as the primary external reference for MCP inventory, classification, risk scoring, ownership, review, and minimum governance. It is not an MCore certification, a complete cloud-security standard, or a substitute for applicable Bangladesh law, contracts, or sector regulation.

References:
- https://github.com/OWASP/OWASP-MCP-Governance-and-Risk-Project/blob/main/mcp-governance-risk-framework-v1.0.md
- https://github.com/OWASP/OWASP-MCP-Governance-and-Risk-Project/blob/main/framework-mapping.md
- Reviewed framework blob SHA-1 at adoption: `e4766bede74a39c059162fbd80e493a8467071e1`

Pin the reviewed source revision in the evidence register and re-review upstream changes before adopting later revisions.

## 2. Non-negotiable MCore rules

1. No named owner, no MCP approval.
2. No attributable audit trail, no production use.
3. No documented data and action scope, no access.
4. No periodic review, no enterprise deployment.
5. No unapproved/shadow MCP server in managed environments.
6. No secrets, tokens, private keys, customer data, or production credentials in Git, build logs, prompts, or model context.
7. No write-capable tool unless authorization, policy, approval, idempotency, audit, and reconciliation controls are demonstrated.
8. Predictive or agent recommendations are advisory; they never authorize infrastructure actions.
9. Separate read and write capabilities wherever practical.
10. Provider-native capabilities and limitations must be preserved; normalized APIs must not imply false feature parity.

## 3. Risk classification and admission

Use OWASP Tier 0–4 as the starting point. Classify each server and exposed tool by the highest-risk capability. Reclassify after a tool, permission, data scope, endpoint, dependency, or deployment change.

Record at minimum: MCP host/client/server/tool and immutable version/source; named business and technical owners; purpose, data classes, tenant scope and allowed actions; transport, exposure, authentication and authorization; secret references (never values); dependencies, SBOM, vulnerability and provenance evidence; tier, eight-factor score, critical-factor floor and rationale; approval, exceptions, review date, logs, incident contact and decommission plan.

Retain OWASP's eight dimensions: data sensitivity, action capability, identity scope, exposure, vendor trust, auditability, reversibility, and blast radius. Do not average away a critical factor. Record uncertainty and evidence gaps explicitly.

## 4. MCore extensions beyond OWASP

| Extension | Required MCore control |
|---|---|
| Tenant/context isolation | Tenant-bound identity, retrieval filters, context separation, cross-tenant negative tests |
| Tool output safety | Schema validation, provenance, untrusted-output labeling, injection-aware handling |
| Agent authority | Separate planning from execution; scoped capabilities; bounded tool chains; kill switch |
| Infrastructure execution | Read-only default; dry-run; fresh-state check; explicit approval; idempotency; fencing; reconciliation |
| Secrets | External secret manager, short-lived credentials, rotation, redaction and access logging |
| Network/SSRF | Egress allowlists, DNS/IP validation, private-address blocking where appropriate, metadata-service protections |
| Supply chain | Lockfiles, SBOM, CVE scanning, pinned actions/images, provenance and artifact verification |
| Abuse/cost | Per-tenant quotas, rate limits, concurrency ceilings, budgets and anomaly alerts |
| Data residency | Data classification, residency labels, approved placement policy, transfer register and deletion evidence |
| Resilience | Tested backups, restore evidence, workload-specific RTO/RPO, recovery runbooks and fail-closed behavior |

## 5. Deployment profiles

### AIS-MCore-Cloud core
Owns shared identity, policy decision points, normalized inventory, audit, provider registry, adapter contracts, observability, workflow state, and operator experience. Provider adapters execute only declared and tested capabilities.

### AIgov Bangladesh profile
A separately governed policy, assurance, research and evidence profile. It may consume MCore identity, policy, risk, audit and reporting services through scoped APIs. Do not describe it as government-approved or nationally authoritative without formal mandate and authorization. Keep policy packs, datasets, tenants, roles and evidence boundaries distinct.

### hack32 Sovereignty Cloud profile
A separately governed sovereign deployment profile with its own tenant boundary, residency labels, key ownership, administrator separation, network controls, backup/restore policy, audit retention, provider allowlist and deployment evidence. It may reuse MCore components but must not inherit unrestricted access to AIgov Bangladesh data or other tenants.

These are profiles within the MCore ecosystem, not permission to merge all workloads or data into one trust domain.

## 6. Production hard gates

Production use is prohibited until applicable gates pass: named owner and approved use case; data/action scope and risk decision; authentication, tenant isolation, least privilege and negative tests; actor/agent/server/tool/action/request audit correlation; dependency, image, SBOM, secret and configuration checks; rate limits, timeouts, egress and abuse controls; incident response, revocation, rollback and recovery procedures; backup restore and DR evidence; data residency and third-party review; human approval for consequential writes; release evidence, version, checksum and change approval.

Exceptions require written rationale, compensating controls, expiry date, accountable risk owner, and explicit approval. No exception may silently enable production writes.

## 7. Review cadence

- On every material tool, permission, dependency, data-scope, transport or deployment change.
- At least quarterly for high/critical-risk integrations and at least annually for low-risk integrations, unless stricter rules apply.
- Immediately after an incident, material vulnerability, ownership change or suspected credential exposure.

## 8. Evidence and change control

Store inventory, risk decisions, exceptions, test reports, SBOMs, audit samples, restore evidence and approvals in versioned, access-controlled records. Never commit secrets or regulated production data. Preserve prior approved versions; create a new version for every material policy revision.

**Policy status:** Proposed internal baseline pending named owner and formal organizational approval.