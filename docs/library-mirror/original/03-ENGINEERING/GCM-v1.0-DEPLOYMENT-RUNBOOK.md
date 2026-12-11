# Deployment and Rollback Runbook
Status: plan only. No GCM service or provider credentials are deployed.

## Preflight
Confirm host capacity, OS/runtime, network and storage; dedicated service identity; external secret manager; firewall allowlists; backup destination/retention/restore owner; monitoring; and isolation from existing MCore AI Arena services.

## Stages
1. Local development with mock provider.
2. Isolated staging and non-production database.
3. Ganeti read-only adapter with restricted credentials.
4. Security, load, restore and rollback tests.
5. Production change request and explicit owner approval.
6. Canary rollout and observation.
7. Expand only after evidence-based acceptance.

## Rollback
Stop only GCM workloads. Preserve other MCore services and data. Revert to the last tagged GCM release; restore GCM data only from verified backups when required; validate health; record evidence. Destructive commands require a reviewed change plan.

## Evidence
Source commit, build ID, SBOM, image digest, test/security reports, non-secret config version, deployment logs, health snapshot, backup/restore result, approval and rollback result.