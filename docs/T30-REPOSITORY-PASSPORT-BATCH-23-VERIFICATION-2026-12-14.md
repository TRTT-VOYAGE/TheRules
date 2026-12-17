

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-30 Repository Passport Verification — Batch 23

**Date:** 2026-12-14
**Scope:** Canonical archive entries #122–#127.
**Change boundary:** TheRules documentation only. Inventory targets remained read-only.

## 1. Canonical source

- Source: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Verified source blob: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`.
- Entries #122–#127, source lines 1142–1147.

## 2. Live repository metadata

| Archive | Repository | Repository ID | Upstream parent | Default branch | HEAD SHA | Licence API metadata | Visibility/type | Open issues |
|---:|---|---:|---|---|---|---|---|---:|
| 122 | `TRTT-VOYAGE/kubernetes` | 1475123154 | kubernetes/kubernetes | `master` | `ce9710e510979a14cdbe27f70fd695cf5a703db7` | Apache-2.0 | public fork | 0 |
| 123 | `TRTT-VOYAGE/kubevirt` | 1473804966 | kubevirt/kubevirt | `main` | `444a31f4dee9200c60fcca81e410f4cd3c3b33bf` | Apache-2.0 | public fork | 0 |
| 124 | `TRTT-VOYAGE/last30days-skill` | 1473787884 | mvanhorn/last30days-skill | `main` | `4b82dc4d3143a5af5918fb2ac4f13f36265326aa` | MIT | public fork | 0 |
| 125 | `TRTT-VOYAGE/lecture-reference` | 1475056306 | jwasham/lecture-reference | `master` | `fe3577e630dd859f3fa0db3e7b8bf8d7207a456f` | No licence object | public fork | 0 |
| 126 | `TRTT-VOYAGE/LibreTV` | 1475136418 | LibreSpark/LibreTV | `main` | `ae1c250f6ac1e4474e33fa247d4048d954c03d3f` | AGPL-3.0 | public fork | 0 |
| 127 | `TRTT-VOYAGE/linkedom` | 1483224760 | jonasporto/linkedom | `main` | `3fcf145cd95ac9a2f0a1b7db62dbf7c5737b410e` | ISC | public fork | 0 |

## 3. Verification

- **Identity and metadata — PASS (6/6):** Repository IDs, owner/name, visibility, fork state, upstream parent where applicable, default branch and branch HEAD were read from GitHub API. The private repository `none` was limited to metadata; no private content was accessed.
- **Open pull requests — PASS (6/6):** Open-PR endpoints returned 0 for each target.
- **Issues:** Open issue endpoint count = 0 across this batch. Issue tracking is disabled on all six; empty endpoints do not establish absence of untracked or historical work.
- **Commit status — NOT VERIFIED (6/6):** Combined status responses contained no status contexts for any of the six recorded HEAD commits. Empty status lists are not evidence of passing CI.
- **Licence metadata — NOT LEGAL CLEARANCE:** No licence object: lecture-reference. GitHub licence metadata is repository-level only; file-level provenance, notices, third-party assets, dependency licences, compatibility and intended-use rights were not audited. Missing or NOASSERTION metadata is not a licence grant.
- **Sensitive/operational boundary — METADATA ONLY where flagged:** No additional scope restriction was required by repository name. No source, secrets, customer data, market data, operational data or private files were accessed.
- **Source/security/build — NOT TESTED:** No source tree, configuration, workflows, dependencies, security posture, tests, build, runtime, deployment or operational health was reviewed.
- **Change boundary — PASS:** No target repository was modified; no source or assets were copied into TheRules.

## 4. Final status

**T-30 STATUS: IMPLEMENTED — 6/6 REPOSITORY IDENTITIES AND CORE METADATA RECONCILED; OPEN PR ENDPOINTS EMPTY; OPEN ISSUE COUNT 0; CI NOT VERIFIED; SOURCE/SECURITY/BUILD REVIEW NOT TESTED; LICENCE METADATA NOT LEGAL CLEARANCE.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
