# Provider Adapter Contract
Each adapter implements discover(), get_inventory(scope), get_health(), get_capabilities(), get_metrics(resource_ids, window), validate_action(action) and reconcile(job_id). execute_action() is disabled in the initial read-only release.

Capability states: supported, unsupported, preview, disabled_by_policy, requires_approval.
Normalized lifecycle: unknown, provisioning, running, stopped, degraded, failed, deleting, deleted. Preserve raw provider status as raw_status.

Every response carries provider, adapter_version, api_version, observed_at, source and correlation_id. Errors use code, safe message, retryable, operation, provider, correlation_id and occurred_at. Never return secrets or authorization headers.

## Ganeti v1.0
Read-only RAPI connectivity; cluster, node and instance inventory; health; CPU, memory and storage snapshots; sync freshness. Test using mocked API fixtures and an approved disposable lab cluster. Credentials must be restricted to read-only operations and stored outside source control.

## Later adapters
Proxmox, OpenStack, AWS, Google Cloud and Azure are separate implementations with independent conformance reports. Provider feature parity is not assumed.