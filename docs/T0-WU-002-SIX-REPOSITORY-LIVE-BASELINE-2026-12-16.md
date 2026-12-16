<div align="center">

![Spider Web execution architecture](../assets/brand/one-million-trigger-spider-web.svg)

</div>

# T-0/WU-002 — Six-Repository Live Baseline Refresh

**Observed:** 2026-12-16 (GitHub REST API read-back; exact observation timestamp not supplied by connector)
**Scope:** six mandatory public repositories; repository identity, visibility, archive state, default branch, main commit SHA, open pull requests, open issues, commit status contexts and check runs.
**Authority:** TheRules-only write boundary. The other five repositories were queried read-only. No PR, issue, branch, setting, workflow or deployment was modified in those five repositories.

## 1. Repository identity and current main SHA

| Repository | Visibility | Archived | Default branch | Main SHA |
|---|---|---:|---|---|
| TRTT-Voyage-Publishing-Website | public | no | main | `7483f4907d9bcfabd0ad09eb037b1ce3af9cfe1b` |
| ABU-TAHER | public | no | main | `9f49b8ee213939e8be57784119f8dcac055d9852` |
| TRTT-CLIENTFLOW | public | no | main | `9a46267ea625b9e5bfd3f582f69bfac81c1967ba` |
| TheRules | public | no | main | `94ae7931e70fbe8998db7937c08f062a21e229f7` |
| DR-DK-SOVEREIGN-AI-OS | public | no | main | `e150ea402bce5acf545eee35a6e93b4dee76ca2b` |
| GitHub-SEO-Spider-Web- | public | no | main | `1e96b5b4c701ebc4a7baedf907eec68d4a44e300` |

All six repository metadata responses returned `private=false`, `visibility=public`, and `archived=false`.

## 2. Open pull requests

| Repository | Open PRs |
|---|---|
| Publishing Website | [#228 — OpenRouter daily blog draft](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/228) |
| ABU-TAHER | [#43 — actions/checkout update](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/43); [#42 — actions/setup-node update](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/42) |
| ClientFlow | None returned |
| TheRules | [#194 — T-0 offline gates](https://github.com/TRTT-VOYAGE/TheRules/pull/194); [#189](https://github.com/TRTT-VOYAGE/TheRules/pull/189); [#188](https://github.com/TRTT-VOYAGE/TheRules/pull/188); [#187](https://github.com/TRTT-VOYAGE/TheRules/pull/187) |
| DR-DK AI-OS | None returned |
| Spider Web | [#23 — one-billion logical Trigger address space](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/pull/23) |

**Total:** 8 open pull requests across the six repositories. PRs were read-only inspected; none was modified.

## 3. Open issues

- Publishing Website: 0
- ABU-TAHER: 0
- ClientFlow: 0
- TheRules: 0
- DR-DK AI-OS: 10 — #585, #584, #576, #537, #527, #518, #470, #399, #268, #248 (all titled “Daily SaaS Factory” with their respective dates)
- Spider Web: 0

**Total:** 10 open issues returned. The issue endpoint results are a point-in-time open-issue snapshot, not an audit of issue history.

## 4. Commit status and check-run evidence

Commit status contexts and Actions check runs are separate GitHub API surfaces; they are not interchangeable.

| Repository | Commit status contexts | Check runs | Evidence classification |
|---|---|---:|---|
| Publishing Website | Vercel: **failure** | 12; 3 failed (`generate-editorial-draft`, `safe-check`, `ingest-explicit-drafts`), remaining 9 successful | **FAIL** — deployment status failure; separate check-run failures |
| ABU-TAHER | No contexts returned | 5; all completed success | **NOT VERIFIED** — no commit-status contexts |
| ClientFlow | No contexts returned | 3; all completed success | **NOT VERIFIED** — no commit-status contexts |
| TheRules | No contexts returned | 9; 1 failed (`update-ledger`), remaining 8 successful | **NOT VERIFIED** — no commit-status contexts; separate check-run failure |
| DR-DK AI-OS | No contexts returned | 4; all completed success | **NOT VERIFIED** — no commit-status contexts |
| Spider Web | No contexts returned | 4; all completed success | **NOT VERIFIED** — no commit-status contexts |

A zero/empty commit-status context list is **NOT VERIFIED**, not PASS. Successful check runs do not override missing commit-status contexts or a separate failed status/check.

## 5. Scope, permissions and limitations

- The six repositories were verified public and non-archived at the observation.
- TheRules remains the only authorized write repository for this batch. The other five were queried read-only.
- No source-code, README, workflow, settings, deployment, PR or issue changes were made in the five read-only repositories.
- This is a metadata and status snapshot, not a full source audit, security review, runtime test, deployment certification or integration verification.
- Main SHAs and open PR/issue results are point-in-time values and will become stale as repositories change.
- No private repository data, secrets, customer records or private personal data were collected.

## 6. WU-002 outcome

**PASS — snapshot refreshed and recorded** for the six mandatory repositories: identity, visibility, archive state, default branch, main SHA, open PRs, open issues, commit-status contexts and check-run summaries.

**Outstanding findings are preserved, not hidden:** Publishing Website has a failing Vercel status and three failed check runs; TheRules has one failed `update-ledger` check run; four repositories have no commit-status contexts and remain NOT VERIFIED.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
