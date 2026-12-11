# AIS-PRO upstream governance snapshot — 2026-12-11

**Parent repository:** https://github.com/aminul-du/AIS-PRO  
**Latest commit returned by GitHub during this review:** `a50a3127e9d3d1773c67991b91d1c28729812061` (2026-11-20T14:29:21Z)  
**MCore Constitution v1.0:** `e2c8cb7f6f7de27e4421721a5e5fe6900d2eef0e`  
**MCore strategy/routing commit:** `5515ef87419b4a1e55fc331d6eaf1cd9d99bf8ac`  
**Network/SSL correction:** `38a727d7771cc569c9530b278658012a39034dd3`

## Upstream structure observed
The reviewed AIS-PRO tree includes root governance files (`IDENTITY.md`, `MASTER_STRATEGY.md`, `GEMINI.md`, `PORTS.md`), `specs/`, `architecture/`, `research/`, `startup/`, `labs/`, `sandbox/`, `shorborno-pmics-lab/`, `systemd/`, `systemd-managed/`, `.github/workflows/` and scripts.

## Authority and inherited rules
- AIS-PRO is the canonical parent source for identity, enterprise architecture, governance and the MCore Multi-Cloud Constitution. MCore Cloud is a child implementation repository.
- Preserve the three domain scopes: `general-ai-agi`, `isolated-mcore`, `isolated-shorborno`. Do not transfer identity, memory, data or tool authority across scopes implicitly.
- Preserve the lifecycle: Draft/Sandbox → Verified Specification → Staging → Controlled Production → Archived.
- Preserve quantization: `L0-Lossless`, `L1-Semantic-Lossless`, `L2-Bounded-Lossy`. Identity, governance, ADRs, policy and audit evidence must remain lossless.
- AIS-PRO specifies its own reference-fabric IPAM, fault domains, ports, Cloudflare tunnel separation, edge ingress and systemd lifecycle. These are binding when deploying that AIS-PRO reference fabric; they are not silently generalized to all external customer/provider environments.
- The parent README requires provenance, frontmatter, zero-secret persistence and source traceability.

## Important implementation implications for MCore
1. Maintain an explicit AIS-PRO deployment profile containing parent network/port/tunnel conventions; keep generic provider profiles independent.
2. Add metadata/frontmatter and source provenance to governance-grade documents.
3. Preserve parent source SHAs and review dates; refresh this snapshot whenever AIS-PRO advances.
4. Do not copy parent secrets, environment files, tunnel credentials, host-specific state or production customer data.
5. Do not change AIS-PRO from this repository. Parent changes require their own owner-controlled review and commit.

## Review limitation
This snapshot verifies the latest commit returned by the repository commits endpoint and inspected the parent README, MCore Constitution v1.0 and repository tree. It is not a byte-for-byte archival mirror of every AIS-PRO file or a legal/security certification. Re-run upstream comparison before release.
