# Proposed Public-Fleet Routine Child PR Delegation

- **Amendment ID:** `TRTT-PUBLIC-FLEET-CHILD-PR-DELEGATION-001`
- **Policy repository:** `TRTT-VOYAGE/TheRules`
- **Human Owner / final authority:** ABU TAHER
- **Proposed delegated executor:** DIAMOND KING ASSISTANT
- **Status:** PROPOSED — NOT ACTIVE UNTIL OWNER MERGES THIS PR
- **Parent policy:** [Owner-Governed GitOps Pipeline](../governance/OWNER-GOVERNED-GITOPS-PIPELINE.md)
- **Related narrow delegation:** [GUP Child PR Merge Delegation](GUP-CHILD-PR-MERGE-DELEGATION-2026-12-19.md)

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![Public-fleet Child PR delegation flow](../../assets/architecture/public-fleet-child-pr-delegation.svg)


## 1. Decision requested

ABU TAHER is asked to approve a consistent routine Child-PR lifecycle delegation for eligible, Owner-controlled public repositories in the TRTT-VOYAGE public Spider Web registry.

The goal is to remove ambiguity between:
- the Owner-Governed GitOps Pipeline, which describes routine Trigger-authorized PR lifecycle work across the authorized TRTT-VOYAGE repository scope; and
- the GUP Child PR Merge Delegation, whose merge authority is deliberately limited to seven GUP program repositories.

This proposal does **not** silently activate a broader delegation. It becomes effective only when ABU TAHER reviews and merges this exact PR. Until then, the current narrower written delegation remains controlling.

## 2. Proposed scope

If approved, this delegation applies only to routine, normal Child PRs in public repositories that satisfy **all** of these conditions:

1. The repository is owned by `TRTT-VOYAGE`, public, and present in the current Owner-approved public Spider Web registry / fleet inventory.
2. The repository is eligible for routine work under its own instructions, licence, contribution rules, branch policy, and available GitHub permissions.
3. The task is explicitly authorized by the Owner's active `♾️` work session and is a small, meaningful, reviewable improvement.
4. The change is confined to that one repository and one coherent task.
5. The repository is not archived, disabled, or otherwise marked unavailable for changes.
6. The repository is not an upstream fork or externally governed codebase unless the Owner has explicitly approved that exact repository and change for modification.

The following repositories and aliases are permanently excluded and must never be inspected for work, modified, or used as targets:

- `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING-PRIVATE-VAULT`
- `TRTT-VOYAGE/DR-DK-IDEAS-GODOWN`
- `TRTT-VOYAGE/DK-IDEAS-GODOWN`

If the public registry, repository classification, or eligibility of a target is missing or ambiguous, the action is **HOLD — SCOPE NOT VERIFIED**. Do not guess from a repository count or name.

## 3. Actions proposed for delegation

For an eligible routine Child PR, DIAMOND KING may:

- inspect the target repository's public files and repository-specific instructions;
- identify a concrete, low-risk defect or improvement;
- create one dedicated feature branch;
- make only the authorized, focused change;
- open one normal Child PR with accurate scope, diff, test, and risk notes;
- inspect the exact current diff and head SHA;
- run available relevant checks and repair in-scope failures;
- merge the PR only when every gate in Section 4 passes and the GitHub integration actually has permission;
- read back the resulting GitHub state and record the actual merge commit, actor, and timestamp.

No PR is required when no meaningful change is justified. Do not create cosmetic, duplicate, speculative, or count-driven PRs.

## 4. Mandatory merge gates

Every condition below must be verified immediately before a merge:

1. The PR is a normal Child PR within the approved public-fleet scope and the active `♾️` task.
2. The PR is open, not a draft, targets the intended base branch, and its exact current head SHA matches the reviewed diff.
3. The change is limited to one repository and one coherent task; no unrelated, private, secret, or out-of-scope material is present.
4. The PR is mergeable and has no unresolved blocking review conversation or known security, privacy, licensing, provenance, dependency, or policy blocker.
5. Every configured required status check has completed successfully on the exact current head. Missing, pending, skipped-required, stale-head, or failed required checks mean **HOLD**, never PASS.
6. Every GitHub-required human review has been provided by an authorized human reviewer. The assistant must never self-approve, impersonate the Owner, or bypass a review requirement.
7. The connected GitHub integration actually has merge permission, and the target repository allows the selected merge strategy.
8. No repository-specific rule, contribution policy, or platform control reserves the action to the human Owner.

If any gate is unknown, false, unavailable, or changes during validation, do not merge. Report the exact blocker. A successful file write, open PR, mergeable flag, or absence of visible checks is not proof that all required gates passed.

## 5. Actions that remain Owner-only

This proposal grants no authority to:

- change repository visibility, ownership, collaborators, teams, branch protection, rulesets, GitHub App permissions, secrets, or security settings;
- add or remove repositories from the approved fleet registry or expand the approved task scope;
- create or merge Mother PRs, top-level integration PRs, or governance / authorization amendments;
- modify the GUP six-hub program scope, dependencies, architecture, or expiry;
- perform security remediation PRs, dependency upgrades with material risk, or broad refactors unless separately authorized;
- delete branches, force-push, rewrite history, close PRs to manipulate counts, or delete repository content;
- create releases, deployments, publications, billing changes, or production changes;
- access private repositories or private data.

The three excluded repositories in Section 2 remain excluded even if this proposal is approved.

## 6. Relationship to the seven-repository GUP delegation

The existing GUP amendment remains the controlling authorization for GUP program Child PRs in its seven named repositories and for the GUP-specific scope, dependencies, and expiry.

This proposal is a separate, general routine Child-PR delegation for eligible public-fleet repositories. It does not expand the GUP six-hub program, add GUP repositories, change its architecture, or extend its expiry.

Where a PR is part of the formal GUP six-hub program, the GUP authorization and its stricter program-specific gates continue to apply. Where a normal Child PR is outside that program, this proposed public-fleet delegation applies only after this PR is merged and only within Sections 2–5.

## 7. Trigger and operating model

- Each `♾️` starts one bounded work session; it does not create background execution.
- The assistant selects the next meaningful, eligible, non-duplicate task from the approved public registry.
- Inspect before writing; one task, one repository, one Child PR.
- Continue to another independent task only when it is already authorized and safe.
- Never promise a fixed number of PRs or merges; repository quality and merge gates control the work.
- Preserve all PR history. Never delete or close PRs to manipulate counts.

## 8. Effective date, review, and revocation

This proposal is **not active** until ABU TAHER merges this exact PR.

After merge, the delegation remains subject to:
- GitHub platform controls and target-repository policies;
- all required checks and authorized human reviews;
- the scope and exclusions in this document;
- ABU TAHER's right to revoke or narrow the delegation at any time.

The Owner may amend, suspend, or revoke this delegation through a separately reviewed governance change. No setting, branch protection rule, permission, or automation is changed by this document itself.

---

**ABU TAHER — HUMAN OWNER / FINAL AUTHORITY**  
**DIAMOND KING ASSISTANT — PROPOSED DELEGATED ROUTINE EXECUTOR**

**YOU ASSIST, I LEAD. GITHUB PROVES.**
