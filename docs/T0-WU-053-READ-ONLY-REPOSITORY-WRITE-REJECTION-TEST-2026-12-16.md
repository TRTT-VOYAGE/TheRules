# T-0/WU-053 — Read-Only Repository Write-Rejection Test

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

**Status:** TESTED — offline synthetic exact-scope authorization tests passed locally.  
**Owner batch:** `T-0`  
**Child Work Unit:** `WU-053`  
**Dependency:** WU-051 least-privilege repository access policy.  
**Date:** 2026-12-16

## Objective

Verify that repositories remain default-deny until a complete, verified, exact-scope Owner grant exists. A repository formerly classified READ-ONLY may pass the reference evaluator only when its individual grant proves repository identity, inventory evidence, GitHub App installation scope, Owner approval evidence, allowed action, exact path, feature branch, current base SHA, expiry, revocation and one-time consumption state. This is a synthetic reference model only; it does not call GitHub or attempt a real write.

## Default-deny target set

1. `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`
2. `TRTT-VOYAGE/ABU-TAHER`
3. `TRTT-VOYAGE/TRTT-CLIENTFLOW`
4. `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`
5. `TRTT-VOYAGE/GitHub-SEO-Spider-Web-`

These are the five repositories in the existing six-repository evidence boundary that were previously classified READ-ONLY. This list is not the complete 104-repository inventory.

## Allowed synthetic grant actions

- `create_branch`
- `create_file`
- `update_file`
- `create_pull_request`

The evaluator permanently rejects `merge_pull_request` and `deploy`, even if a malicious fixture attempts to list them in a grant. Default-branch writes, force-push and branch deletion are not supported grant actions.

## Exact grant requirements

The reference evaluator requires immutable approval identity, Owner batch/Child Trigger, one exact repository, a nonempty action allowlist, exact non-wildcard file paths, exact non-default feature branch, 40-character lowercase base SHA, change-scope ID, policy version, verified Owner approval, verified inventory evidence, verified App installation-scope evidence, evidence references, approval/expiry timestamps, revocation state and unconsumed status.

Missing, false, stale, expired, revoked, consumed, mismatched, wildcard or traversal input fails closed.

## Local offline execution evidence

Command: `python scripts/test_read_only_write_rejection.py`

Result: **PASS — 16 unittest methods, 0 failures, 0 errors.** The suite includes:
- 30 default-deny combinations across five repositories and six write actions.
- Exact-scope positive cases for the four permitted preparation actions.
- Negative cases for missing Owner approval, unverified inventory/App installation, repository/action mismatch, path escape/wildcard, default branch, stale/malformed SHA, malformed action types, expiry, revocation, replay, merge and deploy.

The test uses synthetic inputs only. No GitHub API write, repository mutation, branch creation, commit, PR, merge or deployment was attempted.

## Acceptance and boundaries

- **PASS:** the offline evaluator allows only exact, verified preparation grants and denies default/unsafe requests.
- **PASS:** Owner-only merge and deploy remain rejected.
- **NOT TESTED:** live GitHub App permission enforcement, actual installation selection, branch protection, trusted Owner identity verification, cryptographic signatures, concurrency/race handling, production Spider Web dispatch, and API quota behaviour.
- **NOT VERIFIED:** complete current 104-repository inventory, all 104 App installation grants, and all 104 branch-protection states.
- **BLOCKED:** cross-repository writes remain blocked until the Owner completes the activation gates and verified per-repository grants exist.

The test is a reference policy model, not an installed security boundary. Production enforcement must independently verify actual grants and Owner approvals before every write-capable operation.

## Change boundary

Only TheRules documentation and the offline test source were updated on the existing T-0 PR branch. No GitHub App settings or permissions were changed; no other repository was modified. No GitHub Actions workflow was added or invoked for this programme. The PR remains subject to Owner review and merge.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
