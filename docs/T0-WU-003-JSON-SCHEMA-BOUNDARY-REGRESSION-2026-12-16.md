<div align="center">

![Spider Web execution architecture](../assets/brand/one-million-trigger-spider-web.svg)

</div>

# T-0/WU-003 — JSON Schema Boundary Regression

**Scope:** all three published Draft 2020-12 schemas under `schemas/`.
**Schemas:** Programme Trigger Registry v1, Spider Web Routing, Content Work Item v1.
**Approach:** deterministic synthetic fixtures; no network, GitHub writes, live registry, dispatch or publication.
**Dependency:** `jsonschema==4.26.0`, pinned in the Repository Quality workflow.

## Changes in this PR

- Added `scripts/test_schema_contracts.py`.
- Added a pinned JSON Schema validation dependency to `.github/workflows/quality.yml`.
- Kept the earlier WU-015/WU-017 range fix intact; this regression suite exercises those exact boundaries against the current schema.
- Exercises all three schemas with valid and invalid synthetic examples, including date-time and URI format checking.

## Regression coverage

| Gate | Expected behavior |
|---|---|
| Draft 2020-12 schema meta-validation | All three schemas are structurally valid |
| Registry lower/upper boundaries | Batch 00001 / slot 001 and batch 10000 / slot 100 accepted |
| Registry out-of-range values | Batch 00000, batch 10001, slot 000 and slot 101 rejected |
| Spider Web safe routing profile | Canonical 1,000,000 logical slots accepted with execution disabled |
| Spider Web execution boundary | `execution_enabled=true` rejected |
| Content Work Item valid fixtures | Review and approved-not-published fixtures accepted |
| Content Work Item invalid fixtures | Unknown property, missing canonical source URL, invalid workflow state, unauthorized publication and empty source list rejected |
| Approval metadata | Approved content without complete approval metadata rejected |

## Evidence status

- **IMPLEMENTED:** regression script and CI workflow integration committed to this PR branch.
- **NOT TESTED:** GitHub Actions for the latest commit has not yet been observed to complete successfully.
- **NOT CLAIMED:** no production registry, real routing, cross-field identity matching, live dispatch, publication, load or scale behavior is certified by this suite.

The registry schema still cannot, by JSON Schema alone, enforce equality between the Owner batch embedded in `child_unit_id` and the separate `owner_batch_id`; that semantic invariant remains assigned to its dedicated validator/work unit.

## Acceptance

WU-003 can be marked **TESTED** only after the Repository Quality run for the latest PR head completes successfully and the schema regression step is confirmed green. Until then, the gate remains **IMPLEMENTED / CI PENDING**.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
