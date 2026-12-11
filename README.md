# AIS-MCore-Cloud

**A provider-neutral, governance-first cloud control plane.**

AIS-MCore-Cloud is the dedicated engineering implementation of MCore under the higher-level governance and architecture authority of [AIS-PRO](https://github.com/aminul-du/AIS-PRO).

## Architecture principles

- Modular monolith first; isolated provider adapters and versioned contracts.
- Provider-native capabilities are preserved; portability does not mean false feature parity.
- Read-only by default. Privileged infrastructure changes require authentication, policy evaluation, explicit human approval, idempotency, audit, reconciliation and rollback planning.
- Domain isolation, provenance, lossless governance records and human accountability are mandatory.
- No production deployment or provider connectivity is implied by this repository scaffold.

## Status

Initial repository foundation. See [`AGENTS.md`](AGENTS.md), [`docs/strategy/MCORE-2050-MASTER-STRATEGY.md`](docs/strategy/MCORE-2050-MASTER-STRATEGY.md), and [`docs/architecture/decisions/ADR-0001-modular-monolith.md`](docs/architecture/decisions/ADR-0001-modular-monolith.md).

## Quick start

The initial API foundation is Python/FastAPI. See [`services/control-plane/README.md`](services/control-plane/README.md) for local development instructions.

## Governance

AIS-PRO is the parent governance reference. Adopted source revisions and implementation traceability are recorded under `docs/governance/`. Never commit credentials, customer data, private keys or sensitive operational configuration.

## License

No license has been selected yet. Until an owner-approved license is added, all rights are reserved; do not assume this repository grants reuse or redistribution rights.
