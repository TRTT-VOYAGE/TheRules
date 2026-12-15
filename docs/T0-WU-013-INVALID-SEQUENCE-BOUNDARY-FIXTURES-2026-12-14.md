

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-013 — Invalid Programme Trigger Sequence Boundary Fixtures

**Observed at:** 2026-12-14T11:25:06.091Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Fixture A — invalid lower boundary (sequence 0)

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Invalid sequence lower-boundary fixture",
  "objective": "Must be rejected because sequence is below the minimum.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": ["TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"],
  "write_scope": ["TRTT-VOYAGE/TheRules:docs/T0-WU-*"],
  "dependencies": [],
  "acceptance_criteria": ["The validator rejects sequence 0 at the sequence property."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0000000000",
  "owner_batch_id": "TRTT-O00001",
  "child_unit_id": "TRTT-O00001-WU001",
  "sequence": 0,
  "idempotency_key": "trtt:programme:invalid-seq-0000000000",
  "created_at": "2026-12-14T11:25:00Z",
  "updated_at": "2026-12-14T11:25:00Z"
}
```

Expected rejection: `sequence` — `0 is less than the minimum of 1`.

## Fixture B — invalid upper boundary (sequence 1,000,001)

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Invalid sequence upper-boundary fixture",
  "objective": "Must be rejected because sequence exceeds the maximum.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": ["TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"],
  "write_scope": ["TRTT-VOYAGE/TheRules:docs/T0-WU-*"],
  "dependencies": [],
  "acceptance_criteria": ["The validator rejects sequence 1000001 at the sequence property."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0001000001",
  "owner_batch_id": "TRTT-O10000",
  "child_unit_id": "TRTT-O10000-WU100",
  "sequence": 1000001,
  "idempotency_key": "trtt:programme:invalid-seq-0001000001",
  "created_at": "2026-12-14T11:25:00Z",
  "updated_at": "2026-12-14T11:25:00Z"
}
```

Expected rejection: `sequence` — `1000001 is greater than the maximum of 1000000`.

## Validation result

| Fixture | Sequence | Expected constraint | Actual result |
|---|---:|---|---|
| A — lower invalid boundary | 0 | `minimum: 1` | PASS — rejected at `sequence` |
| B — upper invalid boundary | 1,000,001 | `maximum: 1000000` | PASS — rejected at `sequence` |

Both records include every required property and valid companion identifiers. The validator rejected each specifically for the expected `sequence` constraint, not for missing fields or malformed IDs.

**Scope limit:** This proves the schema rejects these two synthetic out-of-range values. It does not test allocation, concurrency, persistence or runtime enforcement.

**WU-013 status: TESTED — 2/2 invalid boundary fixtures rejected as expected.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
