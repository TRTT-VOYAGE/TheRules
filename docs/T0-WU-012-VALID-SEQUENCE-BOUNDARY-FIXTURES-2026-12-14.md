

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-012 — Valid Programme Trigger Sequence Boundary Fixtures

**Observed at:** 2026-12-14T11:24:32.750Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Fixture A — lower valid boundary (sequence 1)

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Programme Trigger sequence boundary fixture",
  "objective": "Validate the lower and upper allowed Programme Trigger sequence boundaries.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": [
    "TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"
  ],
  "write_scope": [
    "TRTT-VOYAGE/TheRules:docs/T0-WU-*"
  ],
  "dependencies": [],
  "acceptance_criteria": [
    "The fixture validates with the Draft 2020-12 registry schema."
  ],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0000000001",
  "owner_batch_id": "TRTT-O00001",
  "child_unit_id": "TRTT-O00001-WU001",
  "sequence": 1,
  "idempotency_key": "trtt:programme:boundary-seq-0000000001",
  "created_at": "2026-12-14T11:24:00Z",
  "updated_at": "2026-12-14T11:24:00Z"
}
```

## Fixture B — upper valid boundary (sequence 1,000,000)

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Programme Trigger sequence boundary fixture",
  "objective": "Validate the lower and upper allowed Programme Trigger sequence boundaries.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": [
    "TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"
  ],
  "write_scope": [
    "TRTT-VOYAGE/TheRules:docs/T0-WU-*"
  ],
  "dependencies": [],
  "acceptance_criteria": [
    "The fixture validates with the Draft 2020-12 registry schema."
  ],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0001000000",
  "owner_batch_id": "TRTT-O10000",
  "child_unit_id": "TRTT-O10000-WU100",
  "sequence": 1000000,
  "idempotency_key": "trtt:programme:boundary-seq-0001000000",
  "created_at": "2026-12-14T11:24:00Z",
  "updated_at": "2026-12-14T11:24:00Z"
}
```

## Validation result

| Fixture | Sequence | Programme ID | Owner batch / child slot | Result |
|---|---:|---|---|---|
| A — lower boundary | 1 | `TRTT-P0000000001` | `TRTT-O00001 / WU001` | PASS |
| B — upper boundary | 1,000,000 | `TRTT-P0001000000` | `TRTT-O10000 / WU100` | PASS |

Both records were passed to `Draft202012Validator.validate(record)` using the exact schema content whose Git blob SHA is recorded above. No validation exception was raised.

**Scope limit:** This proves these two synthetic records satisfy the current schema. It does not validate sequence allocation, uniqueness across a registry, persistence, concurrency, or production runtime. Those are separate work units.

**WU-012 status: TESTED — 2/2 valid boundary fixtures PASS.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
