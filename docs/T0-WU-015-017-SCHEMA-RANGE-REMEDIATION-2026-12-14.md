

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-015 and WU-017 — Schema Range Remediation

**Observed:** 2026-12-14
**Schema:** [Programme Trigger Registry v1](../schemas/trtt-programme-trigger-registry-v1.schema.json)
**Schema blob after correction:** `440b23e59c848aeef82498f065cc1d978497a415`
**Branch:** `trigger/t0-master-consolidation-2026-12-14`
**PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Root cause corrected

The original regular expressions checked only the number of digits. They admitted Owner batch 00000 and 10001, and Child Work Unit slots 000 and 101.

The schema patterns now constrain:
- Owner batch number: **00001–10000**.
- Child slot number: **001–100**.
- The child ID embeds the same numeric Owner batch range.

## Boundary validation

The updated schema was fetched back from the PR branch and parsed as JSON. The two updated patterns were validated with Python `jsonschema 4.26.0` using Draft 2020-12 validators.

| Case | Expected | Actual |
|---|---|---|
| Owner batch `TRTT-O00001` | Accept | PASS |
| Owner batch `TRTT-O10000` | Accept | PASS |
| Owner batch `TRTT-O00000` | Reject | PASS |
| Owner batch `TRTT-O10001` | Reject | PASS |
| Child slot `TRTT-O00001-WU001` | Accept | PASS |
| Child slot `TRTT-O10000-WU100` | Accept | PASS |
| Child slot `TRTT-O00001-WU000` | Reject | PASS |
| Child slot `TRTT-O00001-WU101` | Reject | PASS |

**Result: 8/8 affected boundary cases match the expected outcomes.**

## Scope and limitations

- WU-015 and WU-017 range defects are corrected in the TheRules schema.
- The full T-3 schema regression suite, all existing fixture files, and the full repository test suite have **NOT YET BEEN RE-RUN** after this change.
- JSON Schema Draft 2020-12 cannot enforce equality between the separate `owner_batch_id` and the batch portion embedded in `child_unit_id`; that cross-field invariant still requires semantic validation (WU-022).
- This is schema-level identity validation, not a live registry, allocator or production service.
- No other repository was modified. No merge, deployment, release or publication occurred.

**WU-015: TESTED — range boundary cases PASS.**
**WU-017: TESTED — range boundary cases PASS.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
