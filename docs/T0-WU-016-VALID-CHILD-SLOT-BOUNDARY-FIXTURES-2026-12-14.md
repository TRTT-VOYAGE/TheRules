

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-016 — Valid Child Work Unit Slot Boundary Fixtures

**Observed at:** 2026-12-14T11:27:13.922Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Fixture A — first slot (001)

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Child Work Unit slot boundary fixture",
  "objective": "Validate and round-trip the first slot in an Owner batch.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": ["TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"],
  "write_scope": ["TRTT-VOYAGE/TheRules:docs/T0-WU-*"],
  "dependencies": [],
  "acceptance_criteria": ["Child slot ID matches the pattern and round-trips exactly."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0000000001",
  "owner_batch_id": "TRTT-O00001",
  "child_unit_id": "TRTT-O00001-WU001",
  "sequence": 1,
  "idempotency_key": "trtt:programme:slot-boundary-001",
  "created_at": "2026-12-14T11:27:00Z",
  "updated_at": "2026-12-14T11:27:00Z"
}
```

## Fixture B — last slot (100)

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Child Work Unit slot boundary fixture",
  "objective": "Validate and round-trip the last slot in an Owner batch.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": ["TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"],
  "write_scope": ["TRTT-VOYAGE/TheRules:docs/T0-WU-*"],
  "dependencies": [],
  "acceptance_criteria": ["Child slot ID matches the pattern and round-trips exactly."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0001000000",
  "owner_batch_id": "TRTT-O10000",
  "child_unit_id": "TRTT-O10000-WU100",
  "sequence": 1000000,
  "idempotency_key": "trtt:programme:slot-boundary-100",
  "created_at": "2026-12-14T11:27:00Z",
  "updated_at": "2026-12-14T11:27:00Z"
}
```

## Validation result

| Fixture | Child slot ID | Schema validation | Pattern | Exact round-trip |
|---|---|---|---|---|
| A — first slot | `TRTT-O00001-WU001` | PASS | PASS | PASS |
| B — last slot | `TRTT-O10000-WU100` | PASS | PASS | PASS |

Both complete records validated. The slot suffix was parsed and reconstructed with three-digit zero-padding; the original identifier was preserved exactly.

**Scope limit:** This proves valid slot syntax for 001 and 100. It does not prove that the schema rejects 000 or 101; that negative boundary check is WU-017.

**WU-016 status: TESTED — 2/2 valid child-slot boundary fixtures PASS.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
