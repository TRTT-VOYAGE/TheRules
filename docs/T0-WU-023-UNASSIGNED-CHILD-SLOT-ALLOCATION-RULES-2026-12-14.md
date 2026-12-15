

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-023 — Unassigned Child Slot Allocation Rules

**Observed at:** 2026-12-14T11:33:32.480Z
**Dependencies:** WU-016, WU-022
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Purpose

Define how an Owner batch represents a slot that has not been allocated to a Programme Trigger. A slot position is not itself a Programme Trigger, and a slot's existence in a 100-position batch must not inflate programme completion.

## Normative rules

1. Every Owner batch has 100 addressable Child Work Unit positions, numbered 001–100.
2. A position may be UNASSIGNED until a distinct, bounded Programme Trigger outcome is explicitly allocated to it.
3. An unassigned position has no Programme ID, no global Programme Trigger sequence, no idempotency key and no execution lifecycle status. It must not be serialized as a normal Programme Trigger registry record because the current registry schema requires those fields.
4. An unassigned position is represented only in the Owner batch manifest, using the slot identity (for example TRTT-O00042-WU017), state UNASSIGNED, and an optional non-sensitive allocation note.
5. Allocation is an explicit event that binds exactly one new Programme ID and one bounded outcome to exactly one slot. The allocation must be recorded before work begins.
6. A slot may not be counted as planned, implemented, tested, PR-ready, merged or verified Programme Trigger work while it remains unassigned.
7. The 100 Child Work Unit positions in an Owner batch are not automatically 100 completed Programme Triggers. The programme counter increases only when a distinct Programme Trigger is allocated; completion counters increase only when that trigger passes the corresponding evidence gate.
8. Reconciliation must account for all 100 positions exactly once as either UNASSIGNED or ASSIGNED; duplicate slot identities and a slot appearing in both states are invalid.
9. Allocation does not itself mean implementation or completion. It creates a traceable work item with its own status and evidence requirements.

## Illustrative manifest fragment

```json
{
  "owner_batch_id": "TRTT-O00042",
  "slot_id": "TRTT-O00042-WU017",
  "allocation_state": "unassigned",
  "programme_id": null,
  "sequence": null,
  "work_status": null,
  "allocation_note": "No Programme Trigger outcome assigned yet."
}
```

This is a batch-manifest fragment, not an instance of the Programme Trigger registry schema.

## State and counter interpretation

| Slot condition | Programme Trigger count | Planned work count | Completion count |
|---|---:|---:|---:|
| Unassigned slot | +0 | +0 | +0 |
| Assigned, work not started | +1 | +1 | +0 |
| Assigned and implemented | +1 | +1 | Implemented +1 |
| Assigned and tested | +1 | +1 | Tested +1 |
| Assigned and merged/verified | +1 | +1 | Only the evidence-backed corresponding counters advance |

Counts are deduplicated by Programme ID. A single Programme Trigger cannot be counted twice because it appears in more than one manifest or evidence record.

## Acceptance and verification boundary

- Allocation semantics and the distinction between slot position, Programme Trigger identity and work status are documented.
- The example is illustrative only; no registry or manifest validator was executed for this unit.
- No persistence, allocation transaction, concurrency protection or runtime enforcement is claimed.
- A machine-readable manifest schema and executable reconciliation tests remain future work.

**WU-023 status: IMPLEMENTED — documentation contract added. NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
