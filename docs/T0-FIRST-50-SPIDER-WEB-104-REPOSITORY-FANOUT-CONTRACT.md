# T-0 First-50 Child Trigger Spider Web Fan-Out Contract

**Status:** OWNER-DIRECTED DESIGN / NOT ACTIVATED  
**Governance repository:** `TRTT-VOYAGE/TheRules`  
**Canonical routing plane:** the existing Spider Web architecture and router  
**Scope:** the existing first-50 Child Work Units in the canonical T-0 register

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

## 1. Owner direction

The Owner's requested operating model is:

- Each of the first 50 Child Triggers is a distinct work envelope.
- Each Child Trigger is routed through the existing Spider Web control plane.
- Each Child Trigger evaluates the full approved 104-repository target inventory.
- Repository work is isolated: a repository-specific change is delivered through its own branch, commit(s), and pull request.
- PRs from different Child Triggers and different repositories must not share mutable branches or overwrite each other's changes.
- The existing one-million Trigger Blueprint and existing Spider Web remain canonical. This document adds a fan-out delivery contract; it does not create another Trigger hierarchy, router, or source of truth.

This is a target architecture, not a claim that 50 fan-outs, 104-repository writes, or 5,200 PRs have been executed.

## 2. Existing Spider Web integration

Use the existing Spider Web components without duplication:

1. Existing Owner Control Plane — owner decisions, target authorization, release approval.
2. Existing Master Trigger Registry — canonical Trigger identity and lifecycle.
3. Existing Router / Orchestrator — deterministic routing and policy checks.
4. Existing Logical Capability Catalog — repository capability and ownership metadata.
5. Existing Execution Plane — future gated delivery adapter; currently not enabled.
6. Existing Evidence Plane — append-only routing, authorization, PR, CI, and recovery evidence.

The current router's `ROUTED_NOT_EXECUTED` result remains truthful. Routing does not create a branch, commit, PR, or remote write.

## 3. Fan-out identity

Every work delivery must have a stable compound identity:

`<owner-batch>/<child-trigger>/<repository>/<change-scope>`

Required identity fields:

- `owner_batch_id`
- `child_trigger_id` (one of the existing first-50 Child Work Units)
- `repository_full_name` (from the approved 104-repository inventory)
- `change_scope_id`
- `source_blueprint_sha`
- `target_base_sha`
- `policy_version`

A retry must reuse the same identity and idempotency key. A changed scope or changed target base must create a new reviewed delivery attempt, not silently mutate an unrelated PR.

## 4. Repository-isolated PR contract

For every authorized repository with an actual applicable change:

1. Read the repository passport, default branch, current base SHA, open PRs, branch protections, and applicable policy.
2. Check for an existing PR with the same child-trigger/repository/change-scope identity. Reuse/update only the matching delivery branch; never create a duplicate.
3. Create a unique branch scoped to the child Trigger and repository. Never share a feature branch across repositories or Child Triggers.
4. Apply only files owned by that repository and only the approved change scope.
5. Commit with a stable traceable message containing the Child Trigger and delivery identity.
6. Open one repository-scoped PR, linking it to the master evidence record and the related Trigger.
7. Run the repository's available required checks; record unavailable checks as `NOT TESTED`.
8. Read back the PR, changed paths, head/base SHAs, check conclusions, and mergeability.
9. Keep the PR open for Owner review. No automatic merge.

A GitHub PR belongs to one repository only. There is no cross-repository PR.

## 5. Conflict isolation and ordering

The orchestrator must enforce all of the following before any write is enabled:

- **Repository lock:** serialize writes to the same repository when two deliveries may touch overlapping paths.
- **Path ownership:** maintain a manifest of files/directories owned by each change scope; reject overlapping scopes unless an explicit dependency permits sequencing.
- **Base freshness:** capture the target base SHA before editing; re-check it immediately before PR creation.
- **Branch uniqueness:** branch names include batch, Child Trigger, and a short repository/scope key; never reuse another Trigger's branch.
- **Idempotency:** duplicate requests resolve to the existing delivery record and do not create another commit or PR.
- **Dependency graph:** upstream PRs must reach their required acceptance state before dependent work begins; do not assume merge order.
- **Conflict response:** if base drift, overlapping ownership, merge conflict, duplicate PR, or failed required checks is detected, stop that repository delivery and mark it `BLOCKED`; do not force-push or rewrite history.
- **Independent failure:** one repository failure must not corrupt or silently cancel the other repository delivery records.
- **Audit evidence:** record every policy decision, source SHA, target SHA, branch, commit, PR URL, check result, and recovery action append-only.

## 6. 104-repository inventory and applicability

The 104 targets must come from one canonical, Owner-approved repository inventory. Do not infer repository names, include private repositories by accident, or treat a historical count as a current verified inventory.

For each Child Trigger, evaluate all inventory entries and record exactly one disposition:

- `PR_REQUIRED` — an authorized, concrete change applies to this repository.
- `NO_CHANGE_REQUIRED` — inspected; no repository change is warranted.
- `BLOCKED_PERMISSION` — write authorization is absent.
- `BLOCKED_DEPENDENCY` — prerequisite is not accepted.
- `BLOCKED_CONFLICT` — an overlap, base drift, duplicate, or merge conflict exists.
- `INACCESSIBLE` — repository could not be inspected.
- `NOT_INSPECTED` — no evidence yet.

Do not create empty or meaningless PRs merely to satisfy a numerical quota. The requested 104-way fan-out means every repository is evaluated for every Child Trigger; a PR is created only when a real, authorized change exists. This prevents no-op PR noise and reduces avoidable conflicts.

## 7. Current authorization gate

The current TheRules execution contract authorizes TheRules as the only write/merge-preparation repository; the other repositories remain read-only unless the Owner changes that policy explicitly. Therefore:

- This document may define the intended 104-repository fan-out.
- No cross-repository write, branch creation, commit, or PR is enabled by this document.
- The 104-repository inventory must be refreshed and approved.
- A least-privilege GitHub App or equivalent authorized identity, per-repository allowlist, and explicit Owner-approved write scope are prerequisites.
- Production dispatch, queues, background workers, automatic scheduling, and cross-repository automation remain `NOT IMPLEMENTED` / `NOT TESTED`.
- Existing governance constraints (including no GitHub Actions for this programme) remain in force unless the Owner explicitly revises them.

## 8. Acceptance gates before activation

- [ ] The canonical 104-repository inventory is complete, current, and Owner-approved.
- [ ] The Owner has explicitly approved write scope for each eligible repository.
- [ ] Repository passports and default-branch SHAs are refreshed.
- [ ] The existing Spider Web router is extended or integrated without creating a competing Blueprint.
- [ ] Stable fan-out identity and idempotency are tested.
- [ ] Path ownership, repository locks, base-drift detection, and conflict-stop behavior are tested.
- [ ] Duplicate-PR detection and retry/recovery are tested.
- [ ] Per-repository PR creation is tested in an explicitly authorized test scope.
- [ ] CI/check evidence and post-PR read-back are verified.
- [ ] Owner review and merge remain mandatory.

## 9. Truthful current state

- **DESIGN RECORDED:** first-50 Child Trigger → existing Spider Web → approved 104-repository inventory → repository-isolated delivery records.
- **NOT IMPLEMENTED:** live fan-out dispatcher, queue, repository locks, path-ownership service, and automated PR creation.
- **BLOCKED:** cross-repository writes by the current permission contract.
- **NOT VERIFIED:** a complete current 104-repository inventory and its per-repository write permissions.
- **NOT TESTED:** 50-by-104 fan-out, conflict-free concurrency, production throughput, and automated recovery.

The design does not claim that every Child Trigger has already produced 104 PRs. The Owner's requested fan-out is the target; GitHub read-back and evidence determine what has actually happened.
