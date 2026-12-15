

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-008 — Repository & Path Authorization Matrix

**Observed at:** 2026-12-14T11:20:06.607Z
**Authority basis:** Current Owner-issued T-0 task, current TheRules repository instructions, and the six-repository programme boundary already recorded in the master charter.
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Effective matrix

| Repository | Read scope | Write scope for this T-0 batch | Protected/denied scope | Decision |
|---|---|---|---|---|
| [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Public repository metadata, README/AGENTS, public source/docs needed for inspection | None | All paths; no branch/file/workflow/content/deployment changes | READ-ONLY |
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | Public repository metadata, README/AGENTS and public profile docs needed for inspection | None | All paths; no profile edits or private-data access | READ-ONLY |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | Public repository metadata, README and public source/docs needed for inspection | None | All paths; no product/source/data changes | READ-ONLY |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Public repository files needed for T-0 governance work | Existing master branch `trigger/t0-master-consolidation-2026-12-14` only: (1) `docs/T0-MASTER-TRIGGER-PROGRAMME-2026-12-14.md`; (2) `docs/T0-CHILD-TRIGGER-BATCH-001-100-2026-12-14.md`; (3) batch-scoped `docs/T0-WU-*.md` evidence files for this T-0 batch. | Default branch writes, unrelated docs, README/AGENTS, application source, schemas outside the T-0 scope, workflows/Actions, secrets/private data, merge/deploy/publish, branch deletion/force-push | SCOPED WRITE PREPARATION ONLY; Owner merges |
| [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Public repository metadata, README/AGENTS, public source/docs needed for read-only inspection | None | All paths; no workflow, code, registry or runtime changes | READ-ONLY |
| [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | Public repository metadata, README/AGENTS, public source/docs needed for read-only inspection | None | All paths; no registry, README, crawl, workflow or deployment changes | READ-ONLY |

## Action-level rules

- The GitHub API reports account-level `admin` permission for these repositories; that technical permission does not override the narrower Owner-approved programme scope above.
- TheRules writes must remain on the existing T-0 feature branch and within the listed batch-specific documentation paths. Each write must be tied to a numbered Child Work Unit and its acceptance evidence.
- Do not create or modify files outside the authorized T-0 documentation path set. If a unit requires code, schema, workflow, runtime or another repository change, stop and mark it **WAITING FOR OWNER** until exact scope is authorized.
- No direct default-branch write, merge, deployment, publication, DNS/security change, secret access, branch deletion or force-push is authorized.
- Public README/AGENTS content is evidence about documented intent, not a higher-priority source of authorization than the Owner's current scope.

**WU-008 acceptance:** Each of the six repositories has explicit read/write scope and protected-path boundaries. The matrix preserves TheRules-only scoped write preparation and five read-only repositories. **IMPLEMENTED; independent review remains NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
