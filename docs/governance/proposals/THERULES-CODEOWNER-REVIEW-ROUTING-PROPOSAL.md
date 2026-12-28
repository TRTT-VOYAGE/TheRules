# Proposal — Repair TheRules Code-Owner Review Routing

- **Status:** PROPOSAL ONLY — awaiting Owner decision
- **Date:** 2026-12-28
- **Repository:** `TRTT-VOYAGE/TheRules`
- **Parent / Mother:** [TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)

## Observed issue

The current `.github/CODEOWNERS` contains the catch-all rule:

```
* @TRTT-VOYAGE
```

The active `Protect Main Branch` ruleset requires code-owner review. A PR authored by `TRTT-VOYAGE` therefore has an ambiguous/self-review routing problem: the catch-all code owner is also the PR author. The ruleset read-back reports code-owner review required, no bypass actors, and `current_user_can_bypass = never`.

Child PR #284 was merged after the Owner's explicit one-PR waiver; that event does not repair the underlying CODEOWNERS/ruleset design and must not be treated as evidence that the routing problem is resolved.

## Review routing — acceptance model

![Protected PR code-owner review routing](../../assets/brand/therules-codeowner-review-routing.svg)

A pull request must resolve to an independent, eligible human reviewer. Exact-head required checks and the GitHub-enforced review must both pass before merge. If ownership cannot be resolved, keep the PR blocked and obtain the Owner's decision; do not self-approve, bypass or weaken the gate.

## Proposed remediation options — Owner decision required

### Option A — Independent maintainer team
Replace the catch-all owner with a dedicated, independently staffed GitHub team (for example, an Owner-approved maintainers team) whose eligible reviewers are not the PR author. Confirm team membership, repository access and availability before activating the rule.

### Option B — Path-specific ownership
Use narrow CODEOWNERS entries for governance, workflow, application and documentation paths. Assign each sensitive path to an independent team or named reviewer, with a deliberate fallback for unowned paths. Avoid a catch-all owner that resolves to the same automation identity opening the PR.

### Option C — Adjust the ruleset review requirement
If the Owner does not want mandatory code-owner approval, consider disabling only `require_code_owner_review` while retaining the other protections and required checks. This changes the review model and should be selected only after explicit Owner decision.

## Rollout and acceptance checklist

1. Owner selects A, B or C (or a combination).
2. Validate the selected team/individual is independent of the PR author and has effective review permission.
3. Prepare the CODEOWNERS/ruleset changes in a separate, reviewed change after the Owner's decision.
4. Verify GitHub's resolved code owners for representative paths and confirm a test PR receives the intended reviewer.
5. Verify the ruleset and merge gates by live read-back; document any bypass actor (ideally none) and rollback plan in Mother #682.

## Explicit non-actions

- No CODEOWNERS file was changed.
- No ruleset, branch protection, review requirement, bypass actor or repository setting was changed.
- No merge-policy weakening or platform bypass was attempted as part of this proposal.
- This is not authorization to apply any option. **Owner decision pending.**

## Evidence and lineage

- Waiver-related Child PR: [#284](https://github.com/TRTT-VOYAGE/TheRules/pull/284), merged at `470db17a26e0b3d3e6aa18413a80e0dd8e8482b0`.
- Active ruleset: `Protect Main Branch` (ID `29175736`).
- Parent / Mother: [#682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682).
