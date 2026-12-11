# MCore GCM v1.0 — Golden Control Plane
Status: engineering foundation; not production deployed.
Repository: aminul-du/MCoreCloud-Unified-Kernel
Base: main @ 5dc23c7e7d1f8a404b7ce8a68c32f28887a76ce9
Branch: feature/gcm-v1.0-foundation

## Mission
Build MCore's provider-neutral infrastructure control plane. MCore owns identity, policy, normalized inventory, orchestration intent, observability, intelligence, audit and operator experience. Providers execute infrastructure operations.

## Provider roadmap
Ganeti (first reference adapter), Proxmox, OpenStack, AWS, Google Cloud and Azure. Each adapter must pass the same contract suite. Feature parity is never assumed.

## v1.0 boundary
Provider registry and capability discovery; normalized inventory and health; Ganeti read-only RAPI adapter; versioned API and read-only MCP tools; freshness-aware telemetry and explainable predictive rules; audit, policy and deployment foundations. Mutations remain disabled until approval, idempotency, audit and reconciliation gates pass.

## Integration boundary
MCore AI Arena is a separate platform. Integrate through authenticated APIs and scoped MCP tools; do not couple the control plane to Arena internals.

## Safety
No provider credentials in Git. First provider connection is read-only. No production writes, migration, failover, tunnel changes or production cutover without explicit change approval. Predictions are advisory and never authorize operations.