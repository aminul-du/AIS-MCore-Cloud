# MCore GCM v1.0 Architecture
## Logical flow
Operator / AI Agent -> Control Center / MCP -> Identity, RBAC/ABAC and Policy -> Versioned Control Plane API -> Orchestrator and Job Manager -> Provider Registry -> Ganeti / Proxmox / OpenStack / AWS / Google Cloud / Azure adapters -> Provider APIs -> Normalized Inventory and Telemetry -> Freshness/Quality Validation -> Dashboard and Predictive Rules -> Explainable Alerts and Reports. All privileged requests, decisions and outcomes feed append-only Audit and Evidence.

## Layers
1. Experience: responsive accessible web console.
2. Edge/identity: TLS, SSO/OIDC, service identities, tenant isolation, rate limits.
3. API/MCP: versioned REST API and scoped tool facade.
4. Policy/orchestration: RBAC/ABAC, approvals, idempotency, durable jobs, reconciliation.
5. Adapter plane: isolated least-privilege connectors with explicit capability descriptors.
6. Data: PostgreSQL system of record, Redis ephemeral cache/queue, object storage for evidence.
7. Intelligence: deterministic rules first; statistical/ML models only after telemetry quality baselines.
8. Platform: CI, SBOM, secrets management, observability, backups and rollback.

## Canonical resources
Provider, ProviderAccount, RegionOrZone, Cluster, Host, Workload, Network, StoragePool, Image, CapacitySnapshot, MetricSample, Alert, ChangeRequest, Approval, Job, AuditEvent, Prediction and Policy.

Every observed resource includes MCore UUID, provider, provider_native_id, tenant_id, source, observed_at, freshness, lifecycle_state and schema_version.

## Invariants
Provider-specific IDs and statuses remain available but do not leak into shared business logic. Unsupported capabilities are explicit. Provider failure is isolated. Stale data is visibly marked. Mutations require fresh state validation, policy evaluation, approval, idempotency, audit and post-action reconciliation. Predictive output is advisory and explainable. Ganeti is the first adapter, not a permanent dependency.