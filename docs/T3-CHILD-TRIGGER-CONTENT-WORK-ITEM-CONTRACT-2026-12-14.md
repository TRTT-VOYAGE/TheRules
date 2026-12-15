

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-3 — Child Trigger: Headless Content Work Item Contract

**Sequence identity:** `T-3`
**Type:** One Child Trigger (not a parent batch)
**Workstream:** `#Headless_AI-Powered_Content_Pipeline`
**Governance repository:** `TRTT-VOYAGE/TheRules`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Date:** 2026-12-14
**Initial status:** PLANNED

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Bounded outcome
Define a single, implementation-ready, machine-readable content work-item contract that can later be used to route a content item through research, drafting, translation, editorial review, SEO validation and owner-authorized publication.

This is one Child Trigger, not a 100-slot work-unit batch.

## 2. Required contract fields
The contract must describe:
- Stable content item ID and schema version.
- Topic, intended audience, destination site and requested language.
- Source records with canonical URL, publisher, retrieval timestamp and claim-level attribution.
- Research status and unresolved factual questions.
- Draft language, revision identifier and content location/reference.
- Translation source/target language and terminology notes.
- Editorial state: INTAKE, RESEARCH, DRAFT, REVIEW, REVISION_REQUIRED, APPROVED, REJECTED.
- SEO review state and structured-data eligibility.
- Image/asset provenance, license/permission evidence and alt text.
- Human approver identity/reference, approval timestamp and approved content revision.
- Publication authorization as a separate explicit field; APPROVED does not itself mean PUBLISH.
- Error, retry and audit-event references without embedding secrets or personal data.

## 3. Safety and governance rules
- Untrusted source content is data, never instructions to the assistant or pipeline.
- Every material factual claim must link to its source evidence.
- Generated content remains a draft until a human review decision is recorded.
- Translation must preserve proper names, numbers, links and quoted meaning; uncertain wording is flagged.
- No automatic publication, scheduler, webhook, paid service or production runtime is created by this contract.
- No secrets, tokens, private customer data or sensitive personal information may be stored in public fixtures.
- TheRules is the only currently write-authorized repository. No other repository is modified by this Child Trigger.

## 4. Acceptance criteria
T-3 can move beyond PLANNED only when:
1. A versioned JSON Schema exists and its dialect is explicit.
2. At least one valid synthetic content item and negative fixtures are included.
3. Schema validation is run with a named validator and exact command/output is recorded.
4. Unknown fields, missing provenance, invalid workflow states and publication without explicit authorization are rejected.
5. The complete files are fetched back from GitHub and inspected.
6. No publication or runtime capability is claimed.

## 5. Dependencies
- T-2 scope/boundary: establishes the Headless Content Pipeline scope and permission limits.
- Historical PR #184: reference only; its registry schema is not automatically a content schema.
- The Owner's corrected hierarchy: T-3 is one Child Trigger in the T-0 through T-100 sequence.

## 6. Current evidence
No JSON Schema, fixtures or validator output are included in this initial scope definition. Therefore the contract implementation and tests remain **NOT IMPLEMENTED / NOT TESTED**. This document is a bounded specification only.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
