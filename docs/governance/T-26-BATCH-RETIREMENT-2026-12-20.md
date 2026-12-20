# T-26 Batch Retirement Record

![T-26 batch retirement proposal: 63 merged, 17 closed without merge, zero open; historical manifest preserved.](assets/t26-batch-retirement.svg)

**Record status:** PROPOSED — pending repository review and merge  
**Batch ID:** `T26-2026-12-19`  
**Observed:** 2026-12-20  
**Historical repository identifier:** `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB`  
**Canonical repository:** `TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY`  
**Canonical repository ID:** `1491147427`

## 1. Retirement decision

This record proposes retiring batch `T26-2026-12-19` as **RETIRED — NO FURTHER MERGES**. If this record is merged, the batch must no longer authorize a merge, PR reopening, PR revival, or new candidate.

The historical manifest remains an immutable record of the original authorization. Its repository name, pinned PR numbers, branches, and head SHAs must not be rewritten merely to make the old authorization appear current.

## 2. Verified closure snapshot

The 80 PR entries pinned by the original batch manifest were reconciled against the live pull-request records on 2026-12-20:

- **63** merged.
- **17** closed without merge.
- **0** remain open.
- **0** remain eligible for action under this batch.

The 17 closed-unmerged entries are closed historical work. They must not be reopened or revived under this authorization.

## 3. Authorization boundary

- The original authorization applies only to its exact historical batch definition.
- A repository rename or redirect does not transfer, renew, or broaden that authorization.
- No new PR, branch, head SHA, or repository may be added to the retired batch.
- No remaining or future merge may rely on this batch ID.
- Any future batch requires a new, explicit, bounded Owner authorization with canonical repository identity, exact PR number, branch, head SHA, base, merge method, expiry, required evidence, and human-review conditions.

## 4. Controller remediation — not implemented by this record

The following are proposed requirements for a separately authorized controller change:

1. Hard-reject batch ID `T26-2026-12-19`.
2. Fail closed on repository identity mismatch; do not repair an old manifest by changing only its repository name.
3. Require exact PR number, branch, head SHA, base, merge method, expiry, and all required evidence for any future batch.
4. Reject closed or draft PRs and any candidate whose current state differs from its authorization.
5. Preserve required human reviews, GitHub permissions, branch protections, and all applicable governance restrictions.
6. Never treat a successful workflow conclusion as proof that a PR was merged.

No controller code, workflow, repository setting, permission, branch protection, or batch manifest is changed by this documentation proposal.

## 5. Evidence and limitations

The closure figures are a point-in-time audit of the 80 PR entries in the original manifest. They do not establish current branch protection, runtime correctness, or the safety of future controller executions.

No tests or manual workflow dispatches were run by the assistant. The Owner-approved exception permits the automatic `Repository Quality` workflow (`.github/workflows/quality.yml`) on this PR's open event and the single synchronize event caused by adding this SVG preview. No other workflow, manual dispatch, controller change, merge, or production action is authorized by this exception.

## 6. Historical references

- Original batch manifest: `control_plane/auto_merge_batch.json`
- Original gate implementation: `control_plane/auto_merge_gate.py`
- Canonical repository: https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY

**Decision requested:** review and merge this retirement record through the repository's normal governance process. Until merged, this file remains a proposal and does not itself mutate or disable the controller.
