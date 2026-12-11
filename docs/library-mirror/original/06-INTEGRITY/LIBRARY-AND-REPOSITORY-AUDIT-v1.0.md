# AIS-MCore-Cloud Library & Git Repository Deep Audit v1.0

**Audit date:** 2026-12-11  
**Scope:** Library folder `/AIS-MCore-Cloud` and private Git repository `aminul-du/MCoreCloud-Unified-Kernel`  
**Method:** Library metadata/content search; GitHub repository metadata, branch comparison, tree and selected file review. Static audit only; not a penetration test or production acceptance test.

## 1. Executive result

The project has a useful GCM v1.0 foundation and an existing executable starter scaffold. Do not restart from an empty repository and do not restrict the next step to documentation only. Preserve the current feature branch and continue with additive, reviewable commits.

- GitHub repository: private; default branch `main`; connected account reports admin/push permissions.
- Working branch: `feature/gcm-v1.0-foundation`.
- Branch head observed: `9de03871e26b03d37bfb72e99a12914fbd351f49`.
- Main/base: `5dc23c7e7d1f8a404b7ce8a68c32f28887a76ce9`.
- Compare: feature branch 25 commits ahead, 0 behind; 24 changed files reported.
- Main was not modified by this audit.
- Branch protection was reported false; enable protection/rules before production collaboration.
- No production deployment or live provider connection is established by the reviewed artifacts.

## 2. Library inventory

The `/AIS-MCore-Cloud` folder contains seven organizational folders and 24 file entries (31 listed items total), including governance and architecture decisions; architecture blueprint, provider contracts and capability schema; interactive HTML Control Center prototype; OpenAPI YAML, example configuration and deployment runbook; threat model and MCP execution flow; delivery plans and test/acceptance criteria; PDF and DOCX outputs; ZIP engineering packages; SHA-256 manifests and changelogs.

The existing folder structure is sound: `00-GOVERNANCE`, `01-ARCHITECTURE`, `02-WEBSITE`, `03-ENGINEERING`, `04-SECURITY`, `05-ROADMAP`, `06-INTEGRITY`.

Preserve earlier strategic architecture and GCM v1.0 packages as versioned history. Do not overwrite or silently rename earlier baselines.

## 3. Consistency findings

### A — stale root README
The Library root README says Git is a minimal README-only baseline and no code was changed. This is stale relative to the current feature branch, which contains 25 commits and a service/CI scaffold. Update it in a new version; do not treat it as current repository status.

### B — branch naming
Use the verified working branch `feature/gcm-v1.0-foundation`. Do not use the inconsistent label `feature/mcore-gcm-v1.0-foundation`.

### C — integrity scope
The GCM package manifest reports 12 package artifacts, while the Library folder contains additional earlier baseline files, website artifacts and archive packages. These are different scopes, not necessarily a checksum error. Keep separate package manifests and a top-level project inventory; never imply the 12-file manifest covers the whole Library.

### D — duplicate/parallel deliverables
Earlier and later versions of README, OpenAPI, architecture, roadmap and checksum files coexist with two ZIP packages. Retain historical sets and add a canonical index marking each file current, superseded or historical. Do not delete until contents and provenance are reconciled.

## 4. Git branch and implementation review

The feature branch contains a FastAPI control-plane service and health/provider/inventory endpoints; provider-neutral API and capability documentation; a GET-only Ganeti RAPI adapter skeleton; Dockerfile and local Compose profile; CI workflow and six API tests; architecture, threat model, delivery plan, runbook and test criteria.

Positive controls observed:
- `main` is not modified by feature branch work.
- Compose binds the development API to loopback.
- Container runs non-root with read-only root filesystem, no-new-privileges and dropped Linux capabilities.
- Ganeti adapter permits fixed GET paths and requires HTTPS.
- Health reports `writes_enabled=false`.
- Inventory returns an empty not-configured result rather than fabricating live resources.
- Tests check read-only behavior and reject unknown providers.

## 5. Technical gaps requiring remediation

| Priority | Finding | Required remediation |
|---|---|---|
| P0 | API spec declares bearer auth, but reviewed FastAPI routes do not enforce authentication | Implement OIDC/JWT verification, issuer/audience checks, authorization dependencies and negative tests before network exposure |
| P0 | Ganeti adapter is not wired into provider registry/inventory flow | Add adapter lifecycle, typed mapping, health/freshness, timeout/retry policy and mock contract tests; remain disabled by default |
| P0 | Branch protection is disabled | Protect main/release branches; require PR review, passing checks and no force-push |
| P1 | CI compiles and runs pytest only | Add Ruff/type checks, dependency audit, secret scanning, YAML/OpenAPI validation, SBOM and container scanning |
| P1 | CI actions use major-version tags | Pin third-party actions to reviewed immutable commit SHAs and automate controlled updates |
| P1 | Dependabot config has an empty `package-ecosystem` value | Correct ecosystem entries or remove invalid config; validate configuration |
| P1 | Adapter has HTTPS validation but no explicit destination allowlist/egress enforcement | Restrict provider endpoints and egress; defend against SSRF/DNS rebinding and metadata endpoints |
| P1 | Test suite is small and API-focused | Add adapter transport, auth/tenant isolation, malformed response, timeout, TLS, rate-limit and audit-correlation tests |
| P2 | OpenAPI and runtime API are not fully aligned | Generate/validate schema from runtime and test contract drift in CI |
| P2 | No production deployment or restore evidence | Keep deployment blocked until staging, backup/restore, rollback, SLO and operational acceptance evidence exist |

## 6. Architecture and product boundaries

Retain the MCore design: MCore owns identity, policy, normalized inventory, orchestration intent, observability, intelligence, audit and operator experience; providers execute through isolated, capability-aware adapters. Ganeti is the first reference adapter and remains read-only. Proxmox, OpenStack, AWS, Google Cloud and Azure remain separate adapters; feature parity is never assumed. MCore AI Arena remains separate and integrates through authenticated APIs and scoped MCP tools.

Retain the previously proposed deployment intent as a target, not a current deployment claim: Bangladesh sovereign primary/data zone; AWS elastic application/GPU capacity; OCI portable execution/recovery; Google Cloud advanced AI/GKE/optional TPU; shared edge through Cloudflare/Akamai. Validate residency, cost, region availability, contracts and recovery design before selecting placements. No dual-writable primary databases.

AIgov Bangladesh and hack32 Sovereignty Cloud should be separately governed deployment/product profiles with distinct tenants, policy packs, data boundaries, key ownership, audit retention and deployment approvals. Reuse shared MCore services only through explicit APIs and scoped identities.

## 7. Recommended repository structure

Keep the current scaffold and evolve toward:

- `docs/governance/` — policy, OWASP adoption, RACI, inventory, exceptions
- `docs/architecture/` — system context, trust boundaries, deployment and data-flow maps
- `docs/gcm-v1.0/` — immutable release baseline and acceptance evidence
- `services/control-plane/` — API, identity, policy and resource registry
- `services/audit/` — audit events and evidence pipeline
- `services/mcp-gateway/` — tool registry, scope broker and MCP policy enforcement
- `adapters/ganeti/`, `adapters/proxmox/`, `adapters/openstack/`, `adapters/aws/`, `adapters/gcp/`, `adapters/azure/`
- `profiles/aigov-bangladesh/` — isolated policy and deployment profile
- `profiles/hack32-sovereignty-cloud/` — isolated sovereignty deployment profile
- `packages/contracts/` — canonical resource, capability and event schemas
- `infrastructure/dev/`, `infrastructure/staging/`, `infrastructure/production/` — environment-specific IaC, introduced only with approval
- `tests/unit/`, `tests/contract/`, `tests/integration/`, `tests/security/`, `tests/e2e/`

Do not split into many microservices prematurely. Keep a modular monolith and isolated adapter workers until operational scaling justifies service separation.

## 8. Delivery decision

1. Preserve GCM v1.0 and establish canonical document/index/version rules.
2. Adopt OWASP MCP framework with MCore extension policy and gap register.
3. Close P0 controls: authentication, adapter boundary, branch protection and security tests.
4. Complete read-only Ganeti vertical slice with mock and lab evidence.
5. Add audit/telemetry and read-only MCP tools.
6. Add policy evaluation, approval workflow and dry-run planning.
7. Build AIgov Bangladesh and hack32 profiles as isolated configurations and deployment evidence packs.
8. Only then consider controlled write operations and production rollout.

## 9. Audit limitations

This review inspected the Library listing and selected document snippets plus selected Git files and branch comparison. It did not download and byte-verify every ZIP/PDF/DOCX, run the code, execute CI, test a Ganeti lab, validate a live cloud account, or perform a penetration test. This is a static engineering audit, not security certification or production acceptance.