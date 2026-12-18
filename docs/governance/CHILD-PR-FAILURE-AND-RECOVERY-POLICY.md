# Child PR Failure and Recovery Policy

**Document ID:** `TRTT-CHILD-PR-RECOVERY-001`  
**Status:** Proposed — Owner review required  
**Owner / final authority:** ABU TAHER — TRTT-VOYAGE  
**AI Engineering Partner:** DIAMOND KING  
**Applies to:** Master PR orchestration and independently reviewable Child PRs across an authorized repository batch.

> **ONE CHILD FAILURE DOES NOT MEAN THE WHOLE BATCH FAILED. ISOLATE, DIAGNOSE, REPAIR, RETRY, VERIFY.**

![Child PR failure recovery flow](../../assets/architecture/child-pr-failure-recovery.svg)

## 1. Decision

When one Child PR fails, the default response is **targeted recovery of that Child PR**, not rollback of the Master PR and not a blind rerun of the entire batch.

Each repository is an independent work unit. A failure in one unit must not erase, overwrite, close, or invalidate successful work in other units.

The Master PR defines and governs the orchestration. It is not a transaction that automatically rolls back every Child PR when one child fails.

## 2. Required failure handling

1. **Record the result per repository.** Track each Child PR independently as `PENDING`, `RUNNING`, `PASS`, `FAIL`, `RETRYING`, or `BLOCKED`. Preserve the failing job, repository, commit, PR URL, and diagnostic evidence.
2. **Isolate the failed unit.** Stop or pause work for the affected repository. Keep successful Child PRs unchanged. Do not automatically close or revert them.
3. **Classify the cause.** Distinguish transient failures (for example, rate limits or temporary service errors) from permanent or human-required failures (for example, missing permission, security-policy rejection, invalid configuration, or unresolved merge conflict).
4. **Repair before retry.** Correct the identified cause, then rerun only the failed unit's required checks and work.
5. **Verify the result.** A retry is successful only when the expected files, checks, and PR state are read back and verified. A submitted retry is not itself a PASS.
6. **Escalate repeated or unsafe failures.** Mark the unit `BLOCKED` and request Owner review when safe recovery cannot be established.

## 3. Bounded retry policy

- Allow at most **two automatic retries after the initial attempt** (three total attempts), and only for classified transient failures.
- Use bounded exponential backoff with jitter. For GitHub/API rate limits, honor the server's reset or retry guidance rather than repeatedly sending requests.
- Do not automatically retry permission, authentication, secret exposure, security, policy, invalid-input, or unresolved-conflict failures.
- Before creating or retrying a Child PR, check for an existing PR for the same repository, branch, and task. Reuse/update the existing authorized work item; do not create duplicate PRs.
- Make operations idempotent where possible. Record an execution key derived from the task identity and target repository so a repeated dispatch cannot silently duplicate work.
- After the retry budget is exhausted, set `BLOCKED`, preserve diagnostics, and wait for an Owner decision.

## 4. Master PR stop / rollback decision

| Condition | Required response |
|---|---|
| One Child PR fails; Master orchestration remains correct | Do not roll back Master PR. Isolate and recover only that child. |
| Several Child PRs fail for independent repository-specific reasons | Keep unaffected work intact; classify and recover each affected child separately. |
| Evidence shows the Master workflow itself is unsafe or dispatching incorrect changes | Pause new dispatches. Do not launch more Child PRs until the Master defect is corrected and verified. |
| Master change has caused or may cause destructive or security-impacting effects | Stop execution, preserve evidence, and request Owner direction for a scoped corrective action. |
| A Child PR has already been merged and later proves defective | Prepare a separate, scoped revert/fix PR and require Owner review; never silently rewrite the default branch. |

**Rollback is exceptional, not the default recovery mechanism.** A Master PR is not automatically reverted because a Child PR failed. Any rollback or compensating change that can alter repository state requires explicit Owner authorization and a reviewable GitHub change. Never force-push, delete branches, or directly push to a default branch as a recovery shortcut.

## 5. Batch-level status and completion

A batch is not reported as fully successful merely because the Master workflow started or most Child PRs were opened.

The final report must separate:

- `PASS`: the defined work and required checks were actually verified;
- `FAIL`: an attempted operation or check failed;
- `BLOCKED`: human input, permission, or a safety decision is required;
- `NOT TESTED`: no corresponding check was run;
- `NOT VERIFIED`: evidence is insufficient to confirm the claim.

Report the exact successful, failed, blocked, and untested repository work units. Do not convert a partial success into a 100% success claim.

## 6. Owner authority and merge boundary

ABU TAHER remains the Owner and final decision-maker. Every Child PR is independently reviewable. The AI coordinator may prepare, diagnose, and retry only within the authorized scope; it must not self-approve or merge. Owner review and merge authority remain mandatory. A retry does not grant permission to expand scope, alter other repositories, deploy, publish, or perform destructive operations.

## 7. Acceptance checklist

- [ ] A failure in one Child PR does not trigger a batch-wide rollback.
- [ ] Failed work is isolated by repository and task.
- [ ] Transient retries are bounded and use backoff.
- [ ] Permanent/security/permission failures are not blindly retried.
- [ ] Duplicate Child PR creation is prevented by preflight lookup and idempotency.
- [ ] Master-level defects pause new dispatches and require correction.
- [ ] Merged defects use a separate Owner-reviewed corrective PR.
- [ ] Every status is backed by inspectable evidence.
- [ ] No AI self-approval, unauthorized merge, force-push, branch deletion, or direct default-branch write is permitted.

---

**Operating sequence:** `ISOLATE → DIAGNOSE → REPAIR → TARGETED RETRY → VERIFY → REPORT`

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
