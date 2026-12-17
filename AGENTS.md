# Agent instructions — TheRules

> **Governance visual:** Diamond King sovereign GitOps authority model.

![Diamond King sovereign GitOps authority model](assets/brand/diamond-king-sovereign-gitops.svg)


Before changing code, read this file and the relevant project rules in `README.md`.

## Required project skills

- UI changes: read `.agents/skills/ui-ux-pro-max/SKILL.md` and `docs/design-system/MASTER.md`.
- Any code change or review: apply `.agents/skills/ponytail/SKILL.md` in **full** mode.
- Preserve the Owner's authority: Abu Taher is CEO/BOSS; agents are Workers. Never self-approve. An agent may execute a merge only after Abu Taher has reviewed and approved the exact PR and separately authorized that exact merge or a finite enumerated batch under the controls in `docs/governance/OWNER-GOVERNED-GITOPS-PIPELINE.md`. Never bypass required checks/reviews, delete branches, force-push or deploy without separate explicit authorization.

## Stack and scope

- TheRules site remains Vanilla HTML + CSS + JavaScript.
- Reuse existing code before adding new code or dependencies.
- Keep validation, error handling, security and accessibility intact.
- Delete code only after proving it has no live use.
- No paid dependencies, external services or unnecessary packages.
- Use feature branches and PRs; Owner reviews and approves every PR. Diamond King may execute only specifically delegated merges after all documented gates pass.
- Report PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED accurately.


## Current Owner Memory Reference

Before substantive work, also read `docs/OWNER-MEMORY-AND-GITHUB-RULES.md`.
- Abu Taher is the human Owner; AI agents are workers. Owner reviews and approves every PR; Diamond King may execute a merge only under exact, auditable Owner delegation.
- The earlier T-0 through T-99 freeze is historical and superseded by the current Owner Trigger batch protocol in `docs/T0-OWNER-TRIGGER-100-UNIT-BATCH-PROTOCOL.md`.
- One Owner Trigger authorizes a batch of 100 distinct child work units; the programme target and Owner-batch counter are tracked separately. Never count planned or incomplete work as completed.
- Every Owner Trigger must include evidence/status rows for all six mandatory repositories listed in `docs/T0-OWNER-TRIGGER-100-UNIT-BATCH-PROTOCOL.md`; inclusion does not grant write permission.
- Keep TheRules on Vanilla HTML + CSS + JavaScript. Follow the required UI/UX and Ponytail skills above.
- Keep private personal data and secrets out of public content. Report only evidence-backed statuses.
