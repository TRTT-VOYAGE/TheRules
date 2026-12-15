

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-020 — Format Assertion & Conditional Approval Tests

**Observed at:** 2026-12-14T11:30:01.347Z
**Validator:** `jsonschema 4.26.0 / Draft202012Validator`
**Format mode:** explicit `FormatChecker()` for URI/date-time assertions
**Schema Git blob SHA:** `ae724cfc9b983b719388ef92c7722c0998fd1228`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Format assertion results

| Case | Validator configuration | Actual result |
|---|---|---|
| Valid HTTPS evidence URL + RFC 3339 date-time | `FormatChecker()` | ACCEPTED |
| Invalid evidence URI (`not a uri`) | `FormatChecker()` | REJECTED at `evidence[0].url` |
| Invalid date-time (`14-12-2026`) | `FormatChecker()` | REJECTED at `evidence[0].observed_at` |
| Same malformed URI/date-time | Default `Draft202012Validator` without `FormatChecker()` | **ACCEPTED** |

**Important validator behaviour:** JSON Schema's `format` keyword is annotation-only by default in this Python validator configuration. URI/date-time assertions are enforced here only when the caller explicitly supplies `FormatChecker()`. A production validator must configure and test this deliberately.

## Conditional approval results

| Case | Actual result |
|---|---|
| `risk_tier=high`, `approval_required=true`, `approval_status=pending` | ACCEPTED |
| `risk_tier=high`, `approval_required=false` | REJECTED — `approval_required` must be true |
| `approval_required=false`, `approval_status=pending` | REJECTED — status must be `not_required` |
| `status=merged` with valid PR URL | ACCEPTED |
| `status=merged` with malformed PR URL | REJECTED by URI format assertion |
| `status=merged` with `pull_request_url` omitted | **ACCEPTED — unexpected contract gap** |

## Findings and follow-up

1. High-risk approval and the `approval_required=false` conditional constraints behave as expected in the tested cases.
2. Format checks require an explicit `FormatChecker()`; merely selecting `Draft202012Validator` does not enforce URI/date-time formats.
3. The merged/verified conditional schema uses `properties` but does not add `pull_request_url` to a `required` list. A record with `status=merged` and no PR URL is therefore accepted. This is a contract gap.
4. Fixing the missing-URL condition requires editing `schemas/trtt-programme-trigger-registry-v1.schema.json`, which is outside the current T-0 documentation-only path authorization in WU-008. No schema change was made.

**WU-020 status: TESTED.** Format and approval cases were executed and validator behaviour documented. The missing-PR-URL gap is recorded for Owner-authorized schema remediation; this is not a PASS of the entire registry contract.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
