# T-15 — Repository Passport Batch 08

**Inventory range:** #32–#37  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Base commit:** `cb31d56326300e0d80872a46706bc6afb3e61c1c` (`main`, inspected 2026-12-14)  
**Prepared:** 2026-12-14  
**Method:** Read-only GitHub REST metadata and latest-commit snapshot for six public repository records; no source repository was modified.

## Scope and evidence boundary

This report continues the dated 251-repository directory snapshot preserved in `docs/archive/README-PRE-PORTAL-2026-12-10.md`. It checks inventory positions #32–#37 against current public GitHub repository metadata.

Captured fields: repository ID, owner, visibility, archived state, fork status, default branch, parent repository, GitHub API license metadata, latest default-branch commit SHA and committer timestamp.

This is not a source-code, legal, security, dependency, runtime, deployment or business-readiness audit. The dated inventory is not proof of current portfolio completeness or legal ownership. A missing license object or `NOASSERTION` does not grant reuse, modification or commercial-use rights.

## Repository records

| Inventory # | Repository | GitHub ID | Default branch | Latest commit | Commit date (UTC) | Fork parent | API license |
|---:|---|---:|---|---|---|---|---|
| 32 | [C4-PlantUML](https://github.com/TRTT-VOYAGE/C4-PlantUML) | 1483269841 | `master` | `f998c46833daac592f3283ff08d7b8cd7e1558fb` | 2026-08-26T14:58:24Z | `plantuml-stdlib/C4-PlantUML` | MIT |
| 33 | [caprover](https://github.com/TRTT-VOYAGE/caprover) | 1483251243 | `master` | `61e6420df597a76730407d1771edfd1f7199c976` | 2026-12-04T06:16:05Z | `caprover/caprover` | NOASSERTION |
| 34 | [Casper](https://github.com/TRTT-VOYAGE/Casper) | 1475059609 | `master` | `27270d3de3de2e4e6f6c3a706831a6e9dec6a368` | 2016-10-07T15:08:38Z | `jwasham/Casper` | MIT |
| 35 | [casper-gah](https://github.com/TRTT-VOYAGE/casper-gah) | 1475060825 | `master` | `1d24eab5400d197aa8a04936aaf322cc182cf0a1` | 2016-06-08T21:43:17Z | `jwasham/casper-gah` | MIT |
| 36 | [casper-startup-next-door](https://github.com/TRTT-VOYAGE/casper-startup-next-door) | 1475056175 | `master` | `1a6fc516cde3f0906371ebca62837063e036234c` | 2023-02-28T04:17:57Z | `jwasham/casper-startup-next-door` | No license object |
| 37 | [cgm-remote-monitor](https://github.com/TRTT-VOYAGE/cgm-remote-monitor) | 1475081434 | `master` | `c6a0d8ed65637bc90d3090e6e7a0f752041c57fd` | 2026-10-21T20:09:51Z | `nightscout/cgm-remote-monitor` | AGPL-3.0 |

## Common live metadata

All six API responses identified owner `TRTT-VOYAGE`, public visibility, `private=false`, `archived=false`, and `fork=true`. Each parent repository matched the record above. All six default branches were `master`.

**Caution:** the latest commit dates for Casper and casper-gah are old. This metadata snapshot does not establish that either project is maintained, secure, compatible or suitable for reuse. The API license label is not a substitute for reviewing the upstream license text and notices.

## Required follow-up before reuse

1. Inspect upstream license files, copyright notices, contributors and provenance.
2. Resolve `NOASSERTION` and missing-license cases before any reuse; treat unclear rights as **BLOCKED**.
3. Review source code, dependency trees, maintenance and security for a specific proposed integration.
4. For `cgm-remote-monitor`, conduct a separate privacy, data-sensitivity and security review before considering any product integration.
5. Record a separate Owner-reviewed decision before copying or shipping code.

## Mandatory six-repository Owner Trigger snapshot

All six required public repositories were rechecked on 2026-12-14. The task for each was read-only baseline refresh; **NO CHANGE REQUIRED**. These five repositories remain read-only under the current permission boundary; TheRules is the only merge-authorized repository.

| Mandatory repository | Visibility / default branch | Inspected HEAD | Commit date (UTC) | T-15 task / status | Evidence |
|---|---|---|---|---|---|
| [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Public / `main` | `3f7cefbdbe77c01332496dc40cbfdeb42ece4637` | 2026-12-13T23:23:39Z | NO CHANGE REQUIRED — PASS | [commit](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/commit/3f7cefbdbe77c01332496dc40cbfdeb42ece4637) |
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | Public / `main` | `bddf43b652cff68ad17d8fe68000e798b490af42` | 2026-12-13T23:45:00Z | NO CHANGE REQUIRED — PASS | [commit](https://github.com/TRTT-VOYAGE/ABU-TAHER/commit/bddf43b652cff68ad17d8fe68000e798b490af42) |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | Public / `main` | `20c6516793d6a10378bfa32d473eefc92636c950` | 2026-12-14T09:35:45Z | NO CHANGE REQUIRED — PASS | [commit](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW/commit/20c6516793d6a10378bfa32d473eefc92636c950) |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Public / `main` | `cb31d56326300e0d80872a46706bc6afb3e61c1c` | 2026-12-14T10:53:42Z | T-15 report PR only — PASS | [base commit](https://github.com/TRTT-VOYAGE/TheRules/commit/cb31d56326300e0d80872a46706bc6afb3e61c1c) |
| [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Public / `main` | `20248539771c315edd163df1bac7a6688508f8fd` | 2026-12-13T23:25:34Z | NO CHANGE REQUIRED — PASS | [commit](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/commit/20248539771c315edd163df1bac7a6688508f8fd) |
| [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | Public / `main` | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | 2026-12-13T23:34:24Z | NO CHANGE REQUIRED — PASS | [commit](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/commit/943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a) |

All six repository identity/visibility/default-branch/HEAD lookups returned successfully. The five non-TheRules repositories were not modified. No private repository information is included.

## Status

- **PASS — Live metadata retrieval:** 6/6 repository API records returned.
- **PASS — Historical inventory mapping:** names and positions #32–#37 match the dated 251-repository source snapshot.
- **PASS — Mandatory six:** all six public repository snapshots refreshed with HEAD SHA and timestamp.
- **NOT TESTED — Source/code review:** not performed.
- **NOT TESTED — License/legal compatibility:** not performed; one `NOASSERTION` and one missing license object require review.
- **NOT TESTED — Security/dependencies/runtime/deployment:** not performed.
- **NOT VERIFIED — Current portfolio completeness:** the 251-entry source is a dated snapshot, not a live complete inventory.
- **NO SOURCE REPOSITORY CHANGES:** the six passport targets and five read-only mandatory repositories were not modified.

No code was copied, no upstream repository was changed, and no integration, deployment or production readiness is claimed.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
