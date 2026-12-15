

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-021 — Canonical Programme Trigger Record Serialization

**Observed at:** 2026-12-14T11:30:54.531Z
**Schema version:** `1.0`
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Canonical serialization profile v1

This project-specific profile defines deterministic serialization for records accepted by the current registry schema. It does not claim full RFC 8785/JCS conformance.

1. Parse JSON strictly; reject duplicate object member names before schema validation.
2. Serialize as UTF-8 without a BOM.
3. Sort object property names recursively in ascending Unicode code-point order. Current schema property names are ASCII, so this order is stable for the v1 contract.
4. Preserve array element order exactly; arrays are not sorted.
5. Emit compact JSON with no insignificant whitespace: separators are `,` and `:` with no following spaces.
6. Emit non-ASCII string values directly as UTF-8; do not silently normalize Unicode strings.
7. Emit booleans and null as JSON literals. The current schema's numeric field is an integer; reject non-finite numeric values and do not introduce floating-point fields without a versioned serialization update.
8. Do not add a trailing newline to the canonical byte sequence. Human-readable reports may use ordinary pretty-printed JSON but are not canonical hash inputs.

Reference implementation profile used for the test: Python `json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)`, after strict duplicate-key parsing.

## Determinism test

A schema-valid synthetic record was serialized after:
- reversing the top-level object insertion order; and
- reversing the nested evidence-object insertion order.

| Check | Result |
|---|---|
| Top-level key-order invariance | PASS — identical canonical strings |
| Nested object key-order invariance | PASS — identical canonical strings |
| UTF-8 non-ASCII value preservation (`café`) | PASS |
| Compact comma/colon separators | PASS |
| JSON parse round-trip | PASS — parsed object equals source record |
| Canonical UTF-8 bytes | PASS — byte-identical across insertion-order variants |

## Limits and change control

- Object keys are sorted; array order remains meaningful and is preserved.
- Unicode normalization is intentionally not performed. Two visually similar but differently encoded strings remain distinct values.
- The profile is tied to schema v1. Changes to numeric types, key ordering, normalization, or parser behaviour require a versioned contract review.
- This is a deterministic serialization test, not a registry implementation, persistence test, or proof of cross-language canonicalization.

**WU-021 status: TESTED — deterministic serialization checks PASS for the schema-v1 fixture.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
