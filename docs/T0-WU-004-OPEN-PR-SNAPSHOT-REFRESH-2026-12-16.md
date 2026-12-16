# T-0/WU-004 — Six-Repository Open Pull Request Snapshot

![Spider Web execution architecture](../assets/brand/one-million-trigger-spider-web.svg)

**Observed:** 2026-12-16 (GitHub REST read-back; UTC timestamp not supplied by the connector)
**Method:** GitHub REST `GET /repos/{owner}/{repo}/pulls?state=open&per_page=100` for each repository.
**Scope:** the same six mandatory public repositories recorded in the prior WU-004 snapshot.
**Authority:** TheRules is the only repository authorized for writes under the current execution contract; the other five remain read-only.
**Evidence branch:** `feat/t0-first-50-work-unit-gates`
**Related PR:** [TheRules #194](https://github.com/TRTT-VOYAGE/TheRules/pull/194)

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Current open-PR inventory

| Repository | Open PRs | Exact references |
|---|---:|---|
| [TRTT Voyage Publishing Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | 1 | [#228](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/228) |
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | 2 | [#43](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/43), [#42](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/42) |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | 0 | — |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | 4 | [#194](https://github.com/TRTT-VOYAGE/TheRules/pull/194), [#189](https://github.com/TRTT-VOYAGE/TheRules/pull/189), [#188](https://github.com/TRTT-VOYAGE/TheRules/pull/188), [#187](https://github.com/TRTT-VOYAGE/TheRules/pull/187) |
| [DR-DK SOVEREIGN AI OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | 0 | — |
| [GitHub SEO Spider Web](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | 1 | [#23](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/pull/23) |

**Total open PRs returned: 8 across six repositories.**

## 2. Read-back method and limitations

- Each repository was queried independently using the open-pull-request collection with `state=open`.
- The returned records include exact PR number, title, URL, head SHA and base branch.
- This is a point-in-time metadata snapshot. It does not verify review state, mergeability, CI conclusion, code quality, deployment or runtime behavior.
- The six-repository set is not the full 104-repository portfolio.
- No repository other than TheRules was changed. No PR was merged or closed.

## 3. WU-004 acceptance

**Result: IMPLEMENTED — refreshed snapshot recorded.** The current six-repository open-PR collection was read directly from GitHub and all returned PR references are listed above.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
