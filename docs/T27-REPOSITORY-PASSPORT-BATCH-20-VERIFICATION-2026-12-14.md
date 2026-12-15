

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-27 Repository Passport Verification — Batch 20

**Date:** 2026-12-14
**Scope:** Canonical archive entries #104–#109.
**Change boundary:** TheRules documentation only. Inventory targets remained read-only.

## 1. Canonical source

- Source: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Verified source blob: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`.
- Entries #104–#109, source lines 1124–1129.

## 2. Live repository metadata

| Archive | Repository | Repository ID | Upstream parent | Default branch | HEAD SHA | Licence API metadata | Visibility/type | Open issues |
|---:|---|---:|---|---|---|---|---|---:|
| 104 | `TRTT-VOYAGE/gitignore` | 1475082518 | github/gitignore | `main` | `5e329a286aeb62cf9f7ffa6cf8721c4c3caae5b4` | CC0-1.0 | public fork | 0 |
| 105 | `TRTT-VOYAGE/hallmark` | 1473793329 | Nutlope/hallmark | `main` | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` | MIT | public fork | 0 |
| 106 | `TRTT-VOYAGE/herb` | 1483231287 | jonasporto/herb | `main` | `ca4a42c7950ab45d8b5e289b27e8de2343b1ec25` | MIT | public fork | 0 |
| 107 | `TRTT-VOYAGE/hermes-agent` | 1475084851 | NousResearch/hermes-agent | `main` | `a428f5344f777ccafe389c79d5b09384abef1437` | MIT | public fork | 0 |
| 108 | `TRTT-VOYAGE/HTMLpaper` | 1483245013 | knsv/HTMLpaper | `master` | `933ffb493b1f42827b7093918bbf254ebcd47ae2` | No licence object | public fork | 0 |
| 109 | `TRTT-VOYAGE/immers` | 1486224792 | immers-space/immers | `master` | `54881f9fec74e9427f1b60898e2e0949ea3b4215` | AGPL-3.0 | public fork | 0 |

## 3. Verification

- **Identity and metadata — PASS (6/6):** Repository IDs, owner/name, visibility, fork state, upstream parent where applicable, default branch and branch HEAD were read from GitHub API. The private repository `none` was limited to metadata; no private content was accessed.
- **Open pull requests — PASS (6/6):** Open-PR endpoints returned 0 for each target.
- **Issues:** Open issue endpoint count = 0 across this batch. Issue tracking is disabled on all six; empty endpoints do not establish absence of untracked or historical work.
- **Commit status — NOT VERIFIED (6/6):** Combined status responses contained no status contexts for any of the six recorded HEAD commits. Empty status lists are not evidence of passing CI.
- **Licence metadata — NOT LEGAL CLEARANCE:** No licence object: HTMLpaper. GitHub licence metadata is repository-level only; file-level provenance, notices, third-party assets, dependency licences, compatibility and intended-use rights were not audited. Missing or NOASSERTION metadata is not a licence grant.
- **Sensitive/operational boundary — METADATA ONLY where flagged:** No additional scope restriction was required by repository name. No source, secrets, customer data, market data, operational data or private files were accessed.
- **Source/security/build — NOT TESTED:** No source tree, configuration, workflows, dependencies, security posture, tests, build, runtime, deployment or operational health was reviewed.
- **Change boundary — PASS:** No target repository was modified; no source or assets were copied into TheRules.

## 4. Final status

**T-27 STATUS: IMPLEMENTED — 6/6 REPOSITORY IDENTITIES AND CORE METADATA RECONCILED; OPEN PR ENDPOINTS EMPTY; OPEN ISSUE COUNT 0; CI NOT VERIFIED; SOURCE/SECURITY/BUILD REVIEW NOT TESTED; LICENCE METADATA NOT LEGAL CLEARANCE.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
