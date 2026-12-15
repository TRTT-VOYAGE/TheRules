

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-15 Repository Passport Verification — Batch 08

Date: 2026-12-14
Repository: `TRTT-VOYAGE/TheRules`
Pull request: [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
Scope: read-only metadata reconciliation for canonical Archive entries #32–#37.

## Canonical source

- Source file: `docs/archive/README-PRE-PORTAL-2026-12-10.md` on `main`.
- Source blob SHA: `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1` (matched).
- Entries: #32–#37, source lines 1052–1057.

## Repository metadata

All six repositories returned exact `TRTT-VOYAGE/<name>` identity, owner `TRTT-VOYAGE`, public visibility, `archived=false`, and `fork=true`. Repository IDs are distinct.

| Archive entry | Repository | Repository ID | Parent | Default branch | HEAD SHA | API licence |
|---:|---|---:|---|---|---|---|
| 32 | `C4-PlantUML` | 1483269841 | `plantuml-stdlib/C4-PlantUML` | `master` | `f998c46833daac592f3283ff08d7b8cd7e1558fb` | MIT |
| 33 | `caprover` | 1483251243 | `caprover/caprover` | `master` | `61e6420df597a76730407d1771edfd1f7199c976` | NOASSERTION (Other) |
| 34 | `Casper` | 1475059609 | `jwasham/Casper` | `master` | `27270d3de3de2e4e6f6c3a706831a6e9dec6a368` | MIT |
| 35 | `casper-gah` | 1475060825 | `jwasham/casper-gah` | `master` | `1d24eab5400d197aa8a04936aaf322cc182cf0a1` | MIT |
| 36 | `casper-startup-next-door` | 1475056175 | `jwasham/casper-startup-next-door` | `master` | `1a6fc516cde3f0906371ebca62837063e036234c` | No licence object |
| 37 | `cgm-remote-monitor` | 1475081434 | `nightscout/cgm-remote-monitor` | `master` | `c6a0d8ed65637bc90d3090e6e7a0f752041c57fd` | AGPL-3.0 |

## Open work and CI evidence

- Open pull requests: **0 for each of the six repositories**, checked through each repository's open-pulls endpoint.
- Open issues: **0 for each of the six repositories**, checked through each repository's open-issues endpoint. The repository metadata also returned `open_issues_count=0` and `has_issues=false` for all six.
- Commit status contexts: **empty for all six default-branch HEAD commits**. No status contexts is not a passing check; CI is **NOT VERIFIED**.

## Boundaries and limitations

- All six target repositories remained read-only. No files, code, assets, settings, issues, or pull requests were changed there.
- This was repository metadata-only inspection. No application source, configuration, datasets, user records, or operational data were accessed in `cgm-remote-monitor`.
- Licence values are GitHub API metadata only. File-level provenance, applicable licence scope, attribution obligations, compatibility, and commercial-use rights were **NOT TESTED / NOT VERIFIED**. `NOASSERTION` and missing licence metadata are not licence grants; reuse of `caprover` and `casper-startup-next-door` is **BLOCKED** pending rights clarification.
- Source-tree review, dependency review, security review, workflow review, tests, build, runtime, deployment, and operational health were **NOT TESTED**.
- This report records identity and repository metadata only; it is not approval to copy or reuse upstream material.

## Result

**T-15 STATUS: IMPLEMENTED — 6/6 CANONICAL REPOSITORY IDENTITIES AND CORE LIVE METADATA RECONCILED. OPEN PR/ISSUE LISTS EMPTY. CI NOT VERIFIED. RIGHTS REVIEW INCOMPLETE. TARGET REPOSITORIES REMAIN READ-ONLY.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
