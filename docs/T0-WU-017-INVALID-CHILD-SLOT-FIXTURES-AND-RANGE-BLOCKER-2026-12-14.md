

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-017 — Invalid Child Slot Boundary Fixtures & Range-Gate Finding

**Observed at:** 2026-12-14T11:27:41.621Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Reproducible negative fixtures

Start with the complete valid registry record used by WU-016, then replace only `child_unit_id` with each value below. All other required fields remain valid.

| Case | Child Work Unit ID | Intended outcome | Actual validator result |
|---|---|---|---|
| Out of range — slot zero | `TRTT-O00001-WU000` | Reject | **FAIL — unexpectedly accepted** |
| Out of range — slot 101 | `TRTT-O10000-WU101` | Reject | **FAIL — unexpectedly accepted** |

## Root cause

The current schema defines:

```json
{
  "child_unit_id": {
    "type": "string",
    "pattern": "^TRTT-O[0-9]{5}-WU[0-9]{3}$"
  }
}
```

This checks the three-digit shape but does not enforce the numeric range 001 through 100. Therefore slot 000 and slot 101 pass the current schema.

## Decision and blocker

- Out-of-range slot checks: **0/2 rejected as expected**.
- WU-017 acceptance is **NOT MET**.
- The correction requires a schema contract change in `schemas/trtt-programme-trigger-registry-v1.schema.json`, outside the current T-0 documentation-only path authorization in WU-008.
- No schema file was changed.

**Required Owner decision:** authorize a specific schema-path change in TheRules, or approve an alternative contract that enforces slot range 001–100. Until then, WU-017 remains **BLOCKED**.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


## Addendum — remediation completed on 2026-12-14

The original blocker above is preserved as historical evidence of the defect. The schema range patterns were subsequently corrected and the affected boundary cases were re-run with Python `jsonschema 4.26.0` using Draft 2020-12 validators. All four relevant cases for this unit now match their expected outcomes. See [T-0/WU-015 and WU-017 Schema Range Remediation](T0-WU-015-017-SCHEMA-RANGE-REMEDIATION-2026-12-14.md).

**Current status: TESTED — the original range defect is corrected. Full schema regression remains NOT TESTED.**
