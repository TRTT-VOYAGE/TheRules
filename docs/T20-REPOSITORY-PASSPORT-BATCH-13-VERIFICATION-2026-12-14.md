

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-20 Repository Passport Verification — Batch 13

**Date:** 2026-12-14
**Scope:** Historical inventory entries #62–#67 from the canonical pre-portal archive.
**Change boundary:** TheRules documentation only. All six inventory target repositories remained read-only.

## 1. Canonical source and selection

- Source: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Verified source blob SHA: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`.
- Source lines: 1082–1087.
- Entries: #62–#67, in source order.

## 2. Live repository metadata

| Inventory | Repository | Repository ID | Parent | Default branch | HEAD SHA | Licence API metadata |
|---:|---|---:|---|---|---|---|
| 62 | `TRTT-VOYAGE/datasharing` | 1475051192 | `jtleek/datasharing` | `master` | `df97230f037c212d8a07cdaf9216348c63644c9b` | No licence object |
| 63 | `TRTT-VOYAGE/deepseek-harness` | 1475130672 | `deepseek-ai/deepseek-harness` | `master` | `4b399c39a6d1479cd84ca591b4d7c88e24d38a96` | MIT |
| 64 | `TRTT-VOYAGE/DeepTutor` | 1473796982 | `HKUDS/DeepTutor` | `main` | `f6a45d6cc9e1a0c826bea206c9157238d4e131a9` | Apache-2.0 |
| 65 | `TRTT-VOYAGE/DefinitelyTyped` | 1475139397 | `DefinitelyTyped/DefinitelyTyped` | `master` | `d3e852001fe0ea64930aa656a21f3c746732c60b` | NOASSERTION |
| 66 | `TRTT-VOYAGE/deno` | 1483250704 | `denoland/deno` | `main` | `61c773e775612c5418c8f42cf1d6b4e8e05d4bbb` | MIT |
| 67 | `TRTT-VOYAGE/developer-roadmap` | 1475122937 | `nilbuild/developer-roadmap` | `master` | `da4bd157ba35bd0c4b9d59bfe1e0062e6f4e46bb` | NOASSERTION |

All six repositories were public, `archived=false`, and `fork=true`. Each repository ID, upstream parent, default branch and branch HEAD was read from GitHub API metadata.

## 3. Verification results

- **Identity/core metadata — PASS (6/6):** Exact repository names and owner matched the archive; all six are public, unarchived forks. Parent, default branch and branch HEAD SHA were captured.
- **Open work — PASS (6/6) for PR endpoint:** Open pull-request endpoints returned 0 for each repository. Issue endpoints returned empty lists; all six repositories have issue tracking disabled (`has_issues=false`), so the empty lists do not establish absence of untracked or historical work.
- **Commit status — NOT VERIFIED (6/6):** Combined status responses contained no status contexts for the six recorded HEAD commits. Empty status lists are not evidence of passing CI.
- **Licence metadata — RECORDED, NOT LEGAL CLEARANCE:** GitHub reports MIT for deepseek-harness and deno; Apache-2.0 for DeepTutor; NOASSERTION for DefinitelyTyped and developer-roadmap; and no licence object for datasharing. This is repository-level API metadata only. File-level provenance, notices, third-party assets, dependency licences, compatibility and intended-use rights were not audited. Reuse of datasharing (no licence object) and the two NOASSERTION repositories is **BLOCKED** pending rights clarification.
- **Source/security/build — NOT TESTED:** No source tree, configuration, workflows, dependencies, security posture, tests, build, runtime, deployment or operational health was reviewed.
- **Change boundary — PASS:** No files, source code, assets, settings or issues were changed in any of the six target repositories. No source or assets were copied into TheRules.

## 4. Evidence boundaries

The checks establish repository identity and selected GitHub metadata at the time of inspection. They do not establish that the projects are safe, maintained, suitable for integration or ready for production. A licence field is not a substitute for file-level rights and notice review; absent or NOASSERTION licence metadata is not a licence grant.

## 5. Final status

**T-20 STATUS: IMPLEMENTED — 6/6 HISTORICAL REPOSITORY IDENTITIES AND CORE METADATA RECONCILED; OPEN PR LISTS EMPTY; ISSUE TRACKING DISABLED ON ALL SIX; CI STATUS CONTEXTS NOT VERIFIED; SOURCE/SECURITY/BUILD REVIEW NOT TESTED; THREE RIGHTS-REVIEW ITEMS BLOCKED PENDING CLARIFICATION.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
