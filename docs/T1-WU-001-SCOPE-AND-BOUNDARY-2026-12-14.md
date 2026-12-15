

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-1/WU-001 — Scope and Boundary Definition

**Owner batch:** `T-1`
**Child Work Unit:** `T-1/WU-001`
**Status:** IMPLEMENTED — governance definition recorded; **NOT TESTED**
**Date:** 2026-12-14
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Purpose

Define the scope, separation and evidence boundary for the newly issued T-1 Owner Trigger batch before its child units are executed.

## Scope

- T-1 is a distinct Owner Trigger batch with exactly 100 registered Child Work Unit slots: `T-1/WU-001` through `T-1/WU-100`.
- Its register is `T1-CHILD-TRIGGER-BATCH-001-100-2026-12-14.md`.
- T-1 work is limited to the bounded outcomes and acceptance conditions in that register.
- The six mandatory repositories are evidence targets for read-only inspection:
  1. `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`
  2. `TRTT-VOYAGE/ABU-TAHER`
  3. `TRTT-VOYAGE/TRTT-CLIENTFLOW`
  4. `TRTT-VOYAGE/TheRules`
  5. `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`
  6. `TRTT-VOYAGE/GitHub-SEO-Spider-Web-`

## Separation from T-0

- T-0 remains IN PROGRESS in its own register.
- T-1 does not close, skip, renumber, relabel or count any T-0 Child Work Unit.
- Dependencies between batches must be explicitly recorded; shared evidence does not merge their status accounting.
- Historical PR #182 was an earlier baseline-audit artifact and is not this newly issued T-1 batch.

## Authorization boundary

- TheRules is the only repository currently authorized for changes under the standing project instructions.
- The other five mandatory repositories are read-only inspection/reporting targets.
- This document does not grant write permission, merge permission, deployment permission, or permission to change account/repository security settings.
- Changes to another repository require separate explicit Owner authorization and a repository-scoped PR.
- No GitHub Actions, paid infrastructure, persistent worker, scheduler or automatic ChatGPT wake-up is introduced or claimed.

## Evidence and status rules

- Every factual repository claim must identify the repository and observed commit SHA or metadata source.
- Empty status contexts mean NOT VERIFIED, not PASS.
- Missing or inaccessible information must be recorded as INACCESSIBLE / NOT VERIFIED.
- A planned item is not completed work. IMPLEMENTED is not TESTED. TESTED requires an actual recorded execution result. MERGED and VERIFIED require GitHub evidence.
- All child units must have unique bounded outcomes and acceptance conditions; no filler work is permitted.

## Acceptance

- [x] Batch identity and 100-slot range are explicit.
- [x] T-0 and T-1 accounting are explicitly separated.
- [x] Six-repository evidence boundary is explicit.
- [x] Current authorization boundary is explicit.
- [x] Evidence and status semantics are explicit.
- [ ] Independent automated validation: NOT TESTED.

**Result:** Scope and boundary are documented. This is a governance artifact, not proof of runtime capability or cross-repository implementation.
