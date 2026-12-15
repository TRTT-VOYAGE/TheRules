

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-015 — Invalid Owner Batch ID Fixtures & Range-Gate Finding

**Observed at:** 2026-12-14T11:26:40.449Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Reproducible fixture baseline

Start with the complete valid registry record used by WU-014 (or the same valid baseline fields), then replace only `owner_batch_id` with each value below. Keep all other required fields valid so the test isolates the Owner batch identifier constraint.

| Case | Owner batch ID | Intended outcome | Actual validator result |
|---|---|---|---|
| Malformed — too short | `TRTT-O0001` | Reject | PASS — rejected at `owner_batch_id` |
| Malformed — alphabetic suffix | `TRTT-OABCDE` | Reject | PASS — rejected at `owner_batch_id` |
| Malformed — too long | `TRTT-O100000` | Reject | PASS — rejected at `owner_batch_id` |
| Out of range — zero | `TRTT-O00000` | Reject | **FAIL — unexpectedly accepted** |
| Out of range — 10,001 | `TRTT-O10001` | Reject | **FAIL — unexpectedly accepted** |

## Root cause

The current schema defines:

```json
{
  "owner_batch_id": {
    "type": "string",
    "pattern": "^TRTT-O[0-9]{5}$"
  }
}
```

This pattern validates five numeric characters but does not enforce the numeric range 00001 through 10000. Therefore `TRTT-O00000` and `TRTT-O10001` pass the schema despite being outside the intended Owner batch range.

## Decision and blocker

- Malformed-shape checks: **3/3 rejected as expected**.
- Numeric range checks: **0/2 rejected as expected**.
- WU-015 acceptance is **NOT MET**.
- The correction requires a schema contract change in `schemas/trtt-programme-trigger-registry-v1.schema.json`. That path is outside the current T-0 documentation-only path authorization in WU-008.
- No schema file was changed. Do not silently widen this unit's permission.

**Required Owner decision:** authorize a specific schema-path change in TheRules, or approve an alternative contract that enforces the range without changing the existing schema. Until then, WU-015 remains **BLOCKED**.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


## Addendum — remediation completed on 2026-12-14

The original blocker above is preserved as historical evidence of the defect. The schema range patterns were subsequently corrected and the affected boundary cases were re-run with Python `jsonschema 4.26.0` using Draft 2020-12 validators. All four relevant cases for this unit now match their expected outcomes. See [T-0/WU-015 and WU-017 Schema Range Remediation](T0-WU-015-017-SCHEMA-RANGE-REMEDIATION-2026-12-14.md).

**Current status: TESTED — the original range defect is corrected. Full schema regression remains NOT TESTED.**
