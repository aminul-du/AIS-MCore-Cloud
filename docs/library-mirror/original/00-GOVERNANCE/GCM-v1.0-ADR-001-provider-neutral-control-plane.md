# ADR-001: Provider-Neutral Control Plane
Status: Accepted as v1.0 design baseline
Date: 2026-12-11

## Context
MCore must support private virtualization and multiple public cloud providers without binding its domain model or orchestration to one hypervisor.

## Decision
Use a provider-neutral domain model and versioned adapter contract. Provider-specific APIs and native IDs stay inside adapters and explicit reference fields. Ganeti is the first read-only reference adapter. MCore AI Arena remains a separate integration client/platform.

## Consequences
Consistent inventory, policy and UI; independent adapter tests; incremental provider onboarding. Trade-offs include capability normalization and ongoing adapter maintenance. Guardrails: explicit unsupported states, raw provider status retention, conformance tests and no lowest-common-denominator assumptions.