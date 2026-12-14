# T-0/WU-002–WU-007 — Refreshed Six-Repository Evidence Snapshot

**Observed at:** 2026-12-14T16:48:29.877Z
**Scope:** read-only inspection of the six mandatory public repositories.
**Authority:** TheRules is the only repository authorized for writes under this batch. The other five remain read-only regardless of technical API permissions.
**Source:** GitHub repository metadata, default-branch refs, open Pull Request / Issue collections, commit status endpoints, and root README/AGENTS read-backs.

## Repository baseline

| Repository | Visibility | Default branch | Default-branch SHA | Open PRs | Open Issues | Commit status |
|---|---|---|---|---:|---:|---|
| `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website` | public | main | `3f7cefbdbe77c01332496dc40cbfdeb42ece4637` | 0 | 0 | **FAIL** — Vercel deployment status failure |
| `TRTT-VOYAGE/ABU-TAHER` | public | main | `bddf43b652cff68ad17d8fe68000e798b490af42` | 0 | 0 | **NOT VERIFIED** — zero status contexts |
| `TRTT-VOYAGE/TRTT-CLIENTFLOW` | public | main | `20c6516793d6a10378bfa32d473eefc92636c950` | 0 | 0 | **NOT VERIFIED** — zero status contexts |
| `TRTT-VOYAGE/TheRules` | public | main | `cb31d56326300e0d80872a46706bc6afb3e61c1c` | 1 | 0 | **NOT VERIFIED** on main — zero status contexts; PR #185 checks are tracked separately |
| `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` | public | main | `20248539771c315edd163df1bac7a6688508f8fd` | 0 | 9 | **NOT VERIFIED** — zero status contexts |
| `TRTT-VOYAGE/GitHub-SEO-Spider-Web-` | public | main | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | 0 | 0 | **NOT VERIFIED** — zero status contexts |

All six repositories were reported non-archived. The open-issue count excludes Pull Requests returned through GitHub's shared Issues endpoint. No issue or PR was modified by this inspection.

## Exact observed status detail

- Publishing Website commit `3f7cefbdbe77c01332496dc40cbfdeb42ece4637`: one status context, `Vercel`, state `failure`; GitHub linked deployment: [Vercel deployment record](https://vercel.com/trtt6/trttvoyage/dpl_3iPrDG7tLipZwZTzTauWgkXHfZyF).
- The other five inspected default-branch commits returned `pending` with `total_count: 0` and an empty status array. This means **no status evidence was available**, not that tests passed.
- TheRules main is `cb31d56326300e0d80872a46706bc6afb3e61c1c`. The current T-0 feature branch is separate; its latest head at this observation is recorded in the PR and commit history.

## Instruction and responsibility read-back

| Repository | Root README | Root AGENTS.md | Observed responsibility / instruction |
|---|---|---|---|
| Publishing Website | fetched | fetched | Multi-component publishing workspace: static PWA, root build, Next.js app, serverless API, editorial content, command centre and tests. AGENTS prohibits deployment/publishing without exact Owner authorization. |
| ABU-TAHER | fetched | fetched | Founder profile; public-safe factual content; preserve Owner attribution and do not claim unverified project capabilities. |
| TRTT-CLIENTFLOW | fetched | not found (404) | README identifies ClientFlow as an independent product and source of truth for its product runtime/data. Root AGENTS absence is not proof no nested instructions exist. |
| TheRules | fetched | fetched | Canonical governance repository; human Owner authority, feature branches, PRs and evidence-first reporting. |
| DR-DK-SOVEREIGN-AI-OS | fetched | fetched | Engineering factory/control plane; product runtime and customer data remain in ClientFlow. Its AGENTS currently says **100,000** meaningful triggers, while TheRules' current Owner batch protocol and README state a **1,000,000** Programme Trigger target. This is a cross-repository governance discrepancy; OS-AI remains read-only and requires a separate Owner-authorized correction PR. |
| GitHub-SEO-Spider-Web- | fetched | not found (404) | README describes a 13-repository control-plane concept. That self-description is not evidence that a live crawler or all listed integrations are operational. Root AGENTS absence is not proof no nested instructions exist. |

## Permission and privacy boundary

- All six repository identities and visibility values were confirmed as public.
- The connection exposed administrative API permission fields, but **permission is not authorization**. The batch protocol authorizes writes only in TheRules.
- No content from private repositories was inspected or included.
- No changes were made to the five read-only repositories.
- No secrets, customer data or private personal data were collected.

## Work-unit reconciliation

- **WU-002:** refreshed six-repository identity, visibility, default branch, archive state and authorization boundary — evidence recorded here.
- **WU-003:** six exact default-branch SHAs — evidence recorded here.
- **WU-004:** open PR counts and reference — evidence recorded here; TheRules PR #185 is the only open PR among this set.
- **WU-005:** open Issue counts and sample references — evidence recorded here; OS-AI has nine open Issues, of which the returned sample includes daily SaaS factory records.
- **WU-006:** exact commit status contexts — Publishing Website has a Vercel failure; the other five have empty status arrays and remain NOT VERIFIED.
- **WU-007:** root instruction read-back completed for the files found; OS-AI's 100K versus TheRules' 1M target conflict is recorded, not silently reconciled by changing another repository.

## Limitations

This is a point-in-time GitHub metadata snapshot, not a full source-code audit, security review, build, deployment or runtime test. A root AGENTS.md 404 does not prove that no nested instructions exist. Status contexts are not equivalent to all workflow runs. The Publishing Website Vercel failure has not been diagnosed or repaired here because that repository is read-only under this batch.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
