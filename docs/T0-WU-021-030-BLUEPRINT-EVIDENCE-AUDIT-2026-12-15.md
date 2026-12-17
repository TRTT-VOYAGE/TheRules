

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-021–030 — Blueprint Evidence Audit and Reconciliation

**Observed:** 2026-12-15
**Repository:** `TRTT-VOYAGE/TheRules`
**Branch:** `trigger/t0-master-consolidation-2026-12-14`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Current registry schema blob read back:** `440b23e59c848aeef82498f065cc1d978497a415`
**Purpose:** inspect the first-batch blueprint evidence and reconcile statuses without deleting historical material or claiming runtime capability.

## 1. Executive result

The WU-021–030 documentation and test evidence were read back from the PR branch. Two acceptance gaps were found and are explicitly left **NOT VERIFIED** rather than counted as complete:

- **WU-027:** the current reference tests cover path separators/traversal and dependency-graph checks, but do not cover the full stated case-normalization and repository-identity acceptance condition.
- **WU-030:** the current reference test round-trips a small `id/status` example and computes a checksum, but does not demonstrate rejection of a tampered checksum or preservation of the full dependencies/evidence fields required by the acceptance condition.

No historical report or long-form explanation is deleted. This audit supplements the existing evidence and corrects the live register's status roll-up.

## 2. WU-021–030 evidence matrix

| Unit | Evidence inspected | Current disposition | Boundary |
|---|---|---|---|
| WU-021 | Canonical serialization profile and reported deterministic fixture checks | **TESTED — historical fixture evidence** | Project-specific profile; explicitly not a claim of RFC 8785/JCS conformance. The report references an earlier schema blob; serialization behavior is not a full registry/runtime test. |
| WU-022 | Identity relationship contract and eight-case matrix; current schema identity patterns rechecked | **TESTED — contract-level** | Schema validates individual ID shapes/ranges; programme suffix ↔ sequence and child batch prefix ↔ owner batch equality remain cross-field semantic rules. |
| WU-023 | Unassigned-slot allocation policy | **IMPLEMENTED — NOT TESTED** | No machine-readable manifest schema, allocator or executable reconciliation test. |
| WU-024 | Cancelled-ID non-reuse policy | **IMPLEMENTED — NOT TESTED** | No persistent registry, cancellation API or durable uniqueness test. |
| WU-025 | Atomicity requirements plus offline reference-model test | **TESTED — reference model only** | The test creates 500 process-local Python threads and checks unique counter results. It does not prove database transactions, distributed locking, crash safety or durable atomicity. |
| WU-026 | Record-versioning and migration policy | **IMPLEMENTED — NOT TESTED** | No migration engine, versioned consumer matrix or reader/writer compatibility suite. |
| WU-027 | Offline path and dependency checks | **NOT VERIFIED** | Current path test covers absolute paths, empty/dot/dot-dot segments and backslashes. It does not cover the full stated case/repository-identity contract. |
| WU-028 | Offline dependency graph test | **TESTED — reference model** | Positive graph and unknown, duplicate and cyclic references are covered. |
| WU-029 | Offline exact-100-slot manifest test | **TESTED — reference model** | Checks 100 positions, exact 001–100 coverage, assigned-ID uniqueness and assigned/unassigned programme-ID consistency. |
| WU-030 | Offline export/import checksum test | **NOT VERIFIED** | Existing test uses a small `id/status` example; tamper rejection and round-trip of dependencies/evidence fields are not demonstrated. |

## 3. WU-022 — current identity-pattern recheck

The current PR-branch schema was read back at blob `440b23e59c848aeef82498f065cc1d978497a415`. A targeted local check used the current schema's exact identity regular expressions and the documented cross-field relationship rules. This was an identity-constraint subset check, **not** a full registry-record/schema-suite rerun.

| Case | Current schema identity constraints | Relationship contract | Result |
|---|---|---|---|
| Valid lower boundary: sequence 1 / batch 00001 / slot 001 | ACCEPT | ACCEPT | PASS |
| Valid upper boundary: sequence 1,000,000 / batch 10000 / slot 100 | ACCEPT | ACCEPT | PASS |
| Programme ID suffix differs from sequence | ACCEPT | REJECT | PASS — semantic mismatch detected |
| Child ID embeds a different batch prefix | ACCEPT | REJECT | PASS — semantic mismatch detected |
| Child slot 000 | REJECT | REJECT | PASS — current schema range pattern rejects it |
| Child slot 101 | REJECT | REJECT | PASS — current schema range pattern rejects it |
| Owner batch 00000 | REJECT | REJECT | PASS — current schema range pattern rejects it |
| Owner batch 10001 | REJECT | REJECT | PASS — current schema range pattern rejects it |

**Correction to historical WU-022 report:** its earlier “schema alone ACCEPT” entries for batch 00000/10001 and child slots 000/101 describe the older schema snapshot, not the current PR-branch schema. Preserve that historical report; use this dated addendum for current interpretation. The two cross-field mismatch cases still pass schema shape validation and require semantic relationship enforcement.

## 4. WU-025 reference-test boundary

The offline suite reports 21/21 tests passing, including WU-025 and WU-027–036 and WU-038–046. The WU-025 test checks 500 concurrent threads against a process-local lock/counter. It is useful reference-model evidence, but it is not a database transaction, multi-process allocator, distributed lock, crash-recovery or production capacity test. The WU-025 requirements document correctly retains those implementation checks as future acceptance gates.

## 5. Register accounting reconciliation

The row-level statuses in the current 100-unit register resolve to:

| Status | Count | Unit IDs |
|---|---:|---|
| IMPLEMENTED | 13 | WU-001–010, WU-023, WU-024, WU-026 |
| TESTED | 30 | WU-011–022, WU-025, WU-028–029, WU-031–036, WU-038–046 |
| NOT VERIFIED | 2 | WU-027, WU-030 |
| PLANNED | 55 | WU-037, WU-047–100 |
| PR-READY | 0 | — |
| MERGED | 0 | — |
| VERIFIED | 0 | — |
| BLOCKED | 0 | — |
| **Total** | **100** | **All child slots accounted for** |

The earlier Section 6 accounting table (14 IMPLEMENTED / 10 TESTED / 74 PLANNED / 2 BLOCKED) is preserved as a historical snapshot, but it is superseded by this row-derived reconciliation. The register's top-line 13 IMPLEMENTED / 32 TESTED / 55 PLANNED was also superseded after the two acceptance gaps were identified: WU-027 and WU-030 now remain NOT VERIFIED.

## 6. Next acceptance work inside the first 100

1. Add case and repository-identity fixtures for WU-027 before advancing its status.
2. Expand WU-030 fixtures to include dependencies and evidence, then verify tampered-checksum rejection and deterministic round-trip.
3. Keep WU-023, WU-024 and WU-026 at IMPLEMENTED / NOT TESTED until their stated executable evidence exists.
4. Keep WU-025 explicitly limited to offline reference-model evidence until a separately authorized persistence implementation is tested.
5. Preserve the distinction between schema shape validation and cross-field semantic enforcement in WU-022.

## 7. Scope and truth boundary

- This audit changes documentation/evidence classification only.
- No production registry, allocator, database, queue, scheduler, worker, API or background runtime is implemented.
- No external repository, deployment, paid service or production data is changed.
- No historical report or long-form explanation is deleted.
- PR #185 remains subject to Owner review and merge.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## CI follow-up — 2026-12-15

- Corrected-head commit: `d6071ecf9e125c53ee19526339ef16a75fa9e5f9`.
- Repository Quality workflow run `49548337339`: **PASS / SUCCESS**.
- This confirms the workflow on that exact head only; it does not imply merge, production validation, or completion of the 100 Child Work Units.


## Addendum — WU-027 evidence and full-register reconciliation (2026-12-15)

The earlier Section 5 roll-up is superseded by the current register read-back. It omitted the independently recorded WU-004 open-PR evidence gap and counted one additional IMPLEMENTED row.

- WU-027 repository/path canonicalization was completed and tested. Repository identities are validated as `owner/repository`, normalized case-insensitively for identity comparison, and checked against the allowed repository set. Git path case remains preserved because repository paths are case-sensitive.
- Evidence: [WU-027 canonicalization report](T0-WU-027-REPOSITORY-PATH-CANONICALIZATION-2026-12-15.md).
- Commit: `c55cd406895b4b6de67147461a2b9de345c43c62`.
- Repository Quality workflow [#49557971725](https://github.com/TRTT-VOYAGE/TheRules/actions/runs/49557971725): **SUCCESS**; the Python test-suite step completed successfully.

**Corrected full T-0 register roll-up (read back from the current register):**

| Status | Count | Unit IDs |
|---|---:|---|
| IMPLEMENTED | 12 | WU-001–003, WU-005–010, WU-023, WU-024, WU-026 |
| TESTED | 31 | WU-011–022, WU-025, WU-027–029, WU-031–036, WU-038–046 |
| NOT VERIFIED | 2 | WU-004, WU-030 |
| PLANNED | 55 | WU-037, WU-047–100 |
| **Total** | **100** | **All child slots accounted for** |

The earlier Section 5 table is retained as historical audit output; this addendum and the live T-0 register are authoritative for the corrected roll-up. WU-030 remains NOT VERIFIED; no checksum-tamper or full dependencies/evidence round-trip claim is made.
