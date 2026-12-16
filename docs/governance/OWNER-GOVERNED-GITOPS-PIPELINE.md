# Owner-Governed GitOps Pipeline

**Owner:** Abu Taher  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Policy status:** Proposed for Owner review  
**Authority:** The Owner defines the goal and retains approval, merge, and deployment authority.

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

This document defines the six-stage delivery pipeline for authorized work across TRTT Voyage repositories. It supplements the repository's existing Owner authority, security, evidence, and GitHub delivery rules; it does not override them.

## Core rule

The Owner supplies the problem, intended outcome, and authorization. An AI worker must not invent or independently expand the goal. Work proceeds in order. **Stage 4 is a mandatory stop gate: without the Owner's explicit approval, Stage 5 must not begin.** Merge and deployment require their own authorization boundaries.

## Stage 1 — Human idea and goal

**Accountable:** Abu Taher (Human Owner)

- The Owner defines the problem, desired outcome, and acceptance criteria.
- Example: “Build invoice creation in ClientFlow.”
- The AI may ask a focused question when essential information is missing, but must not create a new product goal or silently broaden the requested scope.
- Record the authorized repository and task boundary before implementation.

**Gate:** No implementation until the Owner's goal and scope are clear and authorized.

## Stage 2 — AI code and tests

**Responsible:** ChatGPT / authorized AI worker

- Implement only the authorized task.
- Add or update relevant tests and run the checks that are available.
- Prepare a clear commit message and update relevant README or documentation when the change affects documented behavior, setup, usage, or project structure.
- Keep one coherent task in each pull request.
- Never put secrets, tokens, passwords, private keys, or credentials in source code, tests, logs, commits, or documentation.
- Preserve existing behavior and unrelated work.

**Gate:** Changes must be scoped, reviewed locally where possible, and ready for a feature-branch commit. A successful write is not proof that tests passed.

## Stage 3 — Pull request

**Responsible:** AI worker prepares; GitHub records

- Use a dedicated feature branch based on the repository's intended base branch.
- Never push directly to the default branch.
- Open a focused pull request for one task in one repository.
- Include the repository name in the PR title.
- Describe the problem, scope, files changed, implementation, tests actually run, checks not run, risks, and required Owner action.
- Include commit SHA and relevant evidence links when available.

**Gate:** The PR is a proposal for review, not permission to merge or deploy.

## Stage 4 — Owner review (mandatory stop gate)

**Accountable:** Abu Taher (Human Owner)

The Owner reviews:

- Is the implementation correct and aligned with the requested goal?
- Does it comply with TheRules and repository-specific instructions?
- Does it introduce secrets, security risks, or unnecessary dependencies?
- Has unrelated work or another repository's scope entered this PR?
- Are tests and evidence accurately reported?
- Are limitations and untested areas clear?

The AI must not self-approve, impersonate the Owner, or treat silence as approval.

**STOP RULE:** If explicit Owner approval is absent, do not proceed to Stage 5. Address requested changes and return the PR for Owner review.

## Stage 5 — Owner-authorized merge and GitHub record

**Accountable:** Abu Taher (Human Owner)  
**Platform evidence:** GitHub

- Only the Owner or a separately authorized human may approve and merge.
- The AI worker must not merge or bypass required review/checks.
- Where configured, GitHub branch protection and required status checks enforce repository merge conditions.
- GitHub records the merge actor, time, commit, and pull-request history.
- Do not claim that CI passed unless the relevant check result was inspected.
- GitHub history is an auditable record, but should not be described as absolutely immutable.

**Gate:** No merge without explicit Owner approval and satisfaction of the repository's applicable merge requirements.

## Stage 6 — Authorized deployment and proof

**Accountable:** Owner-authorized deployer  
**Evidence:** Actual deployment platform and live destination

- Deployment is a separate operation and requires explicit authorization; a merge alone does not authorize deployment.
- After an actual successful deployment, record the live URL, deployed commit/build identifier, merge proof, deployment result, and a relevant screenshot where appropriate.
- Add or update the README deployment evidence only when the live result has been checked and the evidence is safe to publish.
- If deployment is unavailable, not authorized, or not verified, report that status plainly. Never invent a live link or screenshot.

**Gate:** Report “deployed” only after checking the actual deployment and live destination.

## Strict prohibitions

| Prohibited action | Required behavior |
|---|---|
| Direct push to the default branch | Use a dedicated feature branch and PR |
| Merge without Owner review and approval | Stop at Stage 4 |
| Combine unrelated tasks or repositories in one PR | One task, one repository, one focused PR |
| Commit secrets or credentials | Use approved secret-management mechanisms; never expose credentials |
| Deploy without separate authorization | Wait for explicit Owner authorization |
| Claim unrun tests, unverified merges, or fictional deployments | Report evidence-backed status only |

## Required PR evidence

Every implementation PR should state, as applicable:

- Repository and target branch
- Feature branch and commit SHA
- Problem and Owner-authorized scope
- Changed files and concise change summary
- Tests/checks run and their observed results
- Checks not run or not available
- Security, dependency, and cross-repository scope notes
- Read-back/diff review status
- Exact Owner action required

Use the repository's status vocabulary: **PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, TODO, WAITING FOR OWNER**.

## Responsibility summary

| Stage | Human Owner | AI worker | GitHub / deployment platform |
|---|---|---|---|
| 1. Idea | Defines goal and scope | Clarifies; does not invent goals | — |
| 2. Code | Authorizes task | Implements and tests | Stores branch commits |
| 3. PR | Receives proposal | Prepares focused PR | Records PR and checks |
| 4. Review | Reviews and approves/rejects | Responds; waits | Records review/check status |
| 5. Merge | Authorizes and performs merge | Does not merge | Records merge and configured checks |
| 6. Deploy | Separately authorizes | Assists only within authorization | Runs/records deployment when configured |

---

**Owner authority remains final.** This policy does not grant standing permission to modify repositories, merge pull requests, change protections, release software, or deploy production systems.
