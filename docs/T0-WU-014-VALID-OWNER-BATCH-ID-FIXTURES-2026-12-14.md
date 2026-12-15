

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-014 — Valid Owner Batch ID Boundary Fixtures

**Observed at:** 2026-12-14T11:25:55.490Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Fixture A — Owner batch 1

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Owner batch identifier boundary fixture",
  "objective": "Validate and round-trip the first Owner batch identifier.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": ["TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"],
  "write_scope": ["TRTT-VOYAGE/TheRules:docs/T0-WU-*"],
  "dependencies": [],
  "acceptance_criteria": ["Owner batch ID matches the pattern and round-trips exactly."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0000000001",
  "owner_batch_id": "TRTT-O00001",
  "child_unit_id": "TRTT-O00001-WU001",
  "sequence": 1,
  "idempotency_key": "trtt:programme:batch-boundary-00001",
  "created_at": "2026-12-14T11:26:00Z",
  "updated_at": "2026-12-14T11:26:00Z"
}
```

## Fixture B — Owner batch 10,000

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Owner batch identifier boundary fixture",
  "objective": "Validate and round-trip the final Owner batch identifier.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": ["TRTT-VOYAGE/TheRules:schemas/trtt-programme-trigger-registry-v1.schema.json"],
  "write_scope": ["TRTT-VOYAGE/TheRules:docs/T0-WU-*"],
  "dependencies": [],
  "acceptance_criteria": ["Owner batch ID matches the pattern and round-trips exactly."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0001000000",
  "owner_batch_id": "TRTT-O10000",
  "child_unit_id": "TRTT-O10000-WU100",
  "sequence": 1000000,
  "idempotency_key": "trtt:programme:batch-boundary-10000",
  "created_at": "2026-12-14T11:26:00Z",
  "updated_at": "2026-12-14T11:26:00Z"
}
```

## Validation result

| Fixture | Owner batch ID | Pattern | Schema validation | Parse/format round-trip |
|---|---|---|---|---|
| A | `TRTT-O00001` | PASS | PASS | PASS — exact string preserved |
| B | `TRTT-O10000` | PASS | PASS | PASS — exact string preserved |

The test applied the schema validator to both complete records, matched each ID against `^TRTT-O[0-9]{5}$`, parsed the five-digit suffix and reconstructed it with five-digit zero-padding. Both reconstructed strings exactly matched their original values.

**Scope limit:** This validates identifier syntax and round-trip formatting only. It does not allocate batches, enforce uniqueness in a registry, or prove that 10,000 batches have been executed.

**WU-014 status: TESTED — 2/2 valid Owner batch boundary fixtures PASS.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
