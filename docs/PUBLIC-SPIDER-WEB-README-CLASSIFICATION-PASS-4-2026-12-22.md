# Public Spider Web — README Classification Pass 4

![Public Spider Web — 104-repository graph](../assets/brand/104-repository-spider-web.svg)

**Observed:** 2026-12-22  
**Owner:** ABU TAHER  
**Coordinator:** DIAMOND KING ASSISTANT  
**Repository changed:** `TRTT-VOYAGE/TheRules` only  
**Base commit:** `8f8a026c35eee469f2fd0bded932fd7f182a7521`

## Parent outcome

The canonical public Spider Web registry already contains **104 public, non-fork repository nodes**, with 104 unique stable GitHub repository IDs and 771 existing `portfolio_reference` edges. This pass does not create new graph edges or claim technical integration.

At the start of this pass, 71 nodes had README-backed categories and 33 remained unclassified. This pass reviewed those 33 public README files:
- 22 received evidence-backed `project_category` values.
- 11 remain `NOT_CLASSIFIED` because their README evidence is insufficient, contradictory, or explicitly says purpose is unverified.
- Final registry state: 93 classified nodes; 11 unclassified nodes.
- Existing six hub roles and 771 portfolio-reference edges are preserved.

## Spider Web children

- [Child A — README-backed category evidence](spider-web/PUBLIC-SPIDER-WEB-CLASSIFICATION-PASS-4-CHILD-A.md)
- [Child B — Unclassified exceptions, privacy conflicts and mandatory repository evidence](spider-web/PUBLIC-SPIDER-WEB-CLASSIFICATION-PASS-4-CHILD-B.md)

## Validation boundary

Classification is based only on the current public `README.md` content and its recorded commit SHA. It is not a code, security, dependency, test, build, deployment, runtime, licence, or SEO audit. A repository category does not establish that its described software is implemented or operational.

All relationships remain `portfolio_reference` only. No API, package, shared-data, runtime, deployment, or automated workflow dependency is inferred from portfolio links.

## Six mandatory repository evidence rows

The current Trigger protocol requires all six rows on every Owner Trigger. This snapshot records the latest API read-back; inaccessible names are not silently replaced by guessed aliases.

| Required repository | Current evidence | Status |
|---|---|---|
| `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website` | Public, non-archived, `main`; commit [`3671c881b8d7555242ee01a3eb0c320d8a335e75`](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/commit/3671c881b8d7555242ee01a3eb0c320d8a335e75), 2026-12-22 08:45:36 UTC. | PASS — metadata and commit read back |
| `TRTT-VOYAGE/ABU-TAHER` | Public, non-archived, `main`; commit [`32712c4244e9e5510bb565b1a0d5fb3a22bca154`](https://github.com/TRTT-VOYAGE/ABU-TAHER/commit/32712c4244e9e5510bb565b1a0d5fb3a22bca154), 2026-12-22 08:40:10 UTC. | PASS — metadata and commit read back |
| `TRTT-VOYAGE/TRTT-CLIENTFLOW` | Current repository API lookup did not return a repository object; no default-branch SHA can be verified. `TRTT-LOOP-BOSS-CRM` exists, but identity continuity is not established by a matching repository ID. | INACCESSIBLE / NOT VERIFIED — no alias substitution |
| `TRTT-VOYAGE/TheRules` | Public, non-archived, `main`; commit [`8f8a026c35eee469f2fd0bded932fd7f182a7521`](https://github.com/TRTT-VOYAGE/TheRules/commit/8f8a026c35eee469f2fd0bded932fd7f182a7521), 2026-12-22 19:59:03 UTC. | PASS — metadata and commit read back |
| `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` | Current repository API lookup did not return a repository object; no default-branch SHA can be verified. `TRTT-LOOP-BOSS-CORE` exists, but identity continuity is not established by a matching repository ID. | INACCESSIBLE / NOT VERIFIED — no alias substitution |
| `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB` (historical repository ID `1491147427`) | Stable ID `1491147427` resolves to current public repository `TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY`, `main`; commit [`54cabbd5cc8fc8860b9adbe373b6794df3b0367c`](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/commit/54cabbd5cc8fc8860b9adbe373b6794df3b0367c), 2026-12-22 10:03:27 UTC. | PASS — stable repository ID confirms identity |

The two unresolved mandatory repository names and any proposed replacement mapping require Owner reconciliation. No changes were made to those repositories.

## Preservation

- Append-only evidence: existing graph nodes, categories, hub roles and edges are retained.
- No private repository identifiers, URLs, metadata or counts are added.
- No cross-repository writes, direct-main writes, branch deletions, or PR closures.
- Only the authorized governance repository, TheRules, is changed in this proposal.
- PR checks and repository policy remain hard merge gates.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
