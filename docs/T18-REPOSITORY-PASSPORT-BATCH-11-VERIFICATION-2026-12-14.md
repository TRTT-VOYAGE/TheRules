

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-18 Repository Passport Verification — Batch 11

**Date:** 2026-12-14
**Scope:** Historical inventory entries #50–#55 from the canonical pre-portal archive.
**Change boundary:** TheRules documentation only. All six inventory target repositories remained read-only.

## 1. Canonical source and selection

- Source: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Verified source blob SHA: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`.
- Source lines: 1070–1075.
- Entries: #50–#55, in source order.

## 2. Live repository metadata

| Inventory | Repository | Repository ID | Parent | Default branch | HEAD SHA | Licence API metadata |
|---:|---|---:|---|---|---|---|
| 50 | `TRTT-VOYAGE/COMP3206MachineLearningLabs` | 1483258098 | `aloisklink/COMP3206MachineLearningLabs` | `master` | `1cf0dd019ae96d79232ee2b2a70e61267839165f` | No licence object |
| 51 | `TRTT-VOYAGE/Complete-Python-3-Bootcamp` | 1475073235 | `Pierian-Data/Complete-Python-3-Bootcamp` | `master` | `ed69ec6b229de6b96a325f17be839a7eadeec60a` | No licence object |
| 52 | `TRTT-VOYAGE/computer-science-flash-cards` | 1475055592 | `jwasham/computer-science-flash-cards` | `main` | `360cfdece0cdc89dd0446e72002912c721182a0a` | CC-BY-SA-4.0 |
| 53 | `TRTT-VOYAGE/convert2mermaid` | 1483263763 | `jgreywolf/convert2mermaid` | `main` | `1d24f23537003d4b7a9db646dbcd01083980442e` | MIT |
| 54 | `TRTT-VOYAGE/core` | 1475127591 | `home-assistant/core` | `dev` | `f4cda918b24e911a180becb8f3cd00f9ae6e0908` | Apache-2.0 |
| 55 | `TRTT-VOYAGE/courses` | 1475139151 | `DataScienceSpecialization/courses` | `master` | `ce683213546009429c7b911812175446aad5d78a` | No licence object |

## 3. Verification results

- **Identity/core metadata — PASS (6/6):** Exact repository names and owner matched the archive; all six repositories are public, `archived=false`, and `fork=true`. Repository IDs are distinct. Parent, default branch and branch HEAD SHA were captured from GitHub API metadata.
- **Open work — PASS (6/6):** Open pull-request and open-issue endpoints each returned empty lists for all six repositories (0 open PRs and 0 open issues per repository).
- **Commit status — NOT VERIFIED (6/6):** Combined status responses contained no status contexts for the six recorded HEAD commits. Empty status lists are not evidence of passing CI.
- **Licence metadata — RECORDED, NOT LEGAL CLEARANCE:** GitHub reports CC-BY-SA-4.0 for computer-science-flash-cards, MIT for convert2mermaid and Apache-2.0 for core. No licence object was returned for COMP3206MachineLearningLabs, Complete-Python-3-Bootcamp or courses. This is repository-level API metadata only. File-level provenance, notices, third-party assets, dependency licences, compatibility and intended-use rights were not audited. Reuse of the three repositories without licence metadata is **BLOCKED** pending rights clarification.
- **Source/security/build — NOT TESTED:** No source tree, configuration, workflows, dependencies, security posture, tests, build, runtime, deployment or operational health was reviewed.
- **Change boundary — PASS:** No files, source code, assets, settings or issues were changed in any of the six target repositories. No source or assets were copied into TheRules.

## 4. Evidence boundaries

The checks establish repository identity and selected GitHub metadata at the time of inspection. They do not establish that the projects are safe, maintained, suitable for integration or ready for production. A licence field is not a substitute for file-level rights and notice review; absent licence metadata is not a licence grant.

## 5. Final status

**T-18 STATUS: IMPLEMENTED — 6/6 HISTORICAL REPOSITORY IDENTITIES AND CORE METADATA RECONCILED; OPEN PR/ISSUE LISTS EMPTY; CI NOT VERIFIED; SOURCE/SECURITY/BUILD REVIEW NOT TESTED; THREE NO-LICENCE-METADATA REPOSITORIES BLOCKED PENDING RIGHTS CLARIFICATION.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
