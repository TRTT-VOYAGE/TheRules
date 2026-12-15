

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-17 Repository Passport Verification — Batch 10

**Date:** 2026-12-14
**Scope:** Historical inventory entries #44–#49 from the canonical pre-portal archive.
**Change boundary:** TheRules documentation only. All six inventory target repositories remained read-only.

## 1. Canonical source and selection

- Source: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Verified source blob SHA: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`.
- Source lines: 1064–1069.
- Entries: #44–#49, in source order.

## 2. Live repository metadata

| Inventory | Repository | Repository ID | Parent | Default branch | HEAD SHA | Licence API metadata |
|---:|---|---:|---|---|---|---|
| 44 | `TRTT-VOYAGE/cli` | 1483236504 | `jonasporto/cli` | `trunk` | `37800dd56a536e69b20d682b770e983c3829c164` | MIT |
| 45 | `TRTT-VOYAGE/CLI-Anything` | 1473784618 | `HKUDS/CLI-Anything` | `main` | `34f519533bc175d2fe287ab8316b0dd99bb9cc43` | Apache-2.0 |
| 46 | `TRTT-VOYAGE/cluster-api` | 1473803149 | `kubernetes-sigs/cluster-api` | `main` | `f11b06430a19fd8ab3aae5be40e442daad55f22a` | Apache-2.0 |
| 47 | `TRTT-VOYAGE/code-catalog-python` | 1475057376 | `jwasham/code-catalog-python` | `master` | `c8645a1058b970206e688bfcb1782c18c64bcc00` | No licence object |
| 48 | `TRTT-VOYAGE/codex-autorunner` | 1483241978 | `jonasporto/codex-autorunner` | `main` | `932c05fd2c59e8088ebd4fde6be1797f759081f5` | MIT |
| 49 | `TRTT-VOYAGE/coding-interview-university` | 1475053866 | `jwasham/coding-interview-university` | `main` | `2399df2f688ba9fafe11c399cc067d7270921bb1` | CC-BY-SA-4.0 |

## 3. Verification results

- **Identity/core metadata — PASS (6/6):** Exact repository names and owner matched the archive; all six repositories are public, `archived=false`, and `fork=true`. Repository IDs are distinct. Parent, default branch and branch HEAD SHA were captured from GitHub API metadata.
- **Open work — PASS (6/6):** Open pull-request and open-issue endpoints each returned empty lists for all six repositories (0 open PRs and 0 open issues per repository).
- **Commit status — NOT VERIFIED (6/6):** Combined status responses contained no status contexts for the six recorded HEAD commits. Empty status lists are not evidence of passing CI.
- **Licence metadata — RECORDED, NOT LEGAL CLEARANCE:** GitHub reports MIT for cli and codex-autorunner; Apache-2.0 for CLI-Anything and cluster-api; CC-BY-SA-4.0 for coding-interview-university. No licence object was returned for code-catalog-python. This is repository-level API metadata only. File-level provenance, notices, third-party assets, dependency licences, compatibility and intended-use rights were not audited. Reuse of code-catalog-python is **BLOCKED** pending rights clarification.
- **Source/security/build — NOT TESTED:** No source tree, configuration, workflows, dependencies, security posture, tests, build, runtime, deployment or operational health was reviewed.
- **Change boundary — PASS:** No files, source code, assets, settings or issues were changed in any of the six target repositories. No source or assets were copied into TheRules.

## 4. Evidence boundaries

The checks establish repository identity and selected GitHub metadata at the time of inspection. They do not establish that the projects are safe, maintained, suitable for integration or ready for production. A licence field is not a substitute for file-level rights and notice review; absent licence metadata is not a licence grant.

## 5. Final status

**T-17 STATUS: IMPLEMENTED — 6/6 HISTORICAL REPOSITORY IDENTITIES AND CORE METADATA RECONCILED; OPEN PR/ISSUE LISTS EMPTY; CI NOT VERIFIED; SOURCE/SECURITY/BUILD REVIEW NOT TESTED; CODE-CATALOG-PYTHON REUSE BLOCKED PENDING RIGHTS CLARIFICATION.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
