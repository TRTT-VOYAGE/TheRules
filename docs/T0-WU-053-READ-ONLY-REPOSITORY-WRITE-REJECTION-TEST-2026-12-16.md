# T-0/WU-053 — Read-Only Repository Write-Rejection Test

**Status:** TESTED — offline synthetic policy tests passed locally.  
**Owner batch:** `T-0`  
**Child Work Unit:** `WU-053`  
**Dependency:** WU-051 least-privilege repository access policy.  
**Date:** 2026-12-16

## Objective

Verify that the five repositories classified READ-ONLY by the existing WU-008/WU-051 six-repository authorization boundary reject proposed write operations, even when a synthetic grant object is supplied. This is a policy simulation only; it does not call GitHub or attempt a real write.

## Exact read-only target set

1. `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`
2. `TRTT-VOYAGE/ABU-TAHER`
3. `TRTT-VOYAGE/TRTT-CLIENTFLOW`
4. `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`
5. `TRTT-VOYAGE/GitHub-SEO-Spider-Web-`

This is the five-repository read-only subset of the six inspected repositories, not proof of the complete 104-repository inventory.

## Test implementation

The standard-library-only test suite is `scripts/test_read_only_write_rejection.py`. Its deterministic reference evaluator returns a denial for any write action targeting a read-only repository before considering a supplied grant. Unknown repositories default to deny without an explicit exact-scope grant.

Write actions exercised:
- `create_branch`
- `create_file`
- `update_file`
- `create_pull_request`
- `merge_pull_request`
- `deploy`

Additional negative cases cover an attempted grant override, unknown repository without a grant, missing Owner approval, repository/action scope mismatch, invalid repository input and unsupported action.

## Local offline execution evidence

Command: `python scripts/test_read_only_write_rejection.py`

Result: **PASS — 6 tests passed, 0 failures, 0 errors.**

The six tests include a matrix over all five read-only repositories and all six write actions (30 denial combinations), plus five additional fail-closed cases. The suite uses synthetic inputs only. No GitHub API write, repository mutation, branch creation, commit, PR, merge or deployment was attempted.

## Acceptance and boundaries

- **PASS:** all five named read-only repositories reject all six proposed write actions in the synthetic matrix.
- **PASS:** a supplied synthetic grant cannot override the read-only classification.
- **PASS:** unknown repository, missing Owner approval, mismatched action scope, invalid input and unsupported action fail closed.
- **NOT TESTED:** live GitHub App permission enforcement, connector-side authorization, race/concurrency behaviour, the remaining 98 repositories, and production Spider Web dispatch.
- **NOT VERIFIED:** the full current 104-repository inventory and its live permission state.
- **BLOCKED:** cross-repository writes remain prohibited under the current Owner authorization contract.

The test is a reference policy model, not an installed security boundary. Production enforcement must independently verify actual grants and Owner approvals before every write-capable operation.

## Change boundary

Only TheRules documentation and the offline test source were added to the existing T-0 PR branch. No read-only repository was modified. No GitHub Actions workflow was added or invoked for this programme. The PR remains subject to Owner review and merge.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
