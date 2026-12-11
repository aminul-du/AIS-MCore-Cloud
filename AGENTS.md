# AGENTS.md — operating contract

## Authority
AIS-PRO (https://github.com/aminul-du/AIS-PRO) is the parent identity, governance and enterprise-architecture reference. This repository implements MCore; it does not redefine the parent constitution. Recheck upstream before releases and record source paths, commit SHAs, adoption status and deviations.

## Invariants
- Preserve domains `general-ai-agi`, `isolated-mcore`, `isolated-shorborno`. No implicit cross-domain data, identity, model, memory or tool transfer.
- Preserve governance records losslessly; version changes and archive superseded artifacts.
- Modular monolith first; isolated adapters behind typed, versioned contracts.
- Preserve provider-native capabilities, constraints and failure semantics. Never claim false feature parity.
- Read-only by default. Future privileged writes require authentication, authorization, policy, explicit human approval, idempotency, audit, reconciliation, rollback and negative tests.
- Agents and predictive models are advisory; they cannot approve their own privileged actions.
- Never commit credentials, tokens, private keys, customer data, tunnel secrets or sensitive production configuration.
- Never claim deployment, connectivity, recovery, compliance, certification or predictive accuracy without evidence.

## Engineering defaults
Python/FastAPI/Pydantic backend; standards-based HTML/CSS/TypeScript frontend; pytest, Ruff and mypy; pinned dependencies and CI actions. Keep development loopback-only. Fail closed on security-critical configuration. Health endpoints disclose no secrets.

## Workflow
Inspect sources and repository state; make safe reversible changes on feature branches; add tests and docs; run available checks; review diffs for secrets, unsafe defaults and domain leakage; update inventory/manifests; report commit, evidence, gaps and next milestone.

## Boundaries
Use ADRs for material architecture changes. Do not edit AIS-PRO from here. No production deployment, paid cloud resources, provider writes or direct main-branch development in foundation phase.

## Source-of-truth and navigation maintenance
- `docs/strategy/MCORE-2050-MASTER-STRATEGY.md` is the strategic source of truth, subordinate to AIS-PRO.
- `AGENTS.md` remains the concise operational instruction file; do not duplicate the entire strategy here.
- Material architecture changes require a versioned ADR.
- Keep `docs/INDEX.md` and `docs/FILE-MANIFEST.json` generated. Update them with `python scripts/update_repository_index.py`; verify with `--check`.
- Never rewrite Git history. Preserve superseded governance documents and record upstream AIS-PRO source SHAs.
- AIS-PRO network/port/tunnel rules apply to its reference deployment profile; generic adapters must remain provider/customer configurable.
