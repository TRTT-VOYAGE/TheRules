# T-0/WU-058 — Dependency and Supply-Chain Review Gate

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

**Status:** TESTED — 11 synthetic dependency-admission cases pass in a local offline reference-model run.
**Dependency:** WU-041 (repository-content trust boundary).
**Repository:** `TRTT-VOYAGE/TheRules`
**Date:** 2026-12-16

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Objective

Reject a proposed third-party dependency until its identity, exact version, source provenance, license, maintenance status, vulnerability review, cost implications and explicit Owner approval are evidenced. Missing or uncertain evidence fails closed.

This gate is intentionally compatible with the programme's zero-additional-cost objective: do not introduce a dependency that requires a paid plan, paid API, metered hosted service, commercial key or new recurring charge. "Free tier" is not equivalent to guaranteed zero cost; usage caps, overages and terms must be reviewed separately.

## 2. Required review record

Every proposed direct dependency, transitive dependency, GitHub Action, skill, package, SDK, font, model artifact or hosted integration must record, where applicable:

- exact name and version; immutable commit/digest for source-controlled material;
- canonical upstream source URL and retrieval/review date;
- SPDX license identifier, full license/notice and redistribution obligations;
- upstream maintenance evidence and last release/commit observation;
- vulnerability/advisory scan source, timestamp, scope and result;
- provenance evidence, integrity digest and any available signed provenance/attestation;
- whether operation requires a paid plan, API key, metered usage, hosted service or paid support;
- Owner approval bound to the exact dependency/version, repository, paths and purpose;
- transitive dependency and update/rollback implications.

The policy model's sample license allowlist is only a conservative fixture boundary, not legal advice or a complete license-compatibility determination. Any unknown, custom, dual, source-available or conflicting license requires review rather than automatic acceptance.

## 3. Zero-additional-cost guard

- Prefer existing repository/runtime capabilities and already available free tooling; do not add a package merely for convenience.
- No new paid SaaS, paid API, commercial key, paid build minutes, metered storage/compute or paid dependency is permitted under this work unit.
- If pricing, quota, overage, account entitlement or terms are unclear, classify as `BLOCKED_NONZERO_COST_OR_UNKNOWN`.
- Free-tier availability and future pricing are not guaranteed. The gate cannot promise that GitHub or another provider will never change limits or terms.
- Avoid package installation/network access in the offline reference tests; no new dependency was installed to run this gate.

## 4. Fail-closed decisions

The reference evaluator returns a blocked disposition for incomplete evidence, unknown/unapproved license, paid-or-unknown cost, missing provenance, unknown maintenance, vulnerability scan not passing, or missing Owner approval. Only a fully evidenced synthetic record is labelled `ELIGIBLE_FOR_SCOPED_REVIEW`; this is not automatic installation approval or a live write authorization.

No dependency is admitted solely because it appears in a README, lockfile, issue, pull request, workflow, generated output or tool response. Repository-authored content remains untrusted data under WU-056.

## 5. Synthetic offline regression

- `scripts/test_dependency_admission_gate.py`: standard-library-only reference evaluator.
- `fixtures/dependency-gate/fixtures.json`: 11 synthetic cases.
- Coverage: complete zero-cost approved record, missing/unknown license, paid service, unknown cost, unverified/missing provenance, unknown maintenance, known vulnerability, scan not run and missing Owner approval.
- Local offline result: **11/11 synthetic cases PASS** on a local equivalent copy of the committed reference logic and fixture records. This does not constitute a live package audit or a full repository supply-chain scan.

## 6. Evidence and limits

- **PASS:** 11 synthetic cases produce their expected admission/blocked dispositions in the local offline run.
- **PASS:** paid-or-unknown cost, missing evidence, failed/not-run vulnerability review and missing Owner approval fail closed.
- **NOT TESTED:** live dependency resolution, current vulnerability databases, full transitive dependency graph, license compatibility analysis, artifact signatures/attestations, or package installation/build reproducibility.
- **NOT VERIFIED:** completeness of the existing third-party provenance register, all assets/dependencies across the 104-repository fleet, current provider pricing/quotas, and any future usage charges.
- **BLOCKED:** new paid/metered services and dependencies without exact Owner approval remain prohibited.

## 7. Change boundary

This work adds only policy documentation, synthetic fixtures and a standard-library-only offline reference test on the existing TheRules PR branch. It does not install dependencies, change package manifests/lockfiles, run external scans, add GitHub Actions, authorize cross-repository writes, or configure the Spider Web runtime.

The 104-repository Spider Web objective remains a design/verification target, not a claim that the inventory, runtime fan-out, permissions, quotas or zero-cost operation have been proven. No failure-free guarantee is asserted.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
