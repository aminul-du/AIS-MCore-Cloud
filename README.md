# AIS-MCore-Cloud

**A provider-neutral, governance-first cloud control plane.**

AIS-MCore-Cloud is the dedicated engineering implementation of MCore under the parent identity, governance and enterprise-architecture authority of [AIS-PRO](https://github.com/aminul-du/AIS-PRO).

## Start here
1. [Repository index and dynamic table of contents](docs/INDEX.md) — generated from the repository tree.
2. [MCore 2050 Master Strategy](docs/strategy/MCORE-2050-MASTER-STRATEGY.md) — strategic source of truth, subordinate to AIS-PRO.
3. [AGENTS.md](AGENTS.md) — concise operational instructions for Copilot and coding agents.
4. [ADR-0001: Modular monolith](docs/architecture/decisions/ADR-0001-modular-monolith.md) — current architecture decision.
5. [AIS-PRO governance inheritance](docs/governance/AIS-PRO-GOVERNANCE-INHERITANCE.md) and [upstream snapshot](docs/governance/AIS-PRO-UPSTREAM-SNAPSHOT-2026-12-11.md).
6. [Lossless history and provenance policy](docs/history/LOSSLESS-HISTORY-AND-PROVENANCE.md).
7. [SHA-256 file manifest](docs/FILE-MANIFEST.json) — generated integrity snapshot.
8. [Threat model](docs/security/THREAT-MODEL-v1.0.md), [deployment status](docs/deployment/DEPLOYMENT-STATUS.md), and [latest audit report](docs/reports/REPOSITORY-AUDIT-AND-CONTINUATION-v1.1.md).

## Architecture invariants
- Modular monolith first; isolated provider adapters and typed, versioned contracts.
- Provider-native capabilities, constraints and failure semantics remain visible; portability is not false feature parity.
- Read-only by default. Privileged infrastructure changes require authentication, authorization, policy, explicit human approval, idempotency, audit, reconciliation, rollback and negative tests.
- AIS-PRO domain isolation, provenance, lossless governance records and human accountability are mandatory.
- AIS-PRO reference-fabric IPAM, ports and tunnel rules are scoped to that deployment profile, not generalized to every customer/provider.
- No production deployment or provider connectivity is implied by this scaffold.

## Quick start
See [control-plane development instructions](services/control-plane/README.md). The API is local-only; authentication and tenant authorization are not implemented. Do not expose it to untrusted networks.

## Dynamic repository navigation
The GitHub Actions workflow `repository-index-sync` regenerates `docs/INDEX.md` and `docs/FILE-MANIFEST.json` after changes to `main` or `feature/**`. Run locally with:

```bash
python scripts/update_repository_index.py
python scripts/update_repository_index.py --check
```

The manifest hashes tracked files except itself and the generated index. It is a current-tree integrity snapshot, not a replacement for Git history, signed commits or immutable evidence storage.

## Current status
Foundation only. No production identity, tenant authorization, live provider adapters, MCP gateway, autonomous operations, high availability or cloud deployment is claimed. See [deployment status](docs/deployment/DEPLOYMENT-STATUS.md).

## License
No license has been selected yet. Until an owner-approved license is added, all rights are reserved; do not assume this repository grants reuse or redistribution rights.
