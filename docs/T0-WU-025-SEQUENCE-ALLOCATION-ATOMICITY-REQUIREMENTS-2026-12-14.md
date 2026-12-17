

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-025 — Sequence Allocation Atomicity Requirements

**Owner batch:** `T-0`
**Child Work Unit:** `T-0/WU-025`
**Status:** IMPLEMENTED — documentation contract only; **NOT TESTED**
**Date:** 2026-12-14
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## 1. Purpose

Define the correctness contract for allocating a globally unique Programme Trigger sequence and binding it to one immutable Programme ID, Owner batch and child slot. This document does not implement a database, allocator, lock, transaction or runtime.

## 2. Required invariants

1. **Uniqueness:** At most one committed Programme Trigger record may own a given global sequence and Programme ID. Enforce this with durable uniqueness constraints at the persistence layer; application-side pre-checks alone are insufficient.
2. **Atomic binding:** Sequence reservation, Programme ID creation, Owner batch/slot binding and the allocation event must commit as one logical transaction. No partially committed allocation may be visible as a valid record.
3. **Single allocation per slot:** A child slot may be bound to at most one Programme ID. Enforce a unique constraint on the canonical Owner batch ID plus child slot ID.
4. **Monotonicity:** Newly committed allocations use a sequence greater than every previously committed sequence. A sequence is never decremented, recycled or backfilled.
5. **Gaps are valid:** A failed or rolled-back transaction may consume an internal reservation depending on the storage engine. Gaps are acceptable; duplicate or reused sequences are not. Do not promise gapless numbering.
6. **Immutable identity:** Once committed, the Programme ID, sequence, Owner batch ID and child slot ID cannot be reassigned or silently rewritten.
7. **Idempotent retry:** A retry carrying the same stable allocation intent/idempotency key returns the original committed allocation. It must not allocate a second sequence.
8. **Conflicting retry:** Reuse of an idempotency key with a different payload must fail explicitly and leave the original record unchanged.
9. **Failure atomicity:** If any required write fails before commit, no valid partial allocation or success event may be exposed. A client timeout after commit must be resolved by lookup using the same idempotency key, not by issuing a new intent.
10. **Concurrent safety:** Concurrent allocators must serialize or use an equivalent compare-and-swap/transactional mechanism so two workers cannot commit the same sequence, Programme ID, or batch-slot binding.
11. **Cancellation:** Cancellation never releases the sequence or identity for reuse; see WU-024.
12. **Auditability:** The committed allocation event records the allocated identity, actor, timestamp, idempotency key reference and transaction outcome without storing secrets.

## 3. Required allocation transaction

A future persistence implementation must perform the following logical operation atomically:

1. Validate the Owner authorization, batch, slot and allocation payload.
2. Resolve the idempotency key. If an identical committed request exists, return its immutable result. If the payload conflicts, reject it.
3. Acquire a storage-enforced sequence allocation mechanism.
4. Reserve the next valid sequence and derive the canonical Programme ID.
5. Insert the Programme Trigger record and unique batch-slot binding.
6. Append the allocation event in the same transaction or through a rigorously specified transactional-outbox design.
7. Commit once; return success only after durable commit is confirmed.

If any step fails before commit, roll back all record/binding/event writes. If commit outcome is uncertain to the caller, retry or query with the original idempotency key.

## 4. Concurrency and recovery acceptance cases

A future executable test suite must include at least:

| Case | Required result |
|---|---|
| Two workers request allocation concurrently | Distinct committed sequences and IDs, or one explicit conflict; never duplicate ownership |
| Same request submitted concurrently twice | One logical allocation; both callers resolve to the same immutable result |
| Same idempotency key, different payload | Conflict; original record unchanged |
| Failure before transaction commit | No valid partial record, slot binding or success event |
| Caller timeout after successful commit | Retry resolves to the already committed allocation |
| Two requests target the same batch slot | At most one committed binding |
| Cancellation followed by new allocation | New identity/sequence; cancelled identity remains reserved forever |
| Process restart after commit | Durable lookup returns the same committed allocation |
| Sequence boundary exhausted | Fail closed; do not wrap, truncate or reuse an earlier value |

## 5. Storage design requirements

The eventual implementation must document its actual database/storage engine and isolation guarantees. It must identify:
- The unique constraints or equivalent durable enforcement for sequence, Programme ID, and batch-slot binding.
- The transaction isolation/locking or atomic counter primitive used.
- How idempotency records participate in the transaction.
- Whether event append is in-transaction or uses a transactional outbox with replay protection.
- Crash, timeout, deadlock, retry and recovery behaviour.
- The maximum supported sequence and explicit exhaustion behaviour.

A process-local counter, in-memory mutex, read-then-increment without durable compare-and-swap, or GitHub file read-modify-write is not sufficient proof of distributed atomicity.

## 6. Evidence boundary and status

- **Implemented:** this written contract and its acceptance cases are added to the T-0 register.
- **NOT TESTED:** no executable allocator, database transaction, concurrent worker test, crash test or persistence layer was built or run.
- **NOT VERIFIED:** no throughput, distributed locking, durability or million-record capacity claim is made.
- No schema file, runtime code, external repository or production service was changed.
- No GitHub Actions, paid service, merge or deployment was used.

## 7. Definition of done for a future implementation

WU-025 can advance beyond documentation-only IMPLEMENTED only after an authorized implementation provides reproducible tests for every case in Section 4, fetch-back/source evidence, and a review of the actual storage engine's documented guarantees. Capacity claims require a separately measured environment and workload report.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
