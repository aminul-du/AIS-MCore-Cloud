# ADR-0001: Modular monolith with isolated provider adapters

- Status: Accepted initial direction; superseded only by a later approved ADR.
- Date: 2026-12-11
- Context: Early microservices would add deployment, observability, security and operational complexity before domain boundaries and traffic patterns are proven.
- Decision: Begin with a modular monolith. Keep domain modules, persistence boundaries, interfaces and provider adapters explicit. Adapters implement versioned contracts and are independently unit/contract tested. Preserve provider-specific semantics.
- Consequences: One deployable application simplifies local operations; tests and boundaries must prevent coupling. Extract services only with measured evidence and a new ADR.
- Alternatives: Immediate microservices (premature); provider-specific standalone products (duplicates governance); lowest-common-denominator API (hides native capability).
- Security: Read-only default. Future writes require auth, authorization, policy, explicit approval, idempotency, audit, reconciliation, rollback and negative tests.
- Review triggers: team ownership split, independent scaling, fault isolation, SLO evidence or deployment constraints.
