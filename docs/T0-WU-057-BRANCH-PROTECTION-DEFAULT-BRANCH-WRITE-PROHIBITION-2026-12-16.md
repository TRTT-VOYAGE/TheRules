# T-0/WU-057 — Branch Protection and Default-Branch Write Prohibition

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

**Status:** TESTED — 12 local offline policy tests pass.
**Dependencies:** WU-051 (least-privilege repository access); WU-052 (exact-scope Owner approval).
**Repository:** `TRTT-VOYAGE/TheRules`
**Date:** 2026-12-16

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Objective

Prevent programme automation or assistant-operated workflows from writing directly to a repository's default branch or performing prohibited branch/merge/deployment actions. All permitted file changes must use a narrowly scoped feature branch and pass the WU-051 authorization and WU-052 exact-scope Owner approval checks.

This is a policy and offline reference-test deliverable. It does not configure GitHub branch protection settings or prove platform enforcement.

## 2. Protected-branch policy

- Treat `main` and `master` as protected default-branch names in the offline reference model. The actual default branch for each repository must be read from GitHub metadata; never infer it solely from a branch name.
- Reject file creation, file update, commit and branch-creation requests when the target ref is a default branch.
- Reject direct push, force-push, branch deletion, agent-initiated merge and deployment actions under the current programme contract.
- Do not use a privileged token or alternate API route to bypass a protected-branch rule.
- No branch protection bypass, administrator bypass, ruleset bypass or emergency override is implied by a Trigger.
- A feature-branch write is only eligible for consideration when repository/path/action scope is independently verified and a current, verified Owner approval matches the exact operation. Eligibility in this synthetic model is not a live authorization.

## 3. Required feature-branch controls

Before any permitted feature-branch write, the execution layer must independently verify:

1. Canonical repository identity and its actual default branch.
2. Exact Child Trigger and delivery/change identity.
3. Explicit WU-051 repository, action, branch and path grant.
4. WU-052 verified Owner approval bound to the exact action, paths, branch, expected base SHA and change scope.
5. Current policy version, approval expiry/revocation and one-time consumption state.
6. Fresh base SHA, dependency gates, conflict checks and repository-specific path ownership.
7. GitHub platform branch protection/ruleset configuration and required checks.

Any missing, stale, mismatched or unverifiable condition means deny. Never silently fall back to default-branch writes.

## 4. Offline regression coverage

- `scripts/test_branch_protection_policy.py` is a standard-library-only reference evaluator and unittest suite.
- `fixtures/branch-protection/fixtures.json` contains 12 synthetic cases.
- Coverage includes main/master file-write rejection, direct push, force-push, branch deletion, agent merge, deploy, missing exact scope, missing Owner approval, unknown action and invalid request.
- A fully scoped feature-branch update is classified as eligible by the reference model only; this does not execute or authorize a GitHub operation.

**Local offline result:** 12 of 12 unittest methods passed. The fixture-matrix test evaluates all 12 fixture records. No GitHub API mutation or repository code execution was performed by the tests.

## 5. Acceptance evidence and limitations

- **PASS:** direct default-branch write attempts are rejected by the offline reference model.
- **PASS:** direct push, force-push, branch deletion, agent merge and deploy are rejected.
- **PASS:** missing exact scope, missing Owner approval, unknown actions and invalid requests fail closed.
- **PASS:** exact-scope feature-branch operation is distinguished from prohibited default-branch operations.
- **NOT TESTED:** actual GitHub branch protection/ruleset configuration, administrator bypass settings, token/App permission enforcement, required-check enforcement, concurrent ref updates and live API rejection.
- **NOT VERIFIED:** branch protection state for all repositories in the proposed 104-repository fleet.
- **BLOCKED:** default-branch writes, force-push, branch deletion, agent merge and deployment remain prohibited by the current programme contract.

## 6. Change boundary

This WU changes only TheRules documentation, synthetic fixtures and a local offline test on the existing T-0 PR branch. It does not add GitHub Actions, configure platform rulesets, change the canonical Blueprint, grant permissions, create cross-repository PRs, merge, deploy or delete branches.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
