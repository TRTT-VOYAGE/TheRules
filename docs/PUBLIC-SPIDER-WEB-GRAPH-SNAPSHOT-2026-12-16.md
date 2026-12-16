# TRTT Voyage Public Spider Web — Live Graph Snapshot

![TRTT Voyage public Spider Web graph showing 89 public repositories, six documented hub roles, 71 unclassified nodes, and navigation-only relationships](assets/public-spider-web-graph-2026-12-16.svg)

**Observed:** 2026-12-16
**Source:** GitHub repository search `user:TRTT-VOYAGE fork:false`, two pages
**Governance:** [TheRules](https://github.com/TRTT-VOYAGE/TheRules)
**Public discovery surface:** [GitHub SEO Spider Web](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-)

## Verified inventory

- **89 public, non-fork repository nodes** are included.
- **Private repositories are excluded completely**; no private names, URLs, metadata, or counts are stored in this public artifact.
- All included repositories were returned with `archived=false` and a default branch in the observed search result.
- Six hub roles are mapped from existing TRTT Voyage documentation: Factory, CRM Product, Publishing, Presentation, Discovery, and Governance.
- Initial README classification is recorded for 15 repositories, with source links and evidence summaries in [the classification audit](PUBLIC-SPIDER-WEB-README-CLASSIFICATION-INITIAL-AUDIT-2026-12-16.md). The three remaining hub categories are retained from existing six-hub documentation.
- **15 public repository READMEs have been reviewed** for category evidence; the remaining **71 public nodes are NOT CLASSIFIED** pending README inspection.

## Graph semantics

The graph's edges are `public_portfolio_listing` relationships from the Spider Web directory to each other public repository. They represent public portfolio navigation only. They are **not** technical dependency edges, runtime integrations, code ownership, or proof that repositories communicate with one another.

No technical dependency edge is added until both endpoints, the interface/path, version or commit evidence, owner, verification date, and status are inspected and recorded.

## Validation performed

- JSON parsed successfully.
- Exactly 89 unique public repository IDs.
- Every node is marked public and non-archived in the observed snapshot.
- Every edge target resolves to a node in the graph.
- All edges explicitly set `dependency=false`.
- Six hub roles match the existing six-hub documentation.

## Not yet verified

- LICENSE content/compatibility, source provenance, fork history, dependencies, tests, security, build, deployment, website URL, and runtime health for the 89 repositories.
- Full README quality review for the 74 repositories not yet inspected.
- Google indexing, ranking, or search performance.
- Any write authorization outside TheRules.

## Next controlled stage

Inspect public repository READMEs and source metadata, then assign evidence-backed project categories and technical dependency edges. Keep each repository read-only under the current programme boundary. The public website repository remains unchanged until its own exact write scope is approved.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
