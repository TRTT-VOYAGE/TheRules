

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# Six-Repository Owner Trigger Evidence Snapshot — Reusable Template

**Owner Trigger batch:** `T-<batch-id>`
**Programme scope:** <bounded batch objective>
**Observed at (UTC):** <ISO-8601 timestamp>
**Prepared by:** <actor>
**Master PR / evidence ledger:** <URL>
**Snapshot status:** DRAFT / COMPLETE / PARTIAL
**Important:** A missing result is NOT VERIFIED, not PASS and not automatically zero.

## 1. Repository identity and permission

| Repository | Owner | Visibility | Default branch | Archived | GitHub API permission | Effective programme authority |
|---|---|---|---|---|---|---|
| <repo-1> | <owner> | <public/private> | <branch> | <yes/no/unknown> | <permission/unknown> | <read-only/scoped-write/blocked> |
| <repo-2> | <owner> | <public/private> | <branch> | <yes/no/unknown> | <permission/unknown> | <read-only/scoped-write/blocked> |
| <repo-3> | <owner> | <public/private> | <branch> | <yes/no/unknown> | <permission/unknown> | <read-only/scoped-write/blocked> |
| <repo-4> | <owner> | <public/private> | <branch> | <yes/no/unknown> | <permission/unknown> | <read-only/scoped-write/blocked> |
| <repo-5> | <owner> | <public/private> | <branch> | <yes/no/unknown> | <permission/unknown> | <read-only/scoped-write/blocked> |
| <repo-6> | <owner> | <public/private> | <branch> | <yes/no/unknown> | <permission/unknown> | <read-only/scoped-write/blocked> |

## 2. Default-branch commit evidence

| Repository | Branch | Exact commit SHA | Observation time (UTC) | Commit URL | Status |
|---|---|---|---|---|---|
| <repo> | <branch> | <full SHA> | <ISO-8601> | <URL> | VERIFIED / NOT VERIFIED / INACCESSIBLE |

## 3. Open pull requests

| Repository | Count returned | Search query / time | PR references | Status |
|---|---:|---|---|---|
| <repo> | <integer or UNKNOWN> | <query and UTC time> | <URLs or none returned> | COMPLETE / PARTIAL / NOT VERIFIED |

## 4. Open issues

| Repository | Count returned | Search query / time | Issue references | Status |
|---|---:|---|---|---|
| <repo> | <integer or UNKNOWN> | <query and UTC time> | <URLs or none returned> | COMPLETE / PARTIAL / NOT VERIFIED |

## 5. Commit status contexts

| Repository | Exact SHA | Context count | Context name/state/target URL | Conclusion |
|---|---|---:|---|---|
| <repo> | <full SHA> | <integer> | <all returned contexts; or “none returned”> | PASS only with explicit passing evidence / FAIL / NOT VERIFIED |

## 6. Work scope and dependency record

| Work Unit ID | Owning repository | Authorized paths/actions | Dependency IDs | Acceptance condition | Current status |
|---|---|---|---|---|---|
| <unit-id> | <repo> | <exact path/action scope> | <IDs or none> | <observable result> | <status> |

## 7. Evidence ledger

| Evidence ID | Evidence type | Exact source / URL | Commit SHA or timestamp | What it proves | What it does not prove |
|---|---|---|---|---|---|
| <evidence-id> | metadata / commit / PR / issue / status / test / review | <URL> | <SHA/time> | <bounded claim> | <limits> |

## 8. Reconciliation and sign-off

- Repository rows expected: <N>
- Repository rows captured: <N>
- Inaccessible repositories: <N and names>
- Missing fields: <list>
- Scope/permission violations: <list or none observed>
- Stale evidence: <list or none observed>
- Tests run: <commands and exact results; otherwise NOT TESTED>
- Independent review: <reviewer/evidence or NOT TESTED>
- Owner decision: WAITING FOR OWNER / APPROVED / REJECTED
- Next safe action: <one bounded action>

**Counting rule:** Do not combine Programme Trigger, Owner Trigger and Child Work Unit counters. Planned, inspected, implemented, tested, PR-ready, merged and verified are separate states. A PR is not a merge; a merge is not post-merge verification.

**Truth rule:** No status is PASS without an explicit passing result. Empty checks, missing files, inaccessible repositories, incomplete pagination and undocumented runtime edges must be labelled honestly.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
