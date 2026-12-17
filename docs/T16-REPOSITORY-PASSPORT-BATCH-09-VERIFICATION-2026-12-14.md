

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-16 Repository Passport Verification — Batch 09

**Date:** 2026-12-14
**Scope:** Historical inventory entries #38–#43 from the canonical pre-portal archive.
**Change boundary:** TheRules documentation only. All six inventory target repositories were read-only.

## 1. Canonical source and selection

- Source: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Verified source blob SHA: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`.
- Source lines: 1058–1063.
- Entries: #38–#43, in source order.

## 2. Live repository metadata

| Inventory | Repository | Repository ID | Parent | Default branch | HEAD SHA | Licence API metadata |
|---:|---|---:|---|---|---|---|
| 38 | `TRTT-VOYAGE/Claude-BugHunter` | 1473783332 | `elementalsouls/Claude-BugHunter` | `main` | `c5ff11779ee00beda2cbe05d5093fcd4ecba8f04` | MIT |
| 39 | `TRTT-VOYAGE/claude-code-action` | 1487689747 | `anthropics/claude-code-action` | `main` | `d305b0f28abc435c6c13fb5a49abec683fbfc74f` | MIT |
| 40 | `TRTT-VOYAGE/claude-cookbooks` | 1487690947 | `anthropics/claude-cookbooks` | `main` | `8ad5de647d4f0f50c95d74aabc8aa20a3f70cdd3` | MIT |
| 41 | `TRTT-VOYAGE/claude-mem` | 1473794999 | `thedotmack/claude-mem` | `main` | `ad682a38da4cdbd2076451f595adc7db512a626c` | Apache-2.0 |
| 42 | `TRTT-VOYAGE/claude-plugins-official` | 1487691349 | `anthropics/claude-plugins-official` | `main` | `916f9de6aaf7389197650fe6ecac54288cd9d2c6` | Apache-2.0 |
| 43 | `TRTT-VOYAGE/claw-code` | 1475071594 | `ultraworkers/claw-code` | `main` | `0492eb3aa54312eab5ca338b5e7a5d554f86a648` | MIT |

## 3. Verification results

- **Identity/core metadata — PASS (6/6):** Exact repository names and owner matched the archive; all six repositories are public, `archived=false`, and `fork=true`. Repository IDs are distinct. Parent, default branch, and branch HEAD SHA were captured from GitHub API metadata.
- **Open work — PASS (6/6):** Open pull-request and open-issue endpoints each returned empty lists for all six repositories (0 open PRs and 0 open issues per repository).
- **Commit status — NOT VERIFIED (6/6):** Combined status responses contained no status contexts for the six recorded HEAD commits. Empty status lists are not evidence of passing CI.
- **Licence metadata — RECORDED, NOT LEGAL CLEARANCE:** GitHub reports MIT for Claude-BugHunter, claude-code-action, claude-cookbooks and claw-code; Apache-2.0 for claude-mem and claude-plugins-official. This is repository-level API metadata only. File-level provenance, notices, third-party assets, dependency licences, compatibility, and intended-use rights were not audited.
- **Source/security/build — NOT TESTED:** No source tree, configuration, workflows, dependencies, security posture, tests, build, runtime, deployment, or operational health was reviewed.
- **Change boundary — PASS:** No files, source code, assets, settings, or issues were changed in any of the six target repositories. No source or assets were copied into TheRules.

## 4. Evidence boundaries

The checks establish repository identity and selected GitHub metadata at the time of inspection. They do not establish that the projects are safe, maintained, suitable for integration, or ready for production. A licence field is not a substitute for file-level rights and notice review.

## 5. Final status

**T-16 STATUS: IMPLEMENTED — 6/6 HISTORICAL REPOSITORY IDENTITIES AND CORE METADATA RECONCILED; OPEN PR/ISSUE LISTS EMPTY; CI NOT VERIFIED; SOURCE/SECURITY/BUILD REVIEW NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
