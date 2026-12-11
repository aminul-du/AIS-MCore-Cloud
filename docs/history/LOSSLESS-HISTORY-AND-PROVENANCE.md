# Lossless history and provenance policy

**Scope:** AIS-MCore-Cloud repository and its adopted AIS-PRO references.  
**Classification:** L0-Lossless for identity, governance, strategy approvals, ADRs, security decisions, audit evidence and release provenance.

## Git history preservation
- Never rewrite, squash, force-push, delete or amend accepted governance history.
- Build changes as additive commits on feature branches; use pull requests to propose changes to main.
- Do not delete superseded strategy, ADR, policy or audit documents. Mark them superseded and link the replacement.
- Keep source commit SHAs, file paths, dates, owners, status and rationale for imported/adopted upstream rules.
- A generated file manifest records SHA-256 for the current tracked working-tree files. It is a snapshot, not a substitute for Git history, signed releases or an external append-only evidence store.
- GitHub commit history is preserved by normal append-only commits; this policy does not claim immutable/WORM storage.

## AIS-PRO inheritance
AIS-PRO remains the parent source. Store source references and commit SHAs, not an uncontrolled copy of the whole parent repository. Refresh the upstream snapshot on material parent changes and before release. Record conflicts; never silently reconcile or overwrite.

## Content integrity
- Governance-grade content is lossless; summaries must link to full source.
- Any normalization, translation or compression must be a separately versioned derivative and must not replace the source.
- Verify generated SHA-256 manifests in CI. For long-term assurance, add signed release attestations and independent immutable evidence storage after keys and custody are approved.
- Public repository means all committed history is public. Rotate any exposed secret; deleting the current file is insufficient.

## Known limitations at initial foundation
This policy does not prove every prior file/archive in the user's Library or AIS-PRO was byte-verified. It records the current repository snapshot and preserves future history from this point. Historical repository-wide secret scanning and signed commit enforcement remain outstanding controls.
