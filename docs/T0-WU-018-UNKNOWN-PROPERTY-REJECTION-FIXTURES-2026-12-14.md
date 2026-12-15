

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-018 — Unknown Property Rejection Fixtures

**Observed at:** 2026-12-14T11:28:14.072Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Fixture A — unknown top-level property

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Unknown top-level property fixture",
  "objective": "Must reject an unknown top-level field.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": [],
  "write_scope": [],
  "dependencies": [],
  "acceptance_criteria": ["Unknown top-level properties are rejected."],
  "evidence": [],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0000000001",
  "owner_batch_id": "TRTT-O00001",
  "child_unit_id": "TRTT-O00001-WU001",
  "sequence": 1,
  "idempotency_key": "trtt:programme:unknown-top-level",
  "created_at": "2026-12-14T11:28:00Z",
  "updated_at": "2026-12-14T11:28:00Z",
  "unexpected_top_level": "must be rejected"
}
```

Actual result: **PASS — rejected** at the object root because `unexpected_top_level` is not allowed.

## Fixture B — unknown property inside an evidence item

```json
{
  "schema_version": "1.0",
  "owner": "TRTT-VOYAGE",
  "repository": "TRTT-VOYAGE/TheRules",
  "title": "Unknown evidence property fixture",
  "objective": "Must reject an unknown field inside an evidence item.",
  "status": "planned",
  "risk_tier": "low",
  "read_scope": [],
  "write_scope": [],
  "dependencies": [],
  "acceptance_criteria": ["Unknown evidence properties are rejected."],
  "evidence": [
    {
      "kind": "document",
      "url": "https://github.com/TRTT-VOYAGE/TheRules",
      "observed_at": "2026-12-14T11:28:00Z",
      "extra_evidence_field": "must be rejected"
    }
  ],
  "approval_required": false,
  "approval_status": "not_required",
  "programme_id": "TRTT-P0000000001",
  "owner_batch_id": "TRTT-O00001",
  "child_unit_id": "TRTT-O00001-WU001",
  "sequence": 1,
  "idempotency_key": "trtt:programme:unknown-evidence-field",
  "created_at": "2026-12-14T11:28:00Z",
  "updated_at": "2026-12-14T11:28:00Z"
}
```

Actual result: **PASS — rejected** at `evidence[0]` because `extra_evidence_field` is not allowed.

## Validation result

| Test | Expected | Actual |
|---|---|---|
| Unknown top-level property | Reject | PASS — rejected |
| Unknown evidence property | Reject | PASS — rejected |

Both fixtures include all required top-level properties; the evidence fixture also includes the required evidence fields. Each rejection therefore demonstrates the intended `additionalProperties: false` constraint at its respective level.

**WU-018 status: TESTED — 2/2 unknown-property rejection fixtures PASS.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
