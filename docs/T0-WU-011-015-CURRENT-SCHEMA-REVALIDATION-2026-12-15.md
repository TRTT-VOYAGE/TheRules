

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-011–015 — Current Schema Revalidation

**Observed:** 2026-12-15 (UTC; PR-branch source read-back and local validation)
**Repository:** `TRTT-VOYAGE/TheRules`
**Schema path:** `schemas/trtt-programme-trigger-registry-v1.schema.json`
**Schema blob SHA returned by GitHub:** `440b23e59c848aeef82498f065cc1d978497a415`
**Validator:** Python `jsonschema 4.26.0`
**Validator class:** `Draft202012Validator`
**Format checker:** `FormatChecker()` enabled for this revalidation
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Why this refresh was needed

The original WU-011–014 reports cite the pre-remediation schema blob `ae724cfc9b983b719388ef92c7722c0998fd1228`. WU-015/WU-017 later corrected Owner-batch and Child-slot range patterns. This report rechecks the affected boundary cases against the current PR-branch schema read-back; it does not overwrite the historical reports.

## Revalidation results

| Unit | Case | Expected | Actual |
|---|---|---|---|
| WU-011 | Draft 2020-12 meta-schema check | Schema definition accepted | PASS |
| WU-012 | Programme sequence 1 | Accept | PASS |
| WU-012 | Programme sequence 1,000,000 | Accept | PASS |
| WU-013 | Programme sequence 0 | Reject at minimum | PASS — rejected |
| WU-013 | Programme sequence 1,000,001 | Reject at maximum | PASS — rejected |
| WU-014 | Owner batch `TRTT-O00001` | Accept and preserve exact value | PASS |
| WU-014 | Owner batch `TRTT-O10000` | Accept and preserve exact value | PASS |
| WU-015 | Owner batch `TRTT-O00000` | Reject | PASS — rejected |
| WU-015 | Owner batch `TRTT-O10001` | Reject | PASS — rejected |
| WU-015 | Malformed Owner batch `TRTT-OABCDE` | Reject | PASS — rejected |
| WU-015 | Malformed Owner batch `TRTT-O100000` | Reject | PASS — rejected |
| WU-017 boundary regression | Child slot `WU001` / `WU100` at valid batch boundaries | Accept | PASS — 2/2 |
| WU-017 boundary regression | Child slot `WU000` / `WU101` | Reject | PASS — 2/2 |

**Result:** schema meta-validation PASS; all 12 explicitly enumerated sequence, batch-ID and child-slot validation cases matched their expected outcomes. Exact Owner batch strings round-trip unchanged.

## Limits

- This is schema-level validation of synthetic records, not a live registry, sequence allocator, database, concurrency test, capacity test or production runtime.
- The separate `owner_batch_id` and batch portion embedded in `child_unit_id` are not proven equal by JSON Schema alone. Cross-field semantic enforcement remains assigned to WU-022.
- Conditional approval-field presence and format assertion policy require their dedicated WU-020 review; this report does not mark those concerns resolved.
- The full T-3 fixture suite and full repository suite were not rerun here.
- No schema source was changed in this revalidation.

**Disposition:** WU-011–015 current boundary revalidation PASS within the cases listed above; broader registry/runtime guarantees remain NOT TESTED.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
