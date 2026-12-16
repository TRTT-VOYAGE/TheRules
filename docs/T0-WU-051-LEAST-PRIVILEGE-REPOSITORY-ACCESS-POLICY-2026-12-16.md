# T-0/WU-051 — Least-Privilege Repository Access Policy

**Status:** IMPLEMENTED — policy definition only  
**Observed:** 2026-12-16  
**Owner batch:** T-0  
**Dependency:** WU-008 repository/path authorization matrix  
**Canonical routing plane:** existing Spider Web  
**Master PR:** [#194](https://github.com/TRTT-VOYAGE/TheRules/pull/194)

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

## 1. Purpose

Define repository- and action-specific permissions for the existing Spider Web fan-out design. The policy is default-deny: a technically available GitHub permission is not programme authorization.

This document extends the existing WU-008 authorization matrix as a policy contract. It does not grant new permissions, activate a dispatcher, or authorize cross-repository writes.

## 2. Permission decision

A requested action is allowed only when every condition is true:

1. The repository exists in the current Owner-approved canonical inventory.
2. The repository is explicitly allow-listed for the requested action.
3. The exact Child Trigger, delivery identity, branch, path scope, and action are within the approved grant.
4. The grant is current, not expired or revoked, and its policy version matches.
5. The source and target base SHAs have been captured and pass freshness checks.
6. Required dependencies and conflict checks have passed.
7. The action does not violate repository protection, programme restrictions, or Owner-only controls.

If any condition is missing, ambiguous, stale, or false, deny the action and record a reason. No wildcard repository, path, branch, or action grants are permitted.

## 3. Action classes

| Action | Default | Required authorization |
|---|---|---|
| Read public repository metadata/files | DENY until inventory/read scope confirms | Explicit repository read scope |
| Read private repository content | DENY | Separate explicit Owner authorization and supported access |
| Create feature branch | DENY | Repository + branch namespace + Child Trigger grant |
| Create/update file or commit | DENY | Repository + exact path scope + approved change scope |
| Open/update PR | DENY | Repository + base/head + change identity grant |
| Rerun workflow / dispatch Actions | DENY | Separate explicit action grant; programme currently prohibits Actions |
| Merge PR | DENY | Owner action only; no agent automation |
| Push to default branch | DENY | Prohibited by current programme contract |
| Force-push / delete branch | DENY | Prohibited by current programme contract |
| Deploy, publish, change DNS/secrets | DENY | Outside this policy; separate Owner authorization required |

Read permission does not imply write permission. Branch or commit permission does not imply PR, merge, or deployment permission.

## 4. Current six-repository programme boundary

The current WU-008 matrix remains authoritative for the six inspected repositories:

- `TRTT-VOYAGE/TheRules`: scoped T-0 documentation write preparation on the active T-0 feature branch and batch-scoped `docs/T0-*.md` evidence paths only; Owner merges.
- `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`: READ-ONLY.
- `TRTT-VOYAGE/ABU-TAHER`: READ-ONLY.
- `TRTT-VOYAGE/TRTT-CLIENTFLOW`: READ-ONLY.
- `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`: READ-ONLY.
- `TRTT-VOYAGE/GitHub-SEO-Spider-Web-`: READ-ONLY.

This list is the six-repository evidence boundary, not the claimed complete 104-repository inventory. Do not infer the remaining repository names or permissions.

## 5. Spider Web fan-out grant model

Every proposed delivery must carry a narrowly scoped grant with these fields:

- `grant_id` — stable unique approval identity.
- `owner_batch_id` and `child_trigger_id` — exact work envelope.
- `repository_full_name` — one exact repository.
- `actions` — explicit enumerated actions; no wildcard.
- `branch_pattern` — exact permitted branch namespace.
- `allowed_paths` — exact paths or reviewed path prefixes.
- `change_scope_id` — approved change intent.
- `base_sha` — expected target base commit.
- `policy_version` — policy version used for the decision.
- `approved_by`, `approved_at`, `expires_at`, and optional `revoked_at`.
- `evidence_ref` — durable reference to the Owner decision.

A grant for one Child Trigger does not authorize another Child Trigger. A grant for one repository does not authorize another repository. A grant for one path does not authorize sibling paths.

## 6. Enforcement and failure behaviour

- Evaluate authorization before branch creation and again before every write-capable operation.
- Fail closed if the inventory, grant, policy version, repository identity, path, branch, or base SHA cannot be verified.
- Reject path traversal, ambiguous normalization, wildcard expansion, and unlisted paths.
- Reject default-branch writes, force-push, branch deletion, automatic merge, and unauthorized workflow execution.
- Revoke or expire grants without deleting their audit history.
- Record the decision, actor, exact scope, policy version, source/base SHA, timestamp, and denial reason. Do not store credentials, tokens, private keys, or unnecessary personal data in the audit record.
- A permission failure blocks only that repository delivery; it must not silently broaden permission or mutate another delivery.

## 7. Relationship to the 50 × 104 design

The first 50 Child Triggers may evaluate all 104 entries only after the canonical inventory is Owner-approved. Evaluation is not write authorization.

For each Child Trigger/repository pair, the router records one disposition: `PR_REQUIRED`, `NO_CHANGE_REQUIRED`, `BLOCKED_PERMISSION`, `BLOCKED_DEPENDENCY`, `BLOCKED_CONFLICT`, `INACCESSIBLE`, or `NOT_INSPECTED`.

A separate repository-specific PR may be prepared only for `PR_REQUIRED` after the exact grant is verified. The current policy leaves the other five mandatory repositories read-only and does not authorize 104-repository PR creation.

## 8. Acceptance and evidence boundary

- **PASS — policy definition:** default-deny, repository/action/path scoping, grant fields, expiry/revocation, and failure-closed behaviour are specified.
- **PASS — dependency inspected:** WU-008 matrix defines TheRules-only scoped write preparation and five read-only repositories.
- **NOT TESTED:** executable policy evaluator, adversarial authorization fixtures, token/App permission enforcement, and integration with the Spider Web runtime.
- **NOT VERIFIED:** complete 104-repository inventory and per-repository grants.
- **BLOCKED:** cross-repository writes under the current programme authorization.

This WU is a policy-definition deliverable only. It must not be described as a running access-control system or as authorization to create PRs across the fleet.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


---

## 9. Owner-requested 104-repository activation path (2026-12-16)

The Owner requested that this policy be prepared for write-capable Spider Web operation across the intended 104-repository fleet, with the Owner retaining merge authority. The implementation path is documented in [Fleet Write Authorization Activation Checklist](T0-FLEET-WRITE-AUTHORIZATION-ACTIVATION-CHECKLIST-2026-12-16.md).

This changes the policy design from a permanent five-repository read-only assumption to a **grantable, per-repository activation model**. It does not silently activate those grants:

- The five repositories in the current WU-008 matrix remain read-only until their exact grant rows pass all gates.
- The other fleet repositories are not inferred from memory, search samples, or a target count.
- Exactly 104 unique repository identities, repository IDs, default branches, current base SHAs, and App installation selections must be verified before fleet activation.
- Each repository requires its own exact actions, paths, feature branch, Child Trigger, change scope, base SHA, expiry, revocation and evidence fields.
- Allowed automation actions are limited to feature-branch creation, exact-path file create/update, and PR create/update. Merge, self-approval, default-branch write, force-push, branch deletion, deploy, publish, settings, secrets and Actions remain denied.
- A single Owner approval envelope may contain 104 exact rows for review convenience; it is not a wildcard grant and cannot omit any row-level field.

**PR merge effect:** Owner merge adopts this policy/checklist. It does not configure GitHub App permissions, select repositories in an installation, or substitute for the 104 exact grant records.

- **PASS:** activation procedure and exact-scope grant model documented.
- **NOT TESTED:** live GitHub App permission/installation configuration, live enforcement, pilot repository write/PR flow and Spider Web runtime dispatch.
- **NOT VERIFIED:** complete 104-repository inventory, installation coverage, branch protection and per-repository grants.
- **BLOCKED:** cross-repository writes remain blocked until the Owner completes the activation gates and verified grant evidence exists.

No platform settings, App permissions, other repositories or runtime services were changed.
