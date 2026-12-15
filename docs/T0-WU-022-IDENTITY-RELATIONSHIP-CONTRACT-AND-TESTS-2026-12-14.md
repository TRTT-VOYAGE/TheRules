

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-022 — Programme, Owner Batch & Child Slot Identity Relationship

**Observed at:** 2026-12-14T11:31:49.614Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator` plus a separate contract-level relationship check
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Canonical relationship rules

1. **Programme Trigger identity:** `programme_id` is `TRTT-P` plus ten digits. Its numeric suffix must equal the record's integer `sequence`.
2. **Owner batch identity:** `owner_batch_id` is `TRTT-O` plus five digits. Its numeric value must be in the range **1–10,000**.
3. **Child Work Unit identity:** `child_unit_id` is `<owner_batch_id>-WU<slot>`, with the exact same Owner batch prefix and a three-digit slot in the range **001–100**.
4. The child slot belongs to exactly one Owner batch. A mismatch between `owner_batch_id` and the batch prefix embedded in `child_unit_id` is invalid.
5. The global Programme Trigger sequence is not mechanically derived from batch number and child slot. Unassigned slots do not receive Programme IDs, and cancelled/unused slots must not be silently renumbered or reused. A later registry must enforce uniqueness and non-reuse across records.

## Contract-level test matrix

| Case | Schema alone | Relationship contract | Result |
|---|---|---|---|
| Valid lower boundary: sequence 1 / batch 1 / slot 001 | ACCEPT | ACCEPT | PASS |
| Valid upper boundary: sequence 1,000,000 / batch 10,000 / slot 100 | ACCEPT | ACCEPT | PASS |
| Programme ID suffix differs from sequence | ACCEPT | REJECT | PASS — mismatch detected |
| Child ID embeds a different batch prefix | ACCEPT | REJECT | PASS — mismatch detected |
| Child slot 000 | ACCEPT | REJECT | PASS — range violation detected |
| Child slot 101 | ACCEPT | REJECT | PASS — range violation detected |
| Owner batch 00000 | ACCEPT | REJECT | PASS — range violation detected |
| Owner batch 10001 | ACCEPT | REJECT | PASS — range violation detected |

## Important schema gap

The current JSON Schema validates each identifier's string shape but does not enforce these cross-field relationships or numeric ranges. All eight records were accepted by the schema alone; the separate relationship contract check accepted the two valid cases and rejected the six mismatch/out-of-range cases.

The contract test therefore passes, but the schema/runtime does **not** yet enforce it. Adding JSON Schema conditionals or application-level validation requires a separately authorized schema/code path; no such file was changed in this unit.

## Acceptance and limits

- Programme ID suffix ↔ sequence equality: defined and tested.
- Owner batch numeric range: defined and tested.
- Child ID batch prefix ↔ Owner batch ID equality: defined and tested.
- Child slot range: defined and tested.
- Registry-wide uniqueness and non-reuse: specified as a requirement, not tested without a registry store.

**WU-022 status: TESTED — 2 valid relationships accepted; 6 mismatches/out-of-range cases rejected by the contract-level check.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
