# AIS-MCore-Cloud MCP Governance Adoption Profile v1.0

**Status:** Proposed internal policy baseline  
**Effective date:** 2026-12-11

## Decision
Adopt the OWASP MCP Governance & Risk Framework v1.0 as the primary external reference for MCP inventory, classification, risk scoring, ownership, review and minimum governance. This is not an MCore certification or a substitute for applicable law or regulation.

Reference: https://github.com/OWASP/OWASP-MCP-Governance-and-Risk-Project/blob/main/mcp-governance-risk-framework-v1.0.md

## Non-negotiable rules
1. No named owner, no MCP approval.
2. No attributable audit trail, no production use.
3. No documented data/action scope, no access.
4. No secrets or production credentials in Git, logs, prompts or model context.
5. Write-capable tools require authorization, policy, approval, idempotency, audit and reconciliation.
6. Agent recommendations never authorize infrastructure actions.
7. Separate read and write capabilities wherever practical.
8. Preserve provider-native limitations; do not imply false feature parity.

## Admission inventory
Record immutable server/tool version and source, business and technical owners, purpose, data classes, tenant scope, allowed actions, transport, authentication, authorization, secret references, dependencies, SBOM, vulnerabilities, risk tier, rationale, approval, review date, incident contact and decommission plan.

Assess data sensitivity, action capability, identity scope, exposure, vendor trust, auditability, reversibility and blast radius. Do not average away critical risk factors.

## MCore extensions
Require tenant/context isolation, schema validation and provenance for tool outputs, bounded agent authority, read-only defaults, dry runs, fresh-state checks, explicit approvals, idempotency, fencing, secret-manager integration, egress allowlists, supply-chain verification, quotas, residency controls and tested recovery.

## Separate deployment profiles
AIgov Bangladesh and hack32 Sovereignty Cloud require distinct tenants, policy packs, data boundaries, key ownership, audit retention and deployment approvals. Do not imply government approval or merge trust domains without formal authority.

## Production gates
Require least privilege, negative tests, correlated audit records, dependency/image/SBOM/secret checks, rate limits, egress controls, incident response, revocation, rollback, restore evidence, residency review and human approval for consequential writes.

**Policy status:** Proposed baseline pending named owner and formal organizational approval.