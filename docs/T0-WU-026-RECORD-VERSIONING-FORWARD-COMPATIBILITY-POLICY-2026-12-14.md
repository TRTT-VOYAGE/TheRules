

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-026 — Record Versioning and Forward-Compatibility Policy

**Owner batch:** `T-0`
**Child Work Unit:** `T-0/WU-026`
**Status:** IMPLEMENTED — documentation contract only; **NOT TESTED**
**Date:** 2026-12-14
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## 1. Purpose and scope

Define how Programme Trigger records, schemas, events and interfaces evolve without silently changing the meaning of existing records. This is a versioning policy only. It does not implement a migration engine, registry, compatibility adapter or runtime.

## 2. Version identifiers

1. Every persisted record MUST carry an explicit record schema version.
2. Every registry/API contract MUST publish its own independently versioned contract identifier; do not assume record and API versions are interchangeable.
3. Event envelopes MUST identify their event schema version.
4. Version values MUST be machine-comparable and documented. A version is never inferred from field presence or a filename.
5. The initial version for a new contract must be explicitly assigned when that contract is approved; this document does not retroactively assert a production version for the existing T-3 schema.

## 3. Compatibility rules

- **Additive optional field:** A new optional field may be MINOR-compatible only when old readers can safely ignore it, defaults are unambiguous, and validation rules do not change existing meanings.
- **New required field:** Treat as BREAKING unless a staged migration makes it optional for a transition window and all consumers are proven compatible.
- **Field removal or rename:** BREAKING. Preserve old data and provide an explicit migration or versioned adapter.
- **Type, format, enum or constraint change:** BREAKING when any previously valid record becomes invalid or its interpretation changes.
- **Semantic change:** BREAKING even if the JSON shape is unchanged.
- **Unknown fields:** Reader behaviour must be specified per contract. Strict validation may reject unknown fields; tolerant readers must not silently reinterpret them. Producers must never emit fields unsupported by the declared version.
- **Deprecated fields:** Mark with a deprecation notice, replacement, earliest removal version and migration instructions. Do not remove until all declared consumers have migrated and evidence exists.

## 4. Version increment policy

Use semantic versioning for independently released contracts:
- **MAJOR:** incompatible structure, validation, lifecycle or semantic changes.
- **MINOR:** backward-compatible additive capability.
- **PATCH:** clarifications or fixes that do not alter accepted data or behaviour.

A documentation-only correction that changes no normative contract may be PATCH. If compatibility is uncertain, classify as MAJOR until evidence proves otherwise. Never use a version increment to conceal a breaking change.

## 5. Migration requirements

Every migration proposal MUST document:
1. Source and target versions, and the exact records/events in scope.
2. Deterministic transformation rules, including defaults and loss of information.
3. Pre-migration validation and immutable backup/export evidence.
4. Dry-run results with counts for eligible, transformed, rejected and unchanged records.
5. Idempotency: rerunning the same migration must not duplicate or corrupt results.
6. Transaction/batch boundaries, checkpointing and safe restart behaviour.
7. Rollback or forward-recovery strategy, including cases where rollback is impossible.
8. Compatibility tests for old and new readers/writers during the transition.
9. Owner approval for the exact repository, paths, data scope and execution action before any production migration.

Never rewrite historical event meaning or overwrite the only copy of a prior record. Prefer append-only migration events and preserve original identifiers.

## 6. Reader/writer and rollout strategy

- Readers should be upgraded to understand the new version before producers emit it.
- During a transition, dual-read or adapter behaviour must be explicit, bounded and tested.
- Producers emit exactly one declared version per record/event; no implicit mixed-version payloads.
- Unsupported MAJOR versions fail closed with a structured error; do not guess, silently coerce or drop required information.
- Compatibility matrices must list supported producer, reader, record and event versions.
- Remove old-version support only after consumer inventory and migration evidence are reviewed.

## 7. Required test matrix for a future implementation

| Test | Acceptance condition |
|---|---|
| Current version round-trip | Record retains meaning and identity |
| Older supported version read | Reader produces the documented equivalent |
| New optional field | Older compatible reader handles it as specified |
| Unsupported major version | Explicit rejection; no partial write |
| Missing required field | Validation fails with a stable error |
| Deprecated field migration | Deterministic result and preserved source evidence |
| Repeated migration | Idempotent; no duplicate event or record |
| Interrupted migration | Safe checkpoint/restart with no silent loss |
| Mixed-version producer/consumer | Only combinations in the compatibility matrix are accepted |
| Historical event replay | Original event meaning and identity remain unchanged |

## 8. Governance and evidence

- Schema/contract changes require a version impact note and compatibility matrix update.
- Any migration affecting persisted data requires separate explicit Owner authorization; this document grants none.
- Changes to another repository remain outside this TheRules-only authorization.
- Review must inspect the full diff, fixtures, migration plan and consumer impact before PR-READY.
- A version label alone is not proof of compatibility; executable evidence is required.

## 9. Current evidence boundary

- **IMPLEMENTED:** written versioning, compatibility, migration and test requirements.
- **NOT TESTED:** no versioned schema, migration code, compatibility fixture suite or reader/writer test was executed for WU-026.
- **NOT VERIFIED:** no existing production record population, consumer inventory or deployed contract version is asserted.
- No schema, runtime, database, external repository, GitHub Actions workflow, deployment or production data was changed.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
