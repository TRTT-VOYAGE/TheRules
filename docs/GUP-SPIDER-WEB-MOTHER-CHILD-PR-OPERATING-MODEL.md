# GUP Spider Web — Mother / Child PR Operating Model

**Status:** PROPOSAL · OWNER REVIEW REQUIRED · NOT ACTIVE UNTIL MERGED  
**Mother PR:** This document's pull request in `TRTT-VOYAGE/TheRules`  
**Owner:** ABU TAHER  
**Operating principle:** HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Purpose

Establish one long-lived Mother PR as the governed integration line for the Spider Web / GUP programme. Deliver work in small, independently reviewable Child PRs. Keep the Mother PR open until the Owner explicitly decides the programme foundation is complete.

This proposal does not claim that GUP is already autonomous or that the fleet is already integrated.

## 2. Authority boundary

The current main-branch execution contract remains authoritative until this proposal is merged by the Owner. No child-PR workflow may rely on this proposal before that point.

If approved and merged:

- The Owner retains exclusive authority to merge the Mother PR.
- The assistant may prepare Child PRs only within an explicitly authorized repository and task scope.
- The assistant may merge a Child PR only after the Owner gives explicit approval for that specific PR (or an unambiguous written batch approval naming the exact PRs).
- No approval for one Child PR implies approval for another PR, repository, deployment, release, or settings change.
- The assistant must never merge the Mother PR, self-approve, bypass required checks, force-push, rewrite history, delete branches, or deploy without separate explicit authorization.
- The Owner may revoke delegated Child PR merge authority at any time.

## 3. Mother PR lifecycle

1. Create one long-lived Mother branch from the authorized base branch.
2. Open one Mother PR and keep it open; do not merge it during iterative programme development.
3. Record the Mother PR number, branch, base SHA, current head SHA, scope, decisions and evidence in the programme ledger.
4. Each Child PR contains one bounded change, one repository scope, acceptance criteria, tests and rollback/recovery notes.
5. Where a Child PR contributes to the Mother package in the same repository, its base is the Mother branch. Review and merge it into that branch only after the Owner's explicit PR-specific approval.
6. For a different repository, a Child PR targets that repository's own authorized integration branch/base. Cross-repository work is blocked unless the Owner has approved that repository and the applicable policy change.
7. After each Child PR merge, read back the exact merge commit and changed files, run relevant checks, and update the evidence ledger.
8. The Mother PR is updated by the accumulated, verified changes. Only the Owner decides when it is ready to merge.

## 4. Child PR acceptance gates

Every Child PR must state:

- Unique task ID and purpose.
- Target repository and exact base branch.
- Parent Mother PR (if applicable).
- Scope and explicit non-goals.
- Files/components expected to change.
- Dependencies and verified evidence.
- Licence/provenance and privacy review.
- Security and permissions impact.
- Tests, exact commands, results and tested commit SHA.
- Failure modes, rollback/recovery plan and post-merge read-back.
- Owner approval status.

Use only truthful states: PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, TODO, WAITING FOR OWNER.

## 5. Failure isolation and recovery

- A Child PR must be small enough to revert or repair independently.
- If checks fail before merge, keep the PR open or close it only with Owner direction; fix on its branch or prepare a clearly linked replacement after checking for duplicates.
- If a merged Child PR causes a regression, stop dependent work, identify the exact merge commit, prepare a corrective Child PR, test it, and obtain the required Owner approval before merge.
- Never hide a failed merge, rewrite history, or silently change the Mother PR's base.
- Preserve the original failed evidence and append the remediation result.

## 6. Repository authorization — explicit transition required

The current main-branch contract says `TRTT-VOYAGE/TheRules` is the only merge-authorized repository and all other fleet repositories are read-only for fleet operations.

This proposal requests an explicit, controlled revision of that boundary. It does **not** itself authorize writes to other repositories before the Owner merges this policy change. After approval, the Owner must explicitly authorize each target repository or a clearly enumerated repository set and define its permitted actions. No private repository identifiers or private inventory may appear in public artifacts.

No mass PR creation, mass merge, deployment, publication, repository setting change, or secret/data movement is authorized by this document.

## 7. GUP implementation stages

- **Stage 0 — Governance:** approve Mother/Child lifecycle, authority, repository allowlist and evidence requirements.
- **Stage 1 — Read-only discovery:** inspect public repository metadata and source evidence; record exact commit SHAs; fail closed on unknown visibility or access.
- **Stage 2 — Planning:** deterministic task/dependency graph, duplicate detection, bounded work packages and target-repository validation.
- **Stage 3 — Child PR preparation:** generate reviewable diffs and PR descriptions only for explicitly authorized repositories.
- **Stage 4 — Quality gates:** run safe tests, security/licence checks, exact-head verification and diff review.
- **Stage 5 — Owner-controlled delivery:** obtain per-PR approval; merge only approved Child PRs within delegated authority; never merge Mother PR.
- **Stage 6 — Recovery and audit:** post-merge read-back, regression monitoring, corrective Child PRs and append-only evidence ledger.

GUP remains PLAN_ONLY until each capability is implemented, tested, reviewed and explicitly authorized. A documented stage is not a deployed capability.

## 8. Definition of done for this proposal

- Mother/Child PR roles and lifecycle are unambiguous.
- Mother PR is protected from assistant merge.
- Child PR merge requires explicit Owner approval per PR.
- Existing one-repository-only restriction is not bypassed; the proposed policy change must be Owner-merged first.
- Repository allowlisting, privacy, licence, security, tests and recovery are explicit.
- No claims of fleet-wide implementation or production readiness are made.

**Owner decision required:** approve, amend, or reject this proposed Mother/Child PR operating model. Until then, the current TheRules policy remains in force.

---

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
