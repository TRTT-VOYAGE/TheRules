

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-024 — Non-Reuse Rules for Cancelled Programme Trigger IDs

**Observed at:** 2026-12-14T11:33:56.925Z
**Dependencies:** WU-021
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Normative rules

1. A Programme ID is a permanent identity once allocated. Cancellation changes lifecycle state; it never erases, frees or recycles the ID.
2. A cancelled record remains addressable by its original Programme ID and retains its original Owner batch, child slot, sequence, creation time and allocation evidence.
3. A replacement outcome must receive a new Programme ID and a new allocation event. It must not inherit the cancelled record's ID, idempotency key or completion evidence.
4. A cancelled slot is not automatically reusable. Reuse of the physical slot position requires an explicit new allocation event and a separately assigned new Programme ID; the audit trail must preserve the prior cancelled allocation.
5. The global sequence is never decremented or backfilled after cancellation. Gaps in sequence values are valid and permanent.
6. A duplicate create request for an already allocated Programme ID must be rejected or return the existing immutable record; it must never overwrite the cancelled record.
7. Cancellation requires an authorized lifecycle transition and a reason/evidence record. This document does not grant permission to cancel any live record.
8. Programme counters count each allocated Programme ID once. Cancelled IDs remain in the allocated/created total, but are excluded from active-work and successful-completion totals. A cancelled record must never count as TESTED, MERGED or VERIFIED unless those states were genuinely reached before a separately authorized cancellation; cancellation does not erase historical evidence.

## Illustrative transition examples

| Event | Programme ID | Sequence | Result |
|---|---|---:|---|
| Allocate outcome A | TRTT-P0000000042 | 42 | New permanent identity |
| Cancel outcome A | TRTT-P0000000042 | 42 | Same record, status becomes cancelled |
| Allocate replacement outcome B | TRTT-P0000000043 | 43 | New identity; no reuse of 42 |
| Attempt to create outcome B again as ID 42 | TRTT-P0000000042 | 42 | REJECT — ID already allocated; cancelled record remains unchanged |

## Required record invariants

- Identity fields are immutable after allocation.
- Cancellation is an append-only event, not deletion or ID reassignment.
- A replacement links to the cancelled record through an explicit supersedes/reference field in a future versioned event/manifest contract; it does not mutate the cancelled record's identity.
- Registry-wide uniqueness and transactional enforcement remain responsibilities of a future authorized persistence implementation.

## Acceptance and verification boundary

The non-reuse policy and illustrative cancellation/replacement cases are documented. No executable registry, persistence layer, concurrency test or cancellation API was run. This unit is documentation implementation only.

**WU-024 status: IMPLEMENTED — policy defined. NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
