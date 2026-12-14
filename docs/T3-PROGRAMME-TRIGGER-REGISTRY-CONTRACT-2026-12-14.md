# T-3 — Programme Trigger Registry Contract v1

**Date:** 2026-12-14  
**Owner:** Abu Taher  
**Governance repository:** `TRTT-VOYAGE/TheRules`  
**Status:** CONTRACT BLUEPRINT · NOT A RUNNING REGISTRY  
**Dependency:** T-2 PR #183 — this branch is intentionally stacked on T-2.  
**Programme target:** 1,000,000 independently verifiable Programme Triggers.

## 1. Purpose

Define stable identities and a versioned record contract for Programme Triggers, Owner Trigger batches and their 100 Child Work Unit slots. This is a data contract only. It does not create a database, queue, scheduler, worker, GitHub Issue, or automatic ChatGPT invocation.

The companion JSON Schema is `schemas/trtt-programme-trigger-registry-v1.schema.json` (Draft 2020-12).

## 2. Three independent identity namespaces

| Entity | Example | Meaning |
|---|---|---|
| Programme Trigger | `TRTT-P0000000001` | Globally unique work outcome; sequence 1–1,000,000 |
| Owner batch | `TRTT-O00001` | One explicit Owner-issued batch envelope |
| Child slot | `TRTT-O00001-WU001` | Slot 1–100 within one Owner batch |

Rules:

- IDs are identifiers, not proof of execution or completion.
- A Programme Trigger ID is allocated once and never reused, even if cancelled.
- An Owner batch has exactly 100 numbered slots; slots may remain unassigned.
- A child slot is not automatically a Programme Trigger. It becomes one only when a distinct bounded outcome is assigned a Programme Trigger ID.
- The 1,000,000 Programme Trigger target divided by 100 child slots per batch gives 10,000 Owner batches only when every slot is assigned one distinct Programme Trigger. Unassigned slots do not count as completed work.
- The sequence allocator must be atomic in any future runtime. This document does not implement an allocator.

## 3. Record contract

Each Programme Trigger record must preserve:

- Schema version and the three identity references.
- Owner namespace and one explicitly scoped repository.
- A bounded title, objective and acceptance criteria.
- Lifecycle state and risk tier.
- Exact read and write path scopes.
- Explicit dependencies on other Programme Trigger IDs.
- Evidence references with kind and observation timestamp.
- Stable idempotency key.
- Optional branch, head SHA and PR URL.
- Approval requirement/status and creation/update/verification timestamps.

The schema rejects unknown top-level and evidence fields. It intentionally contains no credential, token, password, private customer data or secret-value fields.

## 4. Lifecycle and evidence gates

`unassigned → planned → inspected → implemented → tested → pr_ready → merged → verified`

Exceptional states: `blocked`, `not_tested`, `not_verified`, `waiting_for_owner`, `cancelled`.

A transition is not valid merely because a record says so. A future transition service must check the previous state, actor authority, dependencies and evidence. In particular:

- `tested` requires recorded test evidence; otherwise remain `not_tested`.
- `pr_ready` requires a real PR URL and reviewed diff.
- `merged` requires GitHub-confirmed merged state and merge commit evidence.
- `verified` requires the post-merge acceptance checks and verification evidence.
- A deployment or live publication is a separate action with its own Owner approval; this registry status machine does not imply deployment.
- No task may be marked complete because a slot, issue, commit or PR merely exists.

## 5. Idempotency and event model requirements

A future implementation must derive or persist an idempotency key from the canonical Programme Trigger ID and immutable task intent. Re-delivery of the same key must return the same logical record and must not repeat side effects.

Each state transition should append a separate immutable event with:

- Stable event ID and Programme Trigger ID.
- Prior and next state.
- Actor identity and authorization basis.
- UTC timestamp.
- Evidence references and schema version.

The current record is a derived view of the event history, not a substitute for it. Event append must be atomic; concurrent duplicate delivery must produce one accepted transition. Conflicting payloads under the same idempotency key must fail closed for review.

## 6. Dependency, batch and merge behavior

- Dependencies are explicit Programme Trigger IDs; do not infer them from PR numbering.
- A dependent trigger may be prepared on a stacked branch, but cannot be independently merged ahead of its prerequisite.
- Batch Merge is supported: independent PRs can be reviewed and merged together when each targets a compatible base and has no unresolved dependency.
- A stacked PR must identify its parent PR and must be retargeted/rebased after its parent merges; verify the final diff before Owner merge.
- Repository-scoped PRs remain separate. One PR cannot represent source changes across multiple repositories.
- The Owner retains all merge authority. The AI does not self-approve or merge.

## 7. Existing OS-AI contract compatibility findings

Read-only inspection of public `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` found:

- `governance/schemas/kings-trigger-task-state.schema.json` is Draft 2020-12, schema version 1.0, and currently constrains `trigger_id` to integers 1–50.
- `governance/docs/KINGS-TRIGGER-DURABLE-TASK-STATE-V1.md` explicitly says runtime persistence is not yet wired into the trigger console.
- `governance/docs/KINGS-TRIGGER-GITHUB-QUEUE-V1.md` describes GitHub Issues as durable queue records and manual GitHub Actions dispatch; it says this is not an Agent Bridge or automatic ChatGPT wake-up.
- `operations/scripts/kings_trigger_queue.mjs` enforces the 1–50 trigger ID bound and derives `kings-trigger:<task_id>` as the queue idempotency key.

These are useful prior-art contracts, not proof of a million-record global registry. T-3 does not modify these files because OS-AI remains read-only under the current programme permission boundary.

## 8. Validation plan — not run

Before adopting this contract in a runtime:

1. Validate this schema with a Draft 2020-12 implementation.
2. Add positive fixtures for sequence 1 and 1,000,000, batch 1 and 10,000, child slots 001 and 100.
3. Add negative fixtures for sequence 0/1,000,001, child slot 000/101, malformed IDs, duplicate dependencies, unknown fields, invalid URLs and missing acceptance criteria.
4. Test lifecycle transition guards and evidence requirements.
5. Test idempotent replay and concurrent sequence allocation.
6. Reconcile all 100 child slots against the Owner batch manifest.
7. Test partition lookup, backup/restore and event-log replay at 1K, 10K, 100K and 1M synthetic records.

No schema validator or test suite was run in this T-3 documentation preparation. JSON structure was authored as a schema document and must receive independent machine validation before runtime adoption.

## 9. Mandatory six-repository T-3 record

T-3 follows the same mandatory six-repository boundary as T-0 through T-2:

| Repository | T-3 permission | T-3 result |
|---|---|---|
| `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website` | Read-only | No change; baseline snapshot inherited from T-2 audit, refresh required before any future write |
| `TRTT-VOYAGE/ABU-TAHER` | Read-only | No change; baseline snapshot inherited from T-2 audit, refresh required before any future write |
| `TRTT-VOYAGE/TRTT-CLIENTFLOW` | Read-only | No change; baseline snapshot inherited from T-2 audit, refresh required before any future write |
| `TRTT-VOYAGE/TheRules` | Sole currently merge-authorized repository | Two new T-3 contract files on a branch stacked on T-2 |
| `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` | Read-only | Schema, state and queue source inspected; no files changed |
| `TRTT-VOYAGE/GitHub-SEO-Spider-Web-` | Read-only | No change; baseline snapshot inherited from T-2 audit, refresh required before any future write |

The inherited baseline is not a claim that the five read-only repositories were freshly rechecked during T-3. Before any new batch changes or integration decision, refresh their metadata, commit SHA, open PR/issue counts and status evidence.

## 10. T-3 child-work ledger

| Child ID | Outcome | Status | Evidence |
|---|---|---|---|
| `T-3/WU-001` | Inspect existing OS-AI durable task schema, queue contract and builder | INSPECTED | Public files and SHAs recorded in tool evidence; no tests run |
| `T-3/WU-002` | Define Programme Trigger, Owner batch and Child slot identity namespaces | PR-READY | This document, Section 2 |
| `T-3/WU-003` | Define versioned registry record schema | PR-READY | Companion JSON Schema |
| `T-3/WU-004` | Define lifecycle, idempotency, dependency and Batch Merge gates | PR-READY | Sections 4–6 |
| `T-3/WU-005` | Record compatibility gaps and six-repository permissions | PR-READY | Sections 7 and 9 |
| `T-3/WU-006`–`T-3/WU-100` | No independent bounded outcome assigned | UNASSIGNED | No filler tasks created |

## 11. T-3 acceptance and Owner gate

T-3 is ready for Owner review only after both files are read back from GitHub and the PR diff is checked. The schema remains **NOT MACHINE-VALIDATED** and the registry remains **NOT IMPLEMENTED**.

**Current T-3 result:** contract blueprint prepared; runtime implementation NOT STARTED; schema validation NOT TESTED; capacity NOT TESTED; T-2 dependency must merge first; Owner review WAITING.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
