

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-011 — Draft 2020-12 Registry Schema Validation

**Observed at:** 2026-12-14T11:23:22.019Z
**Target schema:** [schemas/trtt-programme-trigger-registry-v1.schema.json](https://github.com/TRTT-VOYAGE/TheRules/blob/main/schemas/trtt-programme-trigger-registry-v1.schema.json)
**Fetched Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Validator execution

| Field | Result |
|---|---|
| Validator library | `jsonschema` |
| Library version | `4.26.0` |
| Selected validator | `Draft202012Validator` |
| Declared draft | `https://json-schema.org/draft/2020-12/schema` |
| Schema identity | `https://trttvoyage.com/schemas/trtt-programme-trigger-registry-v1.schema.json` |
| Exact fetched-content check | PASS — reconstructed input Git blob SHA matched the fetched GitHub blob SHA exactly |
| `Draft202012Validator.check_schema(schema)` | PASS — no schema-definition errors raised |

## Exact test scope

The named Draft 2020-12 validator checked the exact schema content fetched from GitHub. The Git blob SHA was independently recomputed from the validator input and matched the GitHub-returned blob SHA.

**This result proves:** the checked schema document is valid against the Draft 2020-12 meta-schema under `jsonschema 4.26.0`.

**This result does not prove:** any registry instance validates, URI/date-time format assertions are enabled, application code enforces the schema, a registry is implemented, or runtime/capacity is available. Positive/negative instance fixtures are separate units (WU-012 onward); format behaviour is addressed separately (WU-020).

## Result

**PASS — schema meta-validation**

**WU-011 status: TESTED.** The schema meta-validation passed. No source/schema file was changed by this test.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
