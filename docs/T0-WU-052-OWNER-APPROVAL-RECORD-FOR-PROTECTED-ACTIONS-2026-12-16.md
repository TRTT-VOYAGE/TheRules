# T-0/WU-052 — Owner Approval Record for Protected Actions

**Status:** IMPLEMENTED — approval-record contract defined; no Owner approval is created by this document.  
**Owner batch:** `T-0`  
**Child Work Unit:** `WU-052`  
**Dependencies:** WU-033 (append-only event identity and authorization evidence); WU-051 (least-privilege repository access policy).  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Date:** 2026-12-16

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

## 1. Purpose

Define a durable, scope-bound record that proves the Owner explicitly approved one protected action. An approval is not inferred from a Trigger, conversation context, repository visibility, prior approval, a successful check, or an assistant assertion.

This is a documentation contract. It does not create an approval, grant repository permissions, authenticate an actor, or implement runtime enforcement.

## 2. Required approval record

Every protected-action approval MUST contain the following fields:

| Field | Requirement |
|---|---|
| `approval_id` | Immutable, globally unique identifier; never reused. |
| `owner_batch_id` | Exact Owner batch identifier. |
| `child_trigger_id` | Exact Child Trigger / Work Unit identity requesting the action. |
| `repository` | Canonical `OWNER/REPOSITORY` name; one repository only. |
| `action` | Exact enumerated action (for example, create-branch, commit-file, open-pr, merge, deploy); no wildcard or implied action. |
| `paths` | Explicit normalized path list. Empty means no file-path permission; wildcard paths are prohibited. |
| `branch` | Exact branch name or narrowly defined branch identity; no default-branch write unless separately and explicitly authorized. |
| `expected_base_sha` | Exact base commit SHA against which the approval was evaluated. |
| `change_scope` | Human-readable bounded purpose plus stable change/scope identifier. |
| `approval_actor` | Verified Owner identity from the trusted authorization channel. |
| `approved_at` | Timestamp with timezone in ISO 8601 format. |
| `expires_at` | Mandatory expiry timestamp; approval is invalid at or after expiry. |
| `revoked_at` | Null until revoked; otherwise timestamp with timezone. |
| `revocation_reason` | Required when revoked; immutable after recording. |
| `policy_version` | Exact WU-051 policy version/hash used for the decision. |
| `evidence_ref` | Durable reference to the Owner's approval evidence; never a secret or credential. |
| `consumed_at` | Null until the one-time authorization is consumed; otherwise timestamp. |
| `consumption_ref` | Exact operation/commit/PR evidence that consumed the approval. |

## 3. Exact-scope binding

An approval authorizes only the tuple:

`owner_batch_id + child_trigger_id + repository + action + paths + branch + expected_base_sha + change_scope + policy_version`

Any change to any tuple member invalidates the approval for the proposed operation and requires a new Owner approval. Approval for one repository cannot authorize another repository. Approval for branch creation does not authorize file writes, PR creation, merge, deployment, or any other action. Approval for one Child Trigger cannot be reused by another Child Trigger.

The authorization evaluator MUST compare the requested operation against every bound field before performing the action. Missing, ambiguous, stale, mismatched, expired, revoked, already-consumed, or unverifiable approval evidence MUST fail closed.

## 4. Replay, expiry and revocation

- Each approval is single-use for its exact protected operation. A consumed approval MUST NOT be replayed.
- An idempotency key and immutable approval ID MUST be recorded with the consuming event.
- A duplicate request with the same operation identity returns the prior disposition; it MUST NOT repeat the protected side effect.
- A different payload or scope under the same identity is a conflict and MUST be rejected without mutating the original record.
- Expiry is checked immediately before the protected action, not only when the approval is created.
- Revocation takes effect immediately when observed. A revoked approval cannot be restored; issue a new approval record if the Owner wishes to authorize a new operation.
- If the expected base SHA changes, stop and request a new approval bound to the refreshed SHA.

## 5. Authority and non-inference rules

1. Only the Owner may issue the approval. The assistant MUST NOT create, sign, infer, backdate, or fabricate an Owner approval.
2. A user Trigger requests work; it is not automatically an approval for every protected action or every repository.
3. Read permission does not imply write permission. A WU-051 grant and this approval record are both required where policy requires them.
4. Approval does not override repository protections, platform permissions, legal restrictions, dependency gates, or the Owner's merge boundary.
5. The assistant may prepare a proposed approval record with status `WAITING_FOR_OWNER`; it MUST remain non-authorizing until verified Owner evidence is attached.
6. No token, password, private key, session cookie, or other secret may be stored in the record or its evidence reference.

## 6. Decision outcomes

| Outcome | Meaning |
|---|---|
| `APPROVED_EXACT_SCOPE` | Verified Owner approval matches every required field and is valid for one use. |
| `WAITING_FOR_OWNER` | No verified Owner approval evidence exists. |
| `REJECTED_SCOPE_MISMATCH` | Requested operation differs from the approved tuple. |
| `REJECTED_EXPIRED` | Approval expiry has passed. |
| `REJECTED_REVOKED` | Approval has been revoked. |
| `REJECTED_REPLAY` | Approval was already consumed. |
| `REJECTED_STALE_BASE` | Expected base SHA no longer matches. |
| `REJECTED_UNVERIFIABLE` | Actor, evidence, policy version, or record integrity cannot be verified. |

## 7. Evidence and audit requirements

Approval creation, verification, consumption, rejection, expiry and revocation are append-only events. Each event references the immutable `approval_id`, actor, timestamp, requested scope, decision, policy version and evidence reference. Corrections are new linked events; historical records are never silently overwritten or deleted.

The public audit record MUST contain no secrets or sensitive personal data. A public evidence reference may point to a suitably access-controlled Owner decision record without exposing its private contents.

## 8. Acceptance and verification boundary

- **PASS — contract completeness:** all required scope, actor, time, expiry, revocation, policy and replay fields are defined.
- **PASS — dependency inspection:** WU-033 event identity and WU-051 least-privilege policy are named as prerequisites.
- **NOT TESTED:** schema validation, positive/negative fixtures, cryptographic/trusted-channel identity verification, one-time consumption enforcement, expiry/revocation enforcement, concurrency/race handling and runtime integration.
- **NOT VERIFIED:** no live Owner approval record or verified approval evidence is asserted by this deliverable.
- **BLOCKED:** protected actions remain blocked unless WU-051 authorization and a separately verified, exact-scope Owner approval both permit the operation.

## 9. Change boundary

This deliverable changes only TheRules documentation on the existing T-0 PR branch. It does not change the canonical Blueprint, grant cross-repository write access, execute protected actions, modify other repositories, add GitHub Actions, merge a PR, or deploy software.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


---

## 10. Fleet approval envelope and per-repository grant rows (2026-12-16)

For the Owner-requested 104-repository activation, one Owner-facing approval envelope may group the proposed rows, but authorization is evaluated independently for every repository/Child Trigger/action tuple.

Each row must bind:

`approval_id + owner_batch_id + child_trigger_id + repository_id + repository_full_name + actions + allowed_paths + branch + expected_base_sha + change_scope_id + policy_version + approval_actor + approved_at + expires_at + inventory_evidence_ref + installation_evidence_ref + evidence_ref`

The envelope is valid only when:

1. All 104 repository rows are unique and independently verified against the Owner-approved inventory.
2. Every row has exact non-wildcard actions, paths and feature branch.
3. The current GitHub App installation is verified to include that exact repository with the minimum required permission set.
4. Owner identity and approval evidence are verified through the trusted Owner channel.
5. The expected base SHA is still current immediately before the action.
6. The grant is unexpired, unrevoked, unconsumed and bound to the current policy version.

A PR merge approves the policy text only. It is not a signed fleet grant and must not be interpreted as a grant for every repository. The Owner must explicitly approve the exact envelope after the inventory and App installation evidence are available.

The agent may prepare an envelope template and validate synthetic rows, but must not populate missing repository names, fabricate Owner approval, or treat a boolean field in an offline fixture as cryptographic identity verification.

- **PASS:** row-level approval binding and grouped-envelope rules defined.
- **NOT TESTED:** schema enforcement, trusted-channel identity verification, cryptographic signatures, one-time consumption, expiry/revocation and concurrency in production.
- **NOT VERIFIED:** live 104-row approval envelope and its Owner evidence.
- **BLOCKED:** no protected cross-repository action is authorized by this document alone.
