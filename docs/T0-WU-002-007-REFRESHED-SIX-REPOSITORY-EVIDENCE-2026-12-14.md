

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-002–WU-007 — Six-Repository Evidence Snapshot

**Observed:** 2026-12-15T12:47:10.174Z · GitHub API/read-back snapshot
**Scope:** six mandatory public repositories; metadata, main SHA, open PR/issue search, README/AGENTS, root structure and workflow inventory.
**Authority:** TheRules-only write boundary for this batch. The other five repositories remain read-only.
**Master PR:** [TheRules #185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## 1. Live repository baseline

| Repository | Visibility | Default branch | Main SHA | Open PRs returned | Open issues returned | Commit status |
|---|---|---|---|---|---:|---|
| Publishing Website | public, non-archived | main | `7483f4907d9bcfabd0ad09eb037b1ce3af9cfe1b` | 1 — [#228](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/228) | 0 | **FAIL** — Vercel |
| ABU-TAHER | public, non-archived | main | `9f49b8ee213939e8be57784119f8dcac055d9852` | 2 — [#43](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/43), [#42](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/42) | 0 | **NOT VERIFIED** — no status contexts |
| ClientFlow | public, non-archived | main | `9a46267ea625b9e5bfd3f582f69bfac81c1967ba` | 0 | 0 | **NOT VERIFIED** — no status contexts |
| TheRules | public, non-archived | main | `c618257bd36586eeed281c4595ecff2558e4bf59` | 4 — [#189](https://github.com/TRTT-VOYAGE/TheRules/pull/189), [#188](https://github.com/TRTT-VOYAGE/TheRules/pull/188), [#187](https://github.com/TRTT-VOYAGE/TheRules/pull/187), [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185) | 0 | **NOT VERIFIED** — no main status contexts; PR checks tracked separately |
| DR-DK AI-OS | public, non-archived | main | `e150ea402bce5acf545eee35a6e93b4dee76ca2b` | 0 | 10 returned | **NOT VERIFIED** — no status contexts |
| Spider Web | public, non-archived | main | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | 1 — [#20](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/pull/20) | 0 | **NOT VERIFIED** — no status contexts |

All six repository metadata responses reported `private=false`, `visibility=public`, and `archived=false`. Open issue results are the API responses at this observation, not an exhaustive issue-history audit. No PR or issue was modified.

## 2. Status and PR evidence

- **Publishing Website** main SHA `7483f4907d9bcfabd0ad09eb037b1ce3af9cfe1b`: commit status endpoint returned one context, `Vercel=failure`. The separate check-runs endpoint returned six completed successful checks (`deploy`, Python analysis, JavaScript/TypeScript analysis, policy baseline, build, Actions analysis). These are different GitHub status surfaces; the Vercel failure remains **FAIL**. Cause not diagnosed; no deployment action taken.
- **ABU-TAHER** main SHA `9f49b8ee213939e8be57784119f8dcac055d9852`: zero commit-status contexts (**NOT VERIFIED**); five separate check runs completed successfully (build status report, deploy, build, policy baseline, MkDocs handbook).
- **ClientFlow** main SHA `9a46267ea625b9e5bfd3f582f69bfac81c1967ba`: zero commit-status contexts (**NOT VERIFIED**); three separate check runs completed successfully (deploy, build status report, build).
- **TheRules** main SHA `c618257bd36586eeed281c4595ecff2558e4bf59`: zero commit-status contexts (**NOT VERIFIED**); five separate check runs completed successfully (build status report, deploy, build, Required policy files and patch whitespace, policy baseline).
- **DR-DK AI-OS** main SHA `e150ea402bce5acf545eee35a6e93b4dee76ca2b`: zero commit-status contexts (**NOT VERIFIED**); four separate check runs completed successfully (deploy, build status report, build, check).
- **Spider Web** main SHA `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a`: zero commit-status contexts (**NOT VERIFIED**); three separate check runs completed successfully (build status report, deploy, build).
- **TheRules PR #185** remains OPEN, UNMERGED, and mergeable. The preceding head `99a36301766ff0ba83d66b0728a5dfc897707dcf` had Repository Quality run [#49541941262](https://github.com/TRTT-VOYAGE/TheRules/actions/runs/49541941262) complete SUCCESS: governance/portal/Python test suites, root npm dependency audit and PR patch whitespace check passed; the pushed-patch whitespace step was skipped. The six-repository evidence refresh is a later commit; its own workflow result must be checked against the updated PR head and is not covered by the preceding run. PR-preview workflow success is not post-merge acceptance or release PASS.
- **Historical T-0–T-3 PRs #181–#184** were re-fetched: all four are CLOSED and MERGED, with merge commits matching the historical ledger. They remain historical blueprint artifacts; their merges do not prove child work completion or 1M-scale execution.
- **Spider Web PR #20** remains a separate open PR in its own repository. It is not part of TheRules #185 and was not changed.

Zero commit-status contexts are **NOT VERIFIED**, not PASS. Separate successful check runs are reported as such and do not replace missing commit-status contexts or runtime acceptance.

## 3. Responsibility and navigation map

| Repository | README / AGENTS evidence | Documented responsibility | Limits / drift observed |
|---|---|---|---|
| Publishing Website | README blob `117cd32b0ce4d4d7e3cc028cdfbc806889e09a15`; AGENTS blob `047374e27425e4290399dc0e90a769825a109c11` | README: primary website, editorial workspace, digital tools and controlled publishing handoff. AGENTS: multi-component workspace (static PWA, separate Next.js app, serverless API, editorial areas, tests and automation). | AGENTS still says the T-0–T-99 trigger freeze is current (line 68), conflicting with TheRules current Owner Trigger protocol. This is documentation drift only; no runtime inference. |
| ABU-TAHER | README blob `75c184597b64424c1d740c536e549242343039de`; AGENTS blob `86308f5ac4e88115474d77868fc269ef4eaa6eb5` | Human Founder/Owner profile and public project portfolio; AGENTS confirms scoped PRs and Owner merge. | README identity wording combines Ashes King and Diamond King in one line; separate human Owner vs AI assistant identity remains a correction candidate. README's 100,000 contribution vision is not evidence of trigger-programme execution. |
| ClientFlow | README blob `e3649dbde5c9fc7ac80e1862fab64d894b3343db`; root AGENTS.md returned 404 | README identifies a standalone customer-facing CRM/product workspace and independent product source of truth. It explicitly describes browser-local preview data and says production authentication, tenant isolation, durable storage, billing, integrations, deployment and monitoring are not implemented or verified. | No root AGENTS.md was found. The earlier WU-009 assertion that this same README blob says “104 private repositories” was not reproduced in the current read-back; classify that assertion as NOT REPRODUCED, not a confirmed ClientFlow finding. |
| TheRules | README blob `ae0328c1a87e9c1cb811f86f03b928aa42506ef7`; AGENTS blob `742ee9a2d993a468b936e3c2bfc3611b49845b3b` | Constitution, Owner authority, privacy, security, provenance and change control; AGENTS says earlier T-0–T-99 freeze is historical and superseded by current Owner Trigger protocol. | Main README is 5,898 lines at this observation. Documentation content does not prove every linked runtime or integration. |
| DR-DK-SOVEREIGN-AI-OS | README blob `df92e9d71ab0b14d4a670def26763195bad1ba76`; AGENTS blob `e32402d4c71b5859be650f7af04fa871e6d2f215` | README describes governed engineering factory / orchestration control plane; CRM runtime belongs in ClientFlow, editorial production in Publishing. | AGENTS says “100,000 meaningful triggers”, conflicting with TheRules' 1,000,000 Programme Trigger target and separate 100 Child Work Unit slots per Owner Trigger. No OS-AI edit authorized. |
| GitHub-SEO-Spider-Web- | README blob `ed17a161386971940704388adb745bbfcb1dc685`; root AGENTS.md returned 404 | README's operational contract describes a privacy-safe public repository directory, discovery and verified relationship map. | Earlier title/body still claim “13 repos” and “Master Control Plane”; this is stale role/capability wording and does not prove a live crawler. No Spider Web edit authorized. |

**Role evidence classification:** The rows above are **DOCUMENTED** from the exact README/AGENTS blobs. They are not independent runtime verification. Missing AGENTS files are recorded as missing; unsupported runtime edges remain NOT VERIFIED.

**Navigation rule:** each repository should link to the relevant hub by responsibility, not imply code sharing or live runtime integration. Use compact README links and in-repository directory navigation; do not create duplicate documentation trees or copy entire repositories.

## 4. Structure and workflow observations

- Publishing Website: very broad root with many standalone pages, scripts, config/data files, nested applications, content areas and `.github/workflows/`. AGENTS confirms multiple independent surfaces. **Consolidation candidate only**; do not delete or move files until imports, workflow references, deployment paths and content ownership are traced.
- ABU-TAHER: comparatively compact root; `assets/`, `docs/`, `memory/`, `navigation/`, `scripts/` plus four workflow files observed.
- ClientFlow: compact root of product pages, `assets/`, `docs/`, `supabase/`, `tests/`; no root workflows directory observed. This is not a test of nested automation or runtime.
- TheRules: root contains site/application, governance docs, assets, schemas, scripts and ten workflow files. Keep Vanilla HTML/CSS/JS site boundary; do not introduce a new framework.
- AI-OS: six named operating directories (`apps/`, `engine/`, `integrations/`, `resources/`, `governance/`, `operations/`) plus root-level runtime/config files and a large workflow collection. Review workflow duplication and runtime gates before enabling anything.
- Spider Web: minimal root (`assets/`, `docs/`, `index.html`) and four workflows. Prefer this compact catalogue structure.

## 5. Governance drift requiring owner-controlled reconciliation

- AI-OS root `AGENTS.md` still states a **100,000** meaningful-trigger programme and a variable 1–100 task count, while current TheRules authority defines a **1,000,000 Programme Trigger target** and 100 Child Work Unit slots per Owner Trigger. This is a material cross-repository policy conflict. AI-OS is read-only under this batch; correction is **BLOCKED / separate Owner authorization required**.
- Spider Web README's “13 Repos / Master Control Plane” wording conflicts with its current six-hub public portfolio role. No rewrite made.
- ABU-TAHER README identity wording conflates the Owner and AI assistant identities. No rewrite made.
- Publishing Website root is structurally crowded; cleanup needs a verified move/keep map before any deletion.
- ClientFlow lacks a root AGENTS.md and root workflow directory in this snapshot. This is a documentation/automation gap observation, not proof no nested controls exist.

## 6. Permission and privacy boundary

- All six repositories were verified public and non-archived from current repository metadata.
- Effective programme authority remains read-only for five repositories; TheRules is the only write target under this batch. Technical API access never overrides Owner authorization.
- No private repository names, URLs, source, metadata or relationships are included.
- No secret values, customer records or private personal data were collected.
- No code, README, workflow, settings, deployment or publication changes were made in the five read-only repositories.

## 7. Work-unit reconciliation

- **WU-001:** re-fetched historical TheRules PRs #181–#184; all are CLOSED/MERGED and their merge SHAs match the recorded history.
- **WU-002:** refreshed six-repository identity, visibility, default branch, archive state and permission boundary — current API responses recorded above.
- **WU-003:** refreshed six exact default-branch SHAs — recorded above.
- **WU-004:** refreshed open PR search — Publishing Website #228; ABU-TAHER #43 and #42; TheRules #189, #188, #187 and #185; Spider Web #20; none returned for ClientFlow or AI-OS.
- **WU-005:** refreshed open issue search — ten AI-OS issues returned; no issues modified.
- **WU-006:** refreshed commit status contexts and separately captured check runs — Publishing Website Vercel failure; five repositories have empty commit-status arrays and remain NOT VERIFIED. Successful check-runs are listed separately.
- **WU-007:** README/AGENTS role reconciliation remains the previously recorded static inspection; this refresh does not claim a new full README/AGENTS or source audit.

## 8. Limits and next gates

This is a metadata/documentation/structure snapshot, not a full source audit, dependency graph, security review, build, end-to-end test, deployment check or production readiness certification. Workflow files were inventoried but not all inspected or executed. No runtime, authentication, tenant isolation, publishing, crawling or integration capability is declared PASS.

Next safe sequence: (1) reconcile the T-0 register with this refreshed evidence; (2) map actual entrypoints/imports/workflow references before any file consolidation; (3) define the ClientFlow, AI-OS and Spider Web acceptance gates; (4) keep cross-repository fixes blocked until separately authorized.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


---

## 9. T-0 live evidence refresh — 2026-12-15T13:25Z

This append-only refresh supersedes the older live-baseline observations above where values differ. Earlier evidence and history are retained.

| Repository | Visibility / archive | Default branch | Current main SHA | Commit-status contexts | Open issue search |
|---|---|---|---|---|---:|
| Publishing Website | public / not archived | main | `7483f4907d9bcfabd0ad09eb037b1ce3af9cfe1b` | **FAIL** — Vercel | 0 returned |
| ABU-TAHER | public / not archived | main | `9f49b8ee213939e8be57784119f8dcac055d9852` | **NOT VERIFIED** — 0 contexts | 0 returned |
| ClientFlow | public / not archived | main | `9a46267ea625b9e5bfd3f582f69bfac81c1967ba` | **NOT VERIFIED** — 0 contexts | 0 returned |
| TheRules | public / not archived | main | `c618257bd36586eeed281c4595ecff2558e4bf59` | **NOT VERIFIED** — 0 contexts | 0 returned |
| DR-DK AI-OS | public / not archived | main | `e150ea402bce5acf545eee35a6e93b4dee76ca2b` | **NOT VERIFIED** — 0 contexts | 10 returned |
| Spider Web | public / not archived | main | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | **NOT VERIFIED** — 0 contexts | 0 returned |

All six metadata calls confirm the canonical repository, public visibility, `main` default branch and non-archived state. All six default-branch commit SHAs were fetched independently. README read-backs were successful for all six; blob SHAs match the previously captured README blobs:
- Publishing Website: `117cd32b0ce4d4d7e3cc028cdfbc806889e09a15`
- ABU-TAHER: `75c184597b64424c1d740c536e549242343039de`
- ClientFlow: `e3649dbde5c9fc7ac80e1862fab64d894b3343db`
- TheRules: `ae0328c1a87e9c1cb811f86f03b928aa42506ef7`
- DR-DK AI-OS: `df92e9d71ab0b14d4a670def26763195bad1ba76`
- Spider Web: `ed17a161386971940704388adb745bbfcb1dc685`

**Open-PR census limitation:** the repository-specific PR search returned zero for five repositories and ten Daily SaaS Factory issue-like results for AI-OS, despite independently known open PR #185 and Spider Web PR #20. The search response is therefore not a trustworthy repository-wide PR count. Current complete open-PR counts are **NOT VERIFIED**; no zero counts are inferred. Previously recorded PR references remain historical observations until refreshed with a reliable all-PR endpoint.

**Issue search:** repository-scoped open-issue search returned ten AI-OS items and zero for the other five repositories at this observation. This is a search result snapshot, not proof that no other issue exists beyond the query/index response.

**Commit status:** Publishing Website returned exactly one status context, `Vercel=failure`. The other five repositories returned zero contexts and remain **NOT VERIFIED**, not PASS. No separate check-run success is substituted for missing status contexts.

**Permission boundary:** all five non-TheRules repositories remain read-only for T-0. No external repository was modified. No private repository data was requested or recorded.

**WU-002–006 evidence refresh:** metadata, six main SHAs, issue-search results and status-context results are freshly captured above. PR census remains NOT VERIFIED because the available search response was inconsistent. README source identity was re-read; no new AGENTS/source audit is claimed in this refresh.
