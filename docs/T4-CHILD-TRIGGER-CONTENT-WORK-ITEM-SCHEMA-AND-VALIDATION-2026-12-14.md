

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-4 — Child Trigger: Content Work Item Schema and Offline Validation

**Sequence identity:** `T-4`
**Type:** One Child Trigger
**Workstream:** `#Headless_AI-Powered_Content_Pipeline`
**Governance repository:** `TRTT-VOYAGE/TheRules`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Date:** 2026-12-14

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Bounded outcome

Implement the T-3 content work-item contract as a versioned JSON Schema, add synthetic positive and negative fixtures, and provide a reproducible offline validator. T-4 is one Child Trigger, not a parent batch.

## 2. Delivered files

- `schemas/content-work-item-v1.schema.json` — JSON Schema Draft 2020-12; explicit schema dialect and version `1.0.0`.
- `fixtures/content-work-item/fixtures.json` — two valid synthetic cases and five invalid cases.
- `scripts/validate_content_work_item.py` — offline validator using Python `jsonschema` 4.x and Draft202012Validator.

## 3. Contract controls

The schema covers stable content identity, topic/audience/destination/language, canonical source provenance and claim references, research state, draft revision, translation/glossary, editorial state, SEO review, asset provenance/license evidence/alt text, human approval and audit/retry references.

- Unknown object properties are rejected.
- At least one source with canonical URL, publisher, retrieval timestamp and attributed claims is required.
- Editorial states are restricted to the declared workflow enum; `PUBLISHED` is not a valid editorial state.
- An `APPROVED` item requires non-null approver, timestamp and approved revision.
- Publication authorization is a separate object. Setting `authorized: true` requires non-empty authorization and revision references and an `APPROVED` editorial state.
- Approval alone does not authorize publication.
- Fixtures contain synthetic references and no credentials, customer records or real personal data.

## 4. Validation procedure

Prerequisite: Python 3 and `jsonschema` 4.x installed in the validation environment.

Run from the repository root:

```bash
python scripts/validate_content_work_item.py
```

The validator first checks the schema itself against Draft 2020-12, then checks every named fixture against its expected valid/invalid outcome. A missing fixture or unexpected result exits non-zero.

## 5. Evidence and limits

Local validation performed before GitHub upload with the same Draft 2020-12 design and fixture cases:

- Schema dialect: Draft 2020-12.
- Cases: 7 total; 2 valid and 5 invalid.
- Expected outcomes: PASS — both valid fixtures accepted; all five negative cases rejected.
- Negative cases cover unknown property, missing provenance, invalid workflow state, publication authorization without required authorization evidence, and empty source list.

All four implementation/record files were fetched back from GitHub and inspected. Re-running the validator against the exact fetched-back bytes remains NOT TESTED; this is a remaining PR-READY gate.

No live pipeline, content ingestion, translation service, scheduler, webhook, publication integration, database or production runtime is created. No publication is performed. No GitHub Actions are added or used.

## 6. Status

**IMPLEMENTED — LOCAL VALIDATION PASS; GITHUB READ-BACK INSPECTED; POST-UPLOAD EXECUTION NOT TESTED.**

T-4 depends on the T-3 contract. T-3's original scope document remains historical specification; this implementation advances the contract artifacts but does not claim a running pipeline.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
