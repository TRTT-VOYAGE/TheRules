# T-41 Machine Operating Policy — Controlled Batch Loop Proposal

**Document ID:** `TRTT-T41-MACHINE-POLICY-001`  
**Owner:** ABU TAHER — TRTT-VOYAGE  
**Status:** PROPOSAL — OWNER REVIEW AND MERGE REQUIRED  
**Applies to:** TRTT-VOYAGE public-repository programme and Discovery Hub  
**Parent authority:** TheRules Master Trigger Contract and Owner-Governed GitOps Pipeline

## 1. Purpose

![T-41 controlled repository batch loop](../../assets/T-41-machine-batch-loop.svg)

This addendum proposes a repeatable, evidence-led operating loop for the Owner's repository programme. It does not silently amend existing authority, repository protections, or the Owner-only merge boundary. It becomes operative only after Owner review and merge into TheRules and the corresponding Discovery Hub implementation PR is also reviewed and merged.

**Target operating loop:**

`INSPECT → PLAN → BUILD → TEST → OPEN PR → OWNER REVIEW / EXACT DELEGATION → MERGE → VERIFY → CHILD PR → NEXT BUILD`

A merge is a transition, not the end of the work. The next Child PR may be prepared only when its dependency and authorization gates are satisfied.

## 2. Ten-repository batch rule

- Work in batches of at most **10 repositories**.
- Do not start the next batch until every repository in the current batch has a recorded disposition.
- A batch is **PASS** only when all ten targets have identity, classification, source evidence, scope review, completed checks, PR/merge state, and read-back evidence recorded.
- If any target fails or is blocked, hold that target and report the batch as **PARTIAL / BLOCKED**; do not call the batch DONE.
- A successful batch may unlock the next batch after its evidence is reconciled. No automatic expansion of scope is implied.
- The 367-target portfolio and the claimed 365-public / 2-private split are Owner-provided programme targets until reconciled against an authorized, current inventory. Do not present them as independently verified counts before reconciliation.

## 3. Three-lane portfolio classification

### Lane 1 — Owner's first-party roots

The Owner's stated 104 first-party repositories are the root lane. Each repository must be matched to a canonical owner/name, repository ID, visibility, fork flag, default branch, and current evidence before inclusion. Do not infer ownership from a name, README credit, or portfolio diagram alone.

### Lane 2 — Forks

Forks remain a separate provenance lane. Never remove, rewrite, obscure, or replace the upstream owner's name, copyright notice, license, attribution, source history, or required notices. Do not relicense upstream code as TRTT-VOYAGE work. Changes must preserve upstream license obligations and clearly identify original TRTT-VOYAGE modifications.

### Lane 3 — Other repositories

All remaining repositories that are neither verified first-party roots nor classified forks belong in a separate inventory. Do not merge this lane into the first-party count. Unknown provenance remains **UNCLASSIFIED / BLOCKED** until evidence resolves it.

## 4. Private safety boundary

The two Owner-designated private safety repositories are excluded from public discovery, public Spider Web output, public manifests, public PR bodies, screenshots, logs, and cross-repository automation. Their names, contents, identities, metadata, and existence details must not be copied into public artefacts. Public reports may state only that a private safety lane is excluded, and only where that aggregate disclosure is authorized.

No private repository may be made public, queried through a public-only controller, copied into a public repository, or included in a public batch. No private identity is required to complete the public lane.

## 5. License, credit, and provenance

- Preserve the Owner's requested TRTT-VOYAGE attribution for original MIT-licensed work: **ABU TAHER — ASHES KING — TRTT-VOYAGE**.
- Retain the actual MIT license text and existing copyright notices; do not claim that a new attribution line changes the legal scope of a license.
- Do not overwrite third-party or upstream copyright, author, license, or attribution notices.
- Maintain a provenance record distinguishing first-party original work, upstream fork content, and TRTT-VOYAGE modifications.
- When license status is missing, conflicting, or unclear, stop that repository's write work pending review.

## 6. AI execution and merge authority

AI may inspect authorized public repositories, prepare plans, implement scoped changes on feature branches, run permitted checks, open focused PRs, read back changes, and prepare Child PRs.

**Merge remains Owner-controlled.** Under the existing Owner-Governed GitOps Pipeline, AI may execute a merge only after all of the following are true:

1. Abu Taher has reviewed and approved the exact PR.
2. Abu Taher has separately delegated merge execution through an authenticated instruction identifying the exact repository and PR number(s).
3. The delegation is finite and batch-scoped; it does not authorize all present or future PRs.
4. Immediately before merge, the PR is re-fetched and the approved head SHA, base, mergeability, required checks, required reviews, unresolved conversations, and scope are verified.
5. No required check is missing, pending, failing, or skipped; no protection or ruleset is bypassed.
6. The merge actor, timestamp, approved head SHA, merge method, and merge commit are recorded.

The Owner may revoke delegation before execution. If any material change occurs after approval, stop and request fresh Owner approval. The AI must never self-approve, impersonate the Owner, or treat a trigger, emoji, silence, or broad programme goal as merge authorization.

For the initial policy rollout, the Owner reviews and merges the TheRules policy PR and the Discovery Hub implementation PR. Their merge does not itself delegate future merges; the Owner must issue the exact finite delegation for each batch when desired.

## 7. Build, checks, and product delivery

- Prefer small, independently reviewable Child PRs with explicit acceptance criteria.
- Run only checks permitted by repository policy and available credentials.
- Report actual results as **PASS**, **FAIL**, **NOT TESTED**, **NOT VERIFIED**, **BLOCKED**, or **WAITING FOR OWNER**.
- A documentation-only PR must not be described as a working controller.
- A merged PR is not proof of deployment, runtime operation, production readiness, or product availability.
- Product increments may be delivered alongside the governance work, but each must have a defined user-visible outcome and its own verification evidence.

## 8. Required batch ledger

Each batch record must include:

- batch ID and ordered target list;
- canonical repository URL and repository ID;
- lane classification and provenance evidence;
- visibility, fork/archive state, and default branch;
- current head SHA and feature branch;
- changed paths and PR URL/number;
- exact checks run and outcomes;
- review / approval / delegation evidence;
- merge actor, time, and merge commit when merged;
- read-back result, remaining risks, and next dependency;
- explicit status for every target.

A planned target is not an inspected target. A PR is not a merge. A merge is not a deployment. A missing evidence field cannot be silently promoted to PASS.

## 9. Stop conditions

Stop the affected repository or batch when identity, ownership, provenance, license, privacy boundary, required checks, branch protection, exact approval, or evidence is uncertain. Continue only independent work whose dependencies and authorization remain valid. Never use a retry to bypass a failed gate.

## 10. Acceptance

This document is a proposal until merged by the Owner. It does not grant blanket write access, private-repository access, workflow-dispatch rights, deployment rights, or standing merge authority. The Discovery Hub must implement the inventory, lane classification, batch ledger, and fail-closed gates in a separate reviewed PR.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**  
**ABU TAHER — ASHES KING — TRTT-VOYAGE**
