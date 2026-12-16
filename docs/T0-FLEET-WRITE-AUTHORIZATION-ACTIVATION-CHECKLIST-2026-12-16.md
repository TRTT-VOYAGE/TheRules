# T-0 — Fleet Write Authorization Activation Checklist

**Owner:** Abu Taher  
**Governance repository:** `TRTT-VOYAGE/TheRules`  
**Master PR:** [#194](https://github.com/TRTT-VOYAGE/TheRules/pull/194)  
**Date:** 2026-12-16  
**Status:** IMPLEMENTED — activation procedure and offline reference gate; live fleet grants NOT VERIFIED.

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

## 1. Purpose

Prepare a safe, zero-additional-cost path for the Owner to authorize Spider Web write preparation across the intended 104-repository fleet. This checklist describes the actions needed to activate that authority without pretending that a policy document or merged PR changes GitHub App installation permissions.

**Merging PR #194 adopts the policy and checklist only. It does not, by itself, grant a GitHub App new permissions or authorize a write to every repository.** Live activation requires the Owner-controlled gates below.

## 2. Target write model

After activation, and only for a repository with a verified exact-scope grant, the permitted automation actions may be:

- Create an isolated feature branch.
- Create or update files within the exact approved path list.
- Create or update a pull request for that approved change.

The following remain prohibited for the agent/Spider Web:

- Push to `main`, `master`, or any default branch.
- Merge or self-approve a pull request.
- Force-push or delete branches.
- Deploy, publish, change DNS, change repository settings, alter secrets, or change account/security settings.
- Run or dispatch GitHub Actions for this programme.
- Expand a grant from one repository, Child Trigger, branch, path, action, or base SHA to another.

The Owner retains review and merge authority.

## 3. Activation gates — required order

### Gate A — Owner merge

1. Review the complete PR #194 diff and current-head checks.
2. Merge only when satisfied.
3. Record the actual merge commit SHA. An open PR, successful local test, or policy approval is not a merge.

### Gate B — Verify the exact 104-repository inventory

Create an access-controlled inventory containing exactly 104 distinct canonical `OWNER/REPOSITORY` names. For every row, verify:

- Repository ID and canonical full name.
- Owner identity (expected Owner account ID: `112194363` for `TRTT-VOYAGE` repositories).
- Visibility, archived state, and default branch.
- Current default-branch/base SHA and observation timestamp.
- GitHub App installation identity and whether that exact repository is selected in the installation.
- Existing branch protection/rulesets and any restrictions that prevent the proposed workflow.

Reject duplicate names, unknown owners, archived repositories unless explicitly approved, missing SHAs, inaccessible repositories, and repositories not selected in the App installation. Do not infer missing rows or use a wildcard such as `*`.

**Current evidence:** the complete 104-row inventory and its live App installation coverage are NOT VERIFIED. The six-repository programme baseline is not a substitute for the 104-row inventory.

### Gate C — Configure the GitHub App installation

In the Owner-controlled GitHub App settings, select only the verified target repositories (not “all repositories” unless the Owner deliberately chooses that setting and records the risk).

Minimum App permissions for branch/file/PR preparation:

| GitHub App permission | Setting |
|---|---|
| Metadata | Read-only (required platform baseline) |
| Contents | Read and write |
| Pull requests | Read and write |
| Administration | No access |
| Actions | No access |
| Workflows | No access |
| Secrets | No access |
| Deployments | No access |
| Environments | No access |
| Organization members / billing | No access |

If GitHub's current permission labels or available scopes differ, stop and inspect the current App settings rather than guessing. Do not grant administration or broad account permissions to make the workflow work.

After saving, read back the App's selected repository list and granted permission summary. Record a safe evidence reference and timestamp; never copy an App private key, installation token, PAT, or secret into this repository or chat.

### Gate D — Owner-approved per-repository grant envelope

Prepare one append-only grant row per repository. The envelope may group the 104 rows for convenient Owner review, but each row must remain independently scoped and verifiable.

Every row must include:

- Immutable `approval_id`, Owner batch ID, Child Trigger ID.
- Exact canonical repository name and verified repository ID.
- Exact action allowlist: only `create_branch`, `create_file`, `update_file`, and/or `create_pull_request`.
- Exact allowed file paths; no wildcard paths.
- Exact feature branch name; no default branch.
- Expected base SHA.
- Stable change-scope ID and policy version.
- Verified Owner approval evidence reference and approval timestamp.
- Inventory evidence reference and App installation-scope evidence reference.
- Expiry timestamp, revocation state, and one-time consumption state.

No global `*` repository/action/path grant is allowed. A single Owner envelope may approve many exact rows, but it cannot omit the row-level fields or silently authorize new repositories later. Any changed base SHA, path, branch, action, or Child Trigger requires a refreshed grant.

### Gate E — Branch protection and one-repository pilot

1. Verify the target repository requires pull requests and preserves Owner review/merge.
2. Verify automation cannot bypass protections or write to the default branch.
3. Use one Owner-selected pilot repository and one minimal path grant.
4. Confirm branch creation, exact-path commit, PR creation, denial of out-of-scope writes, and Owner-only merge.
5. Read back the branch, commit SHA, PR, checks, and audit evidence.
6. Stop on any unexpected permission, missing protection, stale base SHA, conflict, quota response, or unexplained side effect.

### Gate F — Staged fleet activation

Only after Gates A–E pass, enable additional repositories in small, Owner-approved batches. Each delivery uses an isolated repository-specific branch and PR. A failure in one repository must not broaden permissions or mutate another repository. Record `NO_CHANGE_REQUIRED`, `BLOCKED_PERMISSION`, `BLOCKED_DEPENDENCY`, `BLOCKED_CONFLICT`, `INACCESSIBLE`, or `NOT_INSPECTED` truthfully.

## 4. Cost and quota boundary

This plan introduces no new paid service, external API, dependency, hosting service, or metered provider. GitHub's native App/API use is still subject to current platform quotas, rate limits, policy terms, and possible plan constraints. Zero additional cost is a target, not a promise of unlimited API capacity or perpetual free operation. Unknown pricing or quota behaviour fails closed.

## 5. Current status

- **PASS:** exact-scope authorization design and local synthetic evaluator are documented.
- **PASS:** merge/approve, deploy, default-branch writes, force-push, branch deletion, wildcard paths, stale base SHA, expired/revoked/consumed grants are denied by the reference tests.
- **NOT TESTED:** live GitHub App settings, live installation selection, branch protection enforcement, production Spider Web dispatch, concurrent multi-repository writes, and API quota behaviour.
- **NOT VERIFIED:** complete 104-repository inventory, all 104 App installation grants, all 104 branch-protection states, and current platform pricing/quota state.
- **BLOCKED:** cross-repository writes remain blocked until the Owner completes Gates A–E and supplies verified per-repository grants. The policy does not create platform permissions.

## 6. Owner action after merge

The Owner must configure the GitHub App in GitHub settings, verify its selected repository list and minimum permissions, approve the exact 104-row inventory/grant envelope, and select the pilot repository. No token or secret is required in the PR.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
