

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0 — First 100 Child Work Units Register

**Owner batch:** `T-0`
**Owner:** Abu Taher
**Repository:** `TRTT-VOYAGE/TheRules`
**Programme target:** 1,000,000 independently verifiable Programme Triggers
**Batch size:** 100 Child Work Unit slots
**Register status:** IN PROGRESS — 16 IMPLEMENTED; 41 TESTED; 1 NOT VERIFIED; 0 BLOCKED; 42 PLANNED; 0 PR-READY; 0 MERGED; 0 VERIFIED. Current reconciliation: [WU-021–030 Blueprint Evidence Audit](T0-WU-021-030-BLUEPRINT-EVIDENCE-AUDIT-2026-12-15.md). The 100 Child Work Units are defined; no child unit is merged or verified.
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Date:** 2026-12-14

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Purpose and counting rules

This register defines the first 100 distinct Child Work Units requested by the Owner. Each row has one bounded outcome, an acceptance condition and explicit prerequisites. A slot is not evidence of execution. A child unit becomes a completed Programme Trigger only after its own implementation, test, review, merge and verification gates are met where applicable.

The Owner's arithmetic is **1 Owner Trigger = 100 Child Work Unit slots**. The wider target is **1,000,000 distinct Programme Triggers**. This batch is the blueprint foundation only: 1M-trigger execution and scale validation begin only after PR #185 is Owner-merged and the Owner issues a separate validation Trigger.

## 2. Scope and permission boundaries

- This register and the consolidated master documentation are maintained in TheRules.
- TheRules is the only repository currently authorized for writes and merge preparation.
- The other five mandatory repositories remain read-only inspection/reporting targets. This register grants no write permission in them.
- Any implementation that belongs in DR-DK-SOVEREIGN-AI-OS, Publishing Website, ClientFlow, ABU-TAHER or GitHub-SEO-Spider-Web remains blocked for source changes until the Owner explicitly authorizes that repository.
- No GitHub Actions, paid service, deployment, production worker, automatic ChatGPT wake-up or continuous background execution is introduced or claimed.
- Use synthetic, non-sensitive fixtures. Never place secrets, private data or credentials in the public registry.
- All code or test work must use available free/native tools and must report quota/runtime limits honestly.

## 3. Status vocabulary

All 100 units start at **PLANNED**. Allowed evidence-backed progression: `PLANNED → INSPECTED → IMPLEMENTED → TESTED → PR-READY → MERGED → VERIFIED`. Exceptions: `BLOCKED`, `NOT TESTED`, `NOT VERIFIED`, `WAITING FOR OWNER`, `CANCELLED`.

A status may advance only when its acceptance condition is met and evidence is linked in the batch ledger. A missing test is not PASS. A PR is not a merge. A merge is not post-merge verification.

## 4. Child Work Unit register

### Track A — Governance, scope and repository evidence

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-001 | Reconcile T-0–T-3 historical decisions into one current programme index. | None | Index links the four historical PRs and distinguishes merged history from current work. | IMPLEMENTED |
| T-0/WU-002 | Refresh the mandatory six-repository identity and permission inventory. | WU-001 | Six rows record owner, visibility, default branch, archive state, read/write authority and observation time. [Refreshed six-repository evidence](T0-WU-002-007-REFRESHED-SIX-REPOSITORY-EVIDENCE-2026-12-14.md); refreshed 2026-12-15; see current six-repository evidence snapshot. | IMPLEMENTED |
| T-0/WU-003 | Refresh default-branch commit SHAs for all six mandatory repositories. | WU-002 | Six exact SHAs and UTC observation times are recorded; inaccessible repositories are explicit. [Refreshed six-repository evidence](T0-WU-002-007-REFRESHED-SIX-REPOSITORY-EVIDENCE-2026-12-14.md); refreshed 2026-12-15; see current six-repository evidence snapshot. | IMPLEMENTED |
| T-0/WU-004 | Refresh open-PR counts and references for all six repositories. | WU-002 | Dedicated GitHub open-pull-request endpoint returned exact current references for all six repositories; 8 open PRs total. [2026-12-15 refresh](T0-WU-004-OPEN-PR-SNAPSHOT-REFRESH-2026-12-15.md); [2026-12-16 refresh](T0-WU-004-OPEN-PR-SNAPSHOT-REFRESH-2026-12-16.md). | IMPLEMENTED |
| T-0/WU-005 | Refresh open-issue counts and triage references for all six repositories. | WU-002 | Counts and sampled issue references are recorded; no issue is modified without authorization. [Refreshed six-repository evidence](T0-WU-002-007-REFRESHED-SIX-REPOSITORY-EVIDENCE-2026-12-14.md); refreshed 2026-12-15; see current six-repository evidence snapshot. | IMPLEMENTED |
| T-0/WU-006 | Capture commit status/check contexts for the six inspected default-branch SHAs. | WU-003 | Exact contexts and conclusions recorded; empty contexts are NOT VERIFIED, never PASS. [Refreshed six-repository evidence](T0-WU-002-007-REFRESHED-SIX-REPOSITORY-EVIDENCE-2026-12-14.md); refreshed 2026-12-15T12:42Z; separate check-runs recorded independently of commit-status contexts. | IMPLEMENTED |
| T-0/WU-007 | Reconcile repository roles against actual README/AGENTS instructions. | WU-002 | Six README/AGENTS read-backs recorded with exact blob SHAs; documented roles are distinguished from runtime verification. Publishing freeze drift and AI-OS 100K/1M mismatch remain open; ClientFlow root AGENTS missing; Spider Web 13-repository wording stale. | IMPLEMENTED |
| T-0/WU-008 | Create a repository/path authorization matrix for the first batch. | WU-002 | Six repository rows read back: TheRules scoped documentation writes only; five other repositories READ-ONLY; protected paths and Owner merge boundary explicit. [Authorization matrix](T0-WU-008-REPOSITORY-PATH-AUTHORIZATION-MATRIX-2026-12-14.md). Independent review NOT TESTED. | IMPLEMENTED |
| T-0/WU-009 | Record known governance drift without changing read-only repositories. | WU-007 | Drift register refreshed: AI-OS 100K/1M; Spider Web 13-repository/control-plane claims; Publishing Website obsolete T-0..T-99 freeze; ClientFlow 104-private claim NOT REPRODUCED; ABU-TAHER alias. No external repo changed. Independent review NOT TESTED. | IMPLEMENTED |
| T-0/WU-010 | Define a repeatable six-repository evidence snapshot format. | WU-002–006 | [Reusable template](T0-SIX-REPOSITORY-EVIDENCE-SNAPSHOT-TEMPLATE.md) contains all eight required sections: identity/permission, SHAs, PRs, issues, statuses, scope/dependencies, evidence ledger and sign-off; counting and truth rules present. Static structure check PASS; no template runtime test required. | IMPLEMENTED |

### Track B — Identity and schema correctness

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-011 | Validate the T-3 registry schema against Draft 2020-12. | WU-001 | Original meta-validation report retained; current PR-branch schema meta-validation rerun with jsonschema 4.26.0 / Draft202012Validator. [Current revalidation](T0-WU-011-015-CURRENT-SCHEMA-REVALIDATION-2026-12-15.md). | TESTED |
| T-0/WU-012 | Add valid boundary fixtures for Programme Trigger sequences 1 and 1,000,000. | WU-011 | Historical fixtures retained; both valid sequence boundaries revalidated against current PR-branch schema. [Current revalidation](T0-WU-011-015-CURRENT-SCHEMA-REVALIDATION-2026-12-15.md). | TESTED |
| T-0/WU-013 | Add invalid boundary fixtures for sequences 0 and 1,000,001. | WU-011 | Both invalid sequence boundaries revalidated against current PR-branch schema and rejected at minimum/maximum as expected. [Current revalidation](T0-WU-011-015-CURRENT-SCHEMA-REVALIDATION-2026-12-15.md). | TESTED |
| T-0/WU-014 | Add valid Owner batch ID fixtures for batch 1 and batch 10,000. | WU-011 | Both valid batch IDs revalidated against current PR-branch schema and preserve their exact strings. [Current revalidation](T0-WU-011-015-CURRENT-SCHEMA-REVALIDATION-2026-12-15.md). | TESTED |
| T-0/WU-015 | Add invalid Owner batch ID fixtures for malformed and out-of-range values. | WU-011 | Original defect preserved as history; zero, 10,001 and malformed IDs revalidated against current PR-branch schema and rejected. [Current revalidation](T0-WU-011-015-CURRENT-SCHEMA-REVALIDATION-2026-12-15.md). | TESTED |
| T-0/WU-016 | Add valid Child Work Unit slot fixtures for slots 001 and 100. | WU-011 | Both slot boundaries validate and retain exact zero-padding. [Slot fixtures and results](T0-WU-016-VALID-CHILD-SLOT-BOUNDARY-FIXTURES-2026-12-14.md); observed 2026-12-14T11:27:13.922Z. | TESTED |
| T-0/WU-017 | Add invalid Child Work Unit slot fixtures for slots 000 and 101. | WU-011 | Both out-of-range slots are rejected. [Original finding](T0-WU-017-INVALID-CHILD-SLOT-FIXTURES-AND-RANGE-BLOCKER-2026-12-14.md); [remediation and boundary tests](T0-WU-015-017-SCHEMA-RANGE-REMEDIATION-2026-12-14.md). | TESTED |
| T-0/WU-018 | Test rejection of unknown top-level and evidence properties. | WU-011 | Negative fixtures prove `additionalProperties:false` at both levels. [Negative fixtures and results](T0-WU-018-UNKNOWN-PROPERTY-REJECTION-FIXTURES-2026-12-14.md); observed 2026-12-14T11:28:14.072Z. | TESTED |
| T-0/WU-019 | Test required fields, empty acceptance criteria and malformed identifiers. | WU-011 | Each invalid fixture fails for the intended missing/invalid field. [Negative test report](T0-WU-019-REQUIRED-FIELD-AND-IDENTIFIER-NEGATIVE-TESTS-2026-12-14.md); observed 2026-12-14T11:28:42.880Z. | TESTED |
| T-0/WU-020 | Review schema format checks and conditional approval rules. | WU-011 | URI/date-time and high-risk approval cases are tested; validator format behaviour is documented. [Test report and contract gap](T0-WU-020-FORMAT-AND-CONDITIONAL-APPROVAL-TESTS-2026-12-14.md); observed 2026-12-14T11:30:01.347Z. | TESTED |

### Track C — Registry record and allocation semantics

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-021 | Specify canonical Programme Trigger record serialization. | WU-011 | Equivalent records serialize deterministically under a documented field/order policy. [Canonicalization profile and test](T0-WU-021-CANONICAL-RECORD-SERIALIZATION-2026-12-14.md); observed 2026-12-14T11:30:54.531Z. | TESTED |
| T-0/WU-022 | Specify the immutable relationship between Programme ID, Owner batch ID and child slot ID. | WU-014, WU-016 | Valid relationship rules and mismatch rejection cases are documented and tested; current schema identity patterns rechecked, while cross-field equality remains semantic. [Relationship contract](T0-WU-022-IDENTITY-RELATIONSHIP-CONTRACT-AND-TESTS-2026-12-14.md); [current audit](T0-WU-021-030-BLUEPRINT-EVIDENCE-AUDIT-2026-12-15.md). | TESTED |
| T-0/WU-023 | Define allocation rules for unassigned child slots. | WU-016, WU-022 | Unassigned slots have no Programme ID and never count as completed work. [Allocation rules](T0-WU-023-UNASSIGNED-CHILD-SLOT-ALLOCATION-RULES-2026-12-14.md); observed 2026-12-14T11:33:32.480Z. **NOT TESTED:** documentation contract only. | IMPLEMENTED |
| T-0/WU-024 | Define non-reuse rules for cancelled Programme Trigger IDs. | WU-021 | Cancellation fixture preserves the ID and prevents reassignment. [Non-reuse policy](T0-WU-024-CANCELLED-PROGRAMME-ID-NON-REUSE-RULES-2026-12-14.md); observed 2026-12-14T11:33:56.925Z. **NOT TESTED:** documentation contract only. | IMPLEMENTED |
| T-0/WU-025 | Define sequence allocation atomicity requirements. | WU-021 |Concurrency contract specifies collision-free allocation and failure behaviour. [Atomicity requirements](T0-WU-025-SEQUENCE-ALLOCATION-ATOMICITY-REQUIREMENTS-2026-12-14.md); observed 2026-12-14. **NOT TESTED:** documentation contract only. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-026 | Define record versioning and forward-compatibility policy. | WU-021 | Version bump, migration and unsupported-version behaviour are documented. [Versioning policy](T0-WU-026-RECORD-VERSIONING-FORWARD-COMPATIBILITY-POLICY-2026-12-14.md); **NOT TESTED:** documentation contract only. | IMPLEMENTED |
| T-0/WU-027 | Define repository and path scope canonicalization. | WU-008, WU-021 | Path separator/traversal, case-normalization and repository-identity fixtures pass. [WU-027 canonicalization evidence](T0-WU-027-REPOSITORY-PATH-CANONICALIZATION-2026-12-15.md). | TESTED |
| T-0/WU-028 | Define dependency reference validation. | WU-021 |Unknown, duplicate, self-referential and cyclic dependencies are rejected or explicitly handled. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-029 | Define batch manifest reconciliation for exactly 100 slots. | WU-023 |A manifest accounts for all 100 positions as assigned or unassigned with no duplicates. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-030 | Define registry import/export integrity rules. | WU-021, WU-029 | Small id/status round-trip and checksum generation tested; dependencies/evidence preservation and tampered-checksum rejection remain unverified. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md); [acceptance gap audit](T0-WU-021-030-BLUEPRINT-EVIDENCE-AUDIT-2026-12-15.md). | NOT VERIFIED |

### Track D — Lifecycle, event ledger and idempotency

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-031 | Specify the allowed lifecycle transition graph. | WU-021 |Every allowed and forbidden transition has a table-driven test case. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-032 | Enforce evidence requirements for TESTED, PR-READY, MERGED and VERIFIED. | WU-031 |State cannot advance without the exact required evidence type and reference. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-033 | Specify append-only event record fields and canonical event identity. | WU-031 |Event schema includes actor, prior/next state, timestamp, authorization and evidence. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-034 | Specify event immutability and tamper-detection strategy. | WU-033 |Alteration is detectable in a synthetic chain-integrity test. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-035 | Define stable idempotency key derivation. | WU-021, WU-033 |Same immutable intent yields the same key; changed intent cannot silently reuse it. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-036 | Test duplicate command replay semantics. | WU-035 |Repeated identical commands return one logical result and create no duplicate side effect. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-037 | Test conflicting payload reuse under one idempotency key. | WU-035 | Conflicting payload is rejected and the original record remains unchanged. | TESTED |
| T-0/WU-038 | Specify atomic event append and concurrent transition handling. | WU-033 |Competing transitions produce one accepted transition or an explicit conflict. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-039 | Specify current-state projection rebuild from event history. | WU-033 |Rebuild from a fixture event log matches the expected current-state view. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-040 | Define event retention, archival and audit retrieval rules. | WU-034, WU-039 |Retention policy preserves auditability and documents retrieval/restore procedures. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |

### Track E — Queue, claims and execution checkpoints

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-041 | Define queue admission validation for owner, repository and path scope. | WU-008, WU-031 |Unauthorized or malformed requests fail closed in a fixture suite. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-042 | Define deterministic queue ordering and tie-breaking. | WU-041 |Same admitted input set produces the same order and reproducible explanation. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-043 | Define atomic task claim and lease semantics. | WU-038, WU-041 |Concurrent claim contract permits only one active owner per task. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-044 | Define lease expiry and safe task reclamation. | WU-043 |Expired claim can be recovered without duplicating an accepted side effect. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-045 | Define execution checkpoint record fields. | WU-021, WU-033 |Checkpoint captures branch, SHA, completed step, next step, checks and blocker. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-046 | Define restart/resume behaviour from a saved checkpoint. | WU-045 |Synthetic restart resumes at the next incomplete step and preserves prior evidence. [Offline reference validation](T0-WU-025-046-OFFLINE-REFERENCE-VALIDATION-2026-12-14.md).| TESTED |
| T-0/WU-047 | Define bounded retry policy and retry budget. | WU-036, WU-046 | Retry exhaustion pauses safely and never changes status to PASS. | TESTED |
| T-0/WU-048 | Define dead-letter and manual-review handling. | WU-047 | Terminal failures retain payload/evidence references; re-entry requires explicit Owner approval and never auto-requeues. | TESTED |
| T-0/WU-049 | Define manual ChatGPT execution boundary and session handoff. | WU-045 | Documentation clearly states interaction-bound execution; no background wake-up is implied. | TESTED |
| T-0/WU-050 | Define batch pause, resume and cancellation semantics. | WU-031, WU-045 | Batch controls preserve child-level states and prevent silent cancellation of completed work. | TESTED |

### Track F — Security, authorization and privacy controls

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-051 | Define least-privilege repository access policy. | WU-008 | [Policy definition](T0-WU-051-LEAST-PRIVILEGE-REPOSITORY-ACCESS-POLICY-2026-12-16.md) and [104-repository activation checklist](T0-FLEET-WRITE-AUTHORIZATION-ACTIVATION-CHECKLIST-2026-12-16.md) specify exact per-repository grants, minimum App scopes, staged activation and fail-closed gates; live fleet grants remain NOT VERIFIED. | IMPLEMENTED |
| T-0/WU-052 | Define explicit Owner approval record for protected actions. | WU-033, WU-051 | [Owner approval record contract](T0-WU-052-OWNER-APPROVAL-RECORD-FOR-PROTECTED-ACTIONS-2026-12-16.md) defines an optional grouped 104-row envelope while preserving exact per-repository/action/path/branch/base-SHA binding, verified Owner actor, expiry/revocation and one-time consumption; live approval evidence remains NOT VERIFIED. | IMPLEMENTED |
| T-0/WU-053 | Test that repositories default-deny writes until an exact Owner grant is verified. | WU-051, WU-052 | [Offline exact-scope write-authorization evidence](T0-WU-053-READ-ONLY-REPOSITORY-WRITE-REJECTION-TEST-2026-12-16.md): 16 local tests PASS, including 30 default-deny combinations, exact-grant positive cases and malformed/stale/revoked/expired grant rejection; live GitHub enforcement NOT TESTED. | TESTED |
| T-0/WU-054 | Define secret and sensitive-data exclusion rules. | WU-021, WU-051 | [Secret and sensitive-data exclusion policy](T0-WU-054-SECRET-AND-SENSITIVE-DATA-EXCLUSION-RULES-2026-12-16.md): prohibited data classes, allowlisted metadata and fail-closed handling defined; three schemas and one synthetic fixture file manually inspected; automated exact-byte scan and runtime enforcement NOT TESTED. | IMPLEMENTED |
| T-0/WU-055 | Define public evidence redaction requirements. | WU-054 | [Public evidence redaction evidence](T0-WU-055-PUBLIC-EVIDENCE-REDACTION-REQUIREMENTS-2026-12-16.md): eight synthetic fixtures PASS on GitHub-fetched, Git-blob-hash-matched script/fixture bytes; safe public evidence URLs preserved; production scanning and arbitrary secret formats NOT TESTED. | TESTED |
| T-0/WU-056 | Define untrusted repository-content handling. | WU-041, WU-051 | [Untrusted-content handling evidence](T0-WU-056-UNTRUSTED-REPOSITORY-CONTENT-HANDLING-2026-12-16.md): eight synthetic adversarial/benign fixtures PASS; repository content remains data-only and cannot grant authority; live injection resistance NOT TESTED. | TESTED |
| T-0/WU-057 | Define branch protection and default-branch write prohibition. | WU-051, WU-052 | [Branch-protection policy evidence](T0-WU-057-BRANCH-PROTECTION-DEFAULT-BRANCH-WRITE-PROHIBITION-2026-12-16.md): 12 local offline tests PASS; default-branch writes, direct push, force-push, branch deletion, agent merge and deploy are rejected; live GitHub ruleset enforcement NOT TESTED. | TESTED |
| T-0/WU-058 | Define dependency and supply-chain review gate. | WU-041 | [Dependency/supply-chain gate evidence](T0-WU-058-DEPENDENCY-AND-SUPPLY-CHAIN-REVIEW-GATE-2026-12-16.md): 11 synthetic offline cases PASS; unknown/paid cost, license, provenance, maintenance, vulnerability or Owner approval fails closed; live fleet scan NOT TESTED. | TESTED |
| T-0/WU-059 | Define rate-limit and API quota safety controls. | WU-047 | 403/429/5xx simulation pauses or backs off within a documented retry budget. | PLANNED |
| T-0/WU-060 | Define privacy-safe audit log content and access rules. | WU-033, WU-054 | Audit record captures accountability without storing secrets or unnecessary personal data. | PLANNED |

### Track G — Evidence, observability and reconciliation

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-061 | Define evidence reference types and URL validation. | WU-011, WU-032 | Commit, PR, test, document and manual-review references validate against fixtures. | PLANNED |
| T-0/WU-062 | Define evidence freshness and observation timestamp policy. | WU-061 | Stale snapshots are visibly labelled and cannot satisfy a fresh-baseline gate. | PLANNED |
| T-0/WU-063 | Define per-child evidence ledger format. | WU-010, WU-061 | Each child record links objective, status, commit/test/PR evidence and verifier. | PLANNED |
| T-0/WU-064 | Define batch-level roll-up rules. | WU-029, WU-063 | Batch summary derives counts from child states; no manual success inflation. | PLANNED |
| T-0/WU-065 | Define discrepancy detection between registry and GitHub. | WU-063 | Fixture detects missing PR, wrong SHA, closed-unmerged PR and stale branch. | PLANNED |
| T-0/WU-066 | Define merge verification from GitHub source of truth. | WU-032, WU-065 | MERGED requires actual merged flag and merge commit SHA from GitHub. | PLANNED |
| T-0/WU-067 | Define post-merge acceptance verification. | WU-066 | VERIFIED requires named post-merge checks and dated evidence. | PLANNED |
| T-0/WU-068 | Define failure and blocker reporting format. | WU-063 | Blocker includes cause, affected scope, next safe action and required Owner decision. | PLANNED |
| T-0/WU-069 | Define audit report generation from evidence records. | WU-064 | A deterministic report matches source records and labels missing data explicitly. | PLANNED |
| T-0/WU-070 | Define portfolio-level progress metrics without double counting. | WU-064, WU-069 | Programme, Owner batch and Child Work Unit counters remain separate and reconcile. | PLANNED |

### Track H — Scale, reliability and recovery

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-071 | Define synthetic 100-record correctness test profile. | WU-011, WU-029 | 100 records reconcile with no duplicate IDs or missing slots. | PLANNED |
| T-0/WU-072 | Define synthetic 1K/10K registry growth profiles. | WU-071 | Dataset generator and measured fields are reproducible; no performance claim before execution. | PLANNED |
| T-0/WU-073 | Define synthetic 100K/1M partitioned dataset profiles. | WU-072 | Partition keys and memory/storage measurements are specified and reproducible. | PLANNED |
| T-0/WU-074 | Define lookup and index correctness tests across partitions. | WU-073 | Cross-partition lookup returns exact records and stable ordering. | PLANNED |
| T-0/WU-075 | Define concurrent allocation stress tests. | WU-025, WU-038 | Test matrix detects duplicate sequence assignment across configured worker counts. | PLANNED |
| T-0/WU-076 | Define concurrent claim stress tests. | WU-043 | Test matrix proves one active claimant per task or records a failing counterexample. | PLANNED |
| T-0/WU-077 | Define crash-at-write and crash-after-ack failure injection. | WU-038, WU-046 | Recovery test detects lost acknowledgements and duplicate side effects. | PLANNED |
| T-0/WU-078 | Define backup and restore acceptance test. | WU-040, WU-073 | Restored synthetic registry and event history reconcile to pre-backup checksums. | PLANNED |
| T-0/WU-079 | Define long-run soak measurement plan. | WU-072, WU-077 | Duration, memory, queue lag, lock and recovery metrics are recorded; no invented target. | PLANNED |
| T-0/WU-080 | Define capacity claim release gate. | WU-073–079 | Any scale claim names environment, dataset, versions, repetitions, results and limitations. | PLANNED |

### Track I — Integration boundaries and compatibility

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-081 | Re-inspect OS-AI trigger schema compatibility read-only. | WU-002, WU-011 | Current SHA, schema bounds and compatibility gaps are recorded; no file is changed. | PLANNED |
| T-0/WU-082 | Re-inspect OS-AI queue builder and idempotency behaviour read-only. | WU-081 | Current code path, constraints and test status are recorded from exact SHA. | PLANNED |
| T-0/WU-083 | Re-inspect OS-AI Agent Bridge readiness read-only. | WU-081 | Endpoint, persistence, runtime and wake-up claims are separately labelled verified/unverified. | PLANNED |
| T-0/WU-084 | Map candidate integration contracts between TheRules and OS-AI. | WU-081–083 | Contract map lists data exchanged, direction, auth boundary and unproven edges. | PLANNED |
| T-0/WU-085 | Reconcile Publishing Website trigger instructions read-only. | WU-002, WU-009 | Current conflicting instruction text and exact remediation proposal are recorded; no write occurs. | PLANNED |
| T-0/WU-086 | Re-inspect ClientFlow integration boundary read-only. | WU-002 | API/auth/storage claims are separated from README-only descriptions; no product write occurs. | PLANNED |
| T-0/WU-087 | Re-inspect SEO Spider Web registry coverage read-only. | WU-002 | Current repository inventory and declared relationship edges are compared with observed evidence. | PLANNED |
| T-0/WU-088 | Define versioned adapter interface requirements. | WU-084 | Adapter contract includes input/output schema, errors, retries and permission checks. | PLANNED |
| T-0/WU-089 | Define integration contract conformance fixtures. | WU-088 | Valid, invalid, unauthorized and replay fixtures are specified for each adapter. | PLANNED |
| T-0/WU-090 | Define cross-repository change/PR linking policy. | WU-008, WU-088 | Master ledger links repo-scoped PRs without claiming one PR spans repositories. | PLANNED |

### Track J — Release, operations and owner acceptance

| Child ID | Bounded outcome | Dependency | Acceptance condition | Initial status |
|---|---|---|---|---|
| T-0/WU-091 | Define one-Master-PR change accumulation procedure. | WU-001, WU-090 | Procedure covers branch reuse, cumulative diff review and no history rewrite. | PLANNED |
| T-0/WU-092 | Define conflict and stale-branch recovery procedure. | WU-091 | Recovery preserves Owner commits, avoids force-push and requires final diff readback. | PLANNED |
| T-0/WU-093 | Define documentation and schema release versioning. | WU-026, WU-091 | Versioning policy links schema/doc changes and migration notes. | PLANNED |
| T-0/WU-094 | Define reproducible local test instructions using free/native tooling. | WU-011, WU-071 | Commands, prerequisites and expected outputs are documented without paid services. | PLANNED |
| T-0/WU-095 | Define no-Actions compliance check for the programme scope. | WU-051, WU-091 | Review procedure detects newly introduced Actions workflows or dispatch dependencies. | PLANNED |
| T-0/WU-096 | Define release-note and evidence summary format. | WU-063, WU-069 | Release note reports exact scope, changed files, tests, blockers and Owner decisions. | PLANNED |
| T-0/WU-097 | Define independent review checklist for the consolidated PR. | WU-091, WU-096 | Checklist covers scope, security, schema, tests, diff, six-repo evidence and truthful claims. | PLANNED |
| T-0/WU-098 | Define Owner decision record for merge/hold/reject. | WU-052, WU-097 | Decision record captures exact PR/head SHA, decision, rationale and timestamp. | PLANNED |
| T-0/WU-099 | Define post-merge verification and rollback decision checklist. | WU-066, WU-067, WU-098 | Checklist distinguishes revert, forward-fix and no-action cases; no rollback is automatic. | PLANNED |
| T-0/WU-100 | Produce final T-0 batch reconciliation report. | WU-001–099 | All 100 slots reconcile to a real outcome or explicit blocker/unassigned decision; only evidence-backed states count. | PLANNED |

## 5. WU-001 implementation evidence

- Master index: [T-0 Master Trigger Programme](T0-MASTER-TRIGGER-PROGRAMME-2026-12-14.md), Sections 1–4 and 10–11; fetched back from the active branch.
- Historical PR #181: GitHub confirms merged; merge commit `cd6d8e1100e75638e0837e158986405a6135af70`.
- Historical PR #182: GitHub confirms merged; merge commit `26420c194150125fe5ba29ce6ffeb9e0da469068`.
- Historical PR #183: GitHub confirms merged; merge commit `a517bf29f8073d86c5f95d0424d3816ce56e41e4`.
- Historical PR #184: GitHub confirms merged; merge commit `cb31d56326300e0d80872a46706bc6afb3e61c1c`.
- Current master branch head at this evidence capture: `5739fbf2fcd8a12c8ee45d799d3ee21d43929ac3`.
- Scope: historical reconciliation and index documentation only; no runtime or cross-repository write is implied.

**WU-001 status: IMPLEMENTED.** Link/consistency test suite and independent review remain **NOT TESTED**.

## 6. Initial batch accounting — historical snapshot (superseded)

The original table below is preserved as historical evidence. Its 14 IMPLEMENTED / 10 TESTED / 74 PLANNED / 2 BLOCKED roll-up is not the current row-derived state. See the [current WU-021–030 audit and reconciliation](T0-WU-021-030-BLUEPRINT-EVIDENCE-AUDIT-2026-12-15.md).

| Measure | Count | Interpretation |
|---|---:|---|
| Defined Child Work Units | 100 | All 100 have a bounded outcome and acceptance condition. |
| PLANNED | 74 | Remaining units await dependency-ordered execution. |
| INSPECTED | 0 | No unit is currently held at the inspection-only state. |
| IMPLEMENTED | 14 | WU-001–010 programme index and six-repository governance/evidence work; WU-023 unassigned slot allocation rules; WU-024 cancelled-ID non-reuse rules; WU-025 sequence allocation atomicity requirements; WU-026 record versioning and forward-compatibility policy. WU-023–026 NOT TESTED. |
| TESTED | 10 | WU-011 schema meta-validation PASS; WU-012 sequence boundaries PASS; WU-013 invalid sequence boundaries rejected; WU-014 Owner batch ID boundaries PASS; WU-016 child slot boundaries PASS; WU-018 unknown properties rejected; WU-019 required fields/identifiers rejected; WU-020 format/approval cases executed; WU-021 deterministic serialization PASS; WU-022 identity relationship tests PASS at contract level. |
| PR-READY | 0 | No child delivery is independently PR-ready yet. |
| MERGED | 0 | No child unit is merged by this register. |
| VERIFIED | 0 | No post-merge verification is claimed. |
| BLOCKED | 2 | WU-015: Owner batch numeric range not enforced; WU-017: child slot range not enforced. Both require Owner authorization for schema-path changes. |

## 7. Execution order and release gates

1. Start with Tracks A and B: refresh the six-repository evidence and machine-validate the existing schema.
2. Proceed through Tracks C and D only after the schema and identity contract are proven.
3. Build queue/checkpoint and security controls before any executor or integration work.
4. Establish evidence and reconciliation before scale claims.
5. Run synthetic scale/recovery tests only after correctness fixtures pass.
6. Keep OS-AI and the other four non-governance repositories read-only unless the Owner issues separate explicit write authorization.
7. Accumulate all TheRules Trigger work in the existing Master PR #185 branch. Do not create a separate PR for each child unit.
8. Keep PR #185 open for Owner review. Do not merge, deploy or publish without the Owner's explicit approval.

A track may be worked in dependency order; the table's dependency field is authoritative. A failed prerequisite blocks dependent units rather than being silently skipped.

## 8. Definition of batch completion

T-0 is complete only when all 100 Child Work Units have a truthful terminal or accepted state with evidence. A unit may be explicitly blocked or cancelled only with a documented reason and Owner decision; such a state does not count as successful completion. The final report must show successful, blocked, cancelled and not-tested counts separately.

**Current T-0 batch state: IN PROGRESS — 100/100 defined; 13/100 implemented; 36/100 tested; 1/100 NOT VERIFIED; 50/100 planned; 0/100 blocked; 0/100 PR-READY; 0/100 merged; 0/100 verified.** [Current reconciliation](T0-WU-021-030-BLUEPRINT-EVIDENCE-AUDIT-2026-12-15.md).

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
