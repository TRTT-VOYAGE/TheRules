

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-019 — Required Field, Empty Criteria & Identifier Rejection Tests

**Observed at:** 2026-12-14T11:28:42.880Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Baseline:** Valid complete record from [WU-014](T0-WU-014-VALID-OWNER-BATCH-ID-FIXTURES-2026-12-14.md)
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Negative test matrix

Each test starts from a complete schema-valid baseline record and applies only the stated mutation. This isolates the intended required/property constraint.

| Case | Mutation | Expected rejection | Actual validator result |
|---|---|---|---|
| Missing required field | Remove `title` | `title` is required | PASS — rejected: `'title' is a required property` |
| Empty acceptance criteria | Set `acceptance_criteria` to `[]` | At least one criterion | PASS — rejected: `[] should be non-empty` |
| Malformed Programme ID | Set `programme_id` to `TRTT-P1` | Ten digits after `TRTT-P` | PASS — rejected by Programme ID pattern |
| Malformed Owner batch ID | Set `owner_batch_id` to `TRTT-O1` | Five digits after `TRTT-O` | PASS — rejected by Owner batch pattern |
| Malformed Child Unit ID | Set `child_unit_id` to `TRTT-O00001-WU1` | Three slot digits | PASS — rejected by Child Unit pattern |
| Malformed idempotency key | Set `idempotency_key` to `invalid` | Required key prefix and minimum length | PASS — rejected by idempotency pattern |

## Result

**6/6 negative fixtures rejected as expected.** The validator errors identify the missing field, empty array, or exact malformed identifier property. No unrelated schema field was changed in the test records.

**Scope limit:** This tests selected required fields, minimum acceptance criteria and four identifier patterns. It does not resolve the numeric range gaps recorded in WU-015 and WU-017, nor does it test registry persistence or runtime enforcement.

**WU-019 status: TESTED — 6/6 negative fixtures PASS.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
