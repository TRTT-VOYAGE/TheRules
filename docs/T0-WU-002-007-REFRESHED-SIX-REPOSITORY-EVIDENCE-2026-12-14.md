# T-0/WU-002–WU-007 — Six-Repository Evidence Snapshot

**Observed:** 2026-12-15 · GitHub API/read-back snapshot  
**Scope:** six mandatory public repositories; metadata, main SHA, open PR/issue search, README/AGENTS, root structure and workflow inventory.  
**Authority:** TheRules-only write boundary for this batch. The other five repositories remain read-only.  
**Master PR:** [TheRules #185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## 1. Live repository baseline

| Repository | Visibility | Default branch | Main SHA | Open PRs returned | Open issues returned | Commit status |
|---|---|---|---|---:|---:|---|
| Publishing Website | public | main | `399bd7266ffa6d664a226657711e42591928fc38` | 0 | 0 | **FAIL** — Vercel |
| ABU-TAHER | public | main | `9f49b8ee213939e8be57784119f8dcac055d9852` | 0 | 0 | **NOT VERIFIED** — no status contexts |
| ClientFlow | public | main | `9a46267ea625b9e5bfd3f582f69bfac81c1967ba` | 0 | 0 | **NOT VERIFIED** — no status contexts |
| TheRules | public | main | `c618257bd36586fd3ec262858f301c43492142f2` | 1 — [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185) | 0 | **NOT VERIFIED** — no main status contexts; PR check tracked separately |
| DR-DK AI-OS | public | main | `e150ea402bce5acf545eee35a6e93b4dee76ca2b` | 0 | 10 returned | **NOT VERIFIED** — no status contexts |
| Spider Web | public | main | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | 1 — [#20](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/pull/20) | 0 | **NOT VERIFIED** — no status contexts |

All six metadata records report `archived=false`. Open-issue figures are the results returned by the connected GitHub search at this observation, not a claim of exhaustive issue-history triage. No PR or issue was modified.

## 2. Status and PR evidence

- Publishing Website main SHA: one commit status context, `Vercel=failure`. [Deployment record](https://vercel.com/trtt6/trttvoyage/G5KgZw89sXYXxMo9kgwkrmy8W7Zu). Cause not diagnosed; no deployment action taken.
- ABU-TAHER, ClientFlow, TheRules, AI-OS and Spider Web main SHAs each returned `total_count=0` and an empty commit-status array. **NOT VERIFIED**, not PASS.
- TheRules PR #185: OPEN, UNMERGED, mergeable=true at read-back; 124 changed files, 11,064 additions, 9 deletions. Its Repository Quality workflow run for head `a286c35e57fc814a8c455ffddbb6a7b514cfad24` completed SUCCESS. This does not verify every changed file, visual rendering, or live integration.
- Spider Web PR #20 remains an open separate repository PR. It is not part of TheRules #185 and was not changed.

## 3. Responsibility and navigation map

| Repository | Canonical responsibility | Current evidence / boundary |
|---|---|---|
| DR-DK-SOVEREIGN-AI-OS | Factory, governed GitOps orchestration, registry, quality/evidence routing | README and AGENTS identify factory/control plane. Runtime capability must be verified per feature; product data stays in ClientFlow. |
| TRTT-CLIENTFLOW | Standalone CRM product, customer workflows, domain/data contracts and product runtime | README identifies independent product/source of truth. No root AGENTS.md and no root .github/workflows directory were found. No live database/auth/runtime verification in this snapshot. |
| TRTT-Voyage-Publishing-Website | Website, editorial workspace, digital tools and publishing handoff | AGENTS describes static PWA, separate Next.js app, serverless API, editorial areas, tests and many workflows. Root contains numerous overlapping legacy/application files; cleanup requires a path-level dependency audit. No publishing/deploy action taken. |
| GitHub-SEO-Spider-Web- | Public-safe repository discovery, catalogue and verified relationship map | README still describes a 13-repository control-plane concept. That is stale against the current six-hub/portfolio scope and does not prove a live crawler. |
| TheRules | Constitution, Owner authority, privacy, security, provenance and change control | Root README/AGENTS align with evidence-led governance. This is the sole write-authorized repository for this batch. |
| ABU-TAHER | Human Owner profile, identity, public links and factual portfolio presentation | README/AGENTS identify the Founder profile. README wording currently conflates Ashes King and Diamond King in one identity line; correct boundary is Human Owner = Ashes King, AI assistant-builder = Diamond King. No edit made here. |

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

- **WU-002:** refreshed six-repository identity, visibility, default branch, archive state and permission boundary — recorded above.
- **WU-003:** refreshed six exact main SHAs — recorded above.
- **WU-004:** refreshed open PR search — TheRules #185 and Spider Web #20 returned.
- **WU-005:** refreshed open issue search — ten AI-OS issues returned; no issues modified.
- **WU-006:** refreshed commit statuses — Publishing Website Vercel failure; five empty status arrays remain NOT VERIFIED.
- **WU-007:** README/AGENTS and role reconciliation — AI-OS 100K/1M conflict, Spider Web 13-repo wording and ABU-TAHER identity wording flagged.

## 8. Limits and next gates

This is a metadata/documentation/structure snapshot, not a full source audit, dependency graph, security review, build, end-to-end test, deployment check or production readiness certification. Workflow files were inventoried but not all inspected or executed. No runtime, authentication, tenant isolation, publishing, crawling or integration capability is declared PASS.

Next safe sequence: (1) reconcile the T-0 register with this refreshed evidence; (2) map actual entrypoints/imports/workflow references before any file consolidation; (3) define the ClientFlow, AI-OS and Spider Web acceptance gates; (4) keep cross-repository fixes blocked until separately authorized.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
