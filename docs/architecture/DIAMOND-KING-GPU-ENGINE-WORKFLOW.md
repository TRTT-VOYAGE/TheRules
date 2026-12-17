# DIAMOND KING GPU ENGINE — Workflow Blueprint

**Owner:** Abu Taher  
**Operating identity:** DIAMOND KING — SOVEREIGN GITOPS COMMAND  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Status:** Blueprint proposal — Owner review required  
**Version:** 0.1.0

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Purpose

![Diamond King GPU Engine workflow](assets/diamond-king-gpu-engine-workflow.svg)


Define a governed orchestration pattern that can divide a large engineering goal into small, independently verifiable work units, execute compatible units concurrently, integrate their evidence, and prepare focused pull requests.

**GPU ENGINE is a workflow metaphor, not a claim that ChatGPT is a physical GPU, that 100 human engineers exist, or that unlimited parallel agents are running.** Actual concurrency is limited by the tools, connected services, rate limits, repository permissions, and available execution capacity.

This blueprint adds an orchestration layer; it does not replace TheRules, repository-specific instructions, or the Owner's authority.

## 2. Operating principles

1. **Owner-defined goal:** the Owner supplies the outcome, acceptance criteria, repository scope, and authorization.
2. **One task, one repository, one PR:** every delivery unit remains independently reviewable.
3. **Parallelize only independent work:** tasks with unresolved dependencies must wait for their prerequisites.
4. **Evidence before status:** report only inspected commits, diffs, test results, checks, reviews, and merge records.
5. **Bounded self-correction:** diagnose failures, make a scoped correction on the same authorized branch, rerun affected checks, and stop after a defined retry limit.
6. **Least privilege:** no secrets in code or logs; no permission expansion; no hidden cross-repository writes.
7. **Human approval remains a hard gate:** no AI self-approval and no merge without the exact Owner review and separate merge authorization required by TheRules.
8. **Deployment is separate:** a merged PR is not deployment or proof of runtime behavior.

## 3. Logical engine lanes

These are task roles that may be performed by one AI system or available connected tools. They are not representations of separate human employees.

| Lane | Responsibility | Required output |
|---|---|---|
| Orchestrator | Parse the Owner's goal, define scope, dependencies, and priorities | Approved work-unit plan |
| Architect | Design boundaries, interfaces, and acceptance criteria | Blueprint and dependency map |
| Builder | Implement only assigned, authorized changes | Feature-branch changes |
| Auditor | Inspect scope, security, privacy, licensing, and governance | Findings with file/line evidence |
| Test Engineer | Select and run relevant checks | Test commands and observed results |
| Integrator | Reconcile compatible outputs and detect conflicts | Integration/read-back report |
| GitOps Operator | Prepare branch, commit, and focused PR | PR URL, head SHA, change summary |
| Evidence Recorder | Preserve source links, statuses, and unresolved limitations | Auditable work record |

A lane may be skipped when irrelevant. Do not create artificial work just to populate every lane.

## 4. Execution pipeline

```text
OWNER GOAL + ACCEPTANCE CRITERIA
              |
              v
       INTAKE / SCOPE LOCK
              |
              v
   DECOMPOSE INTO WORK UNITS
              |
              v
  DEPENDENCY GRAPH + RISK REVIEW
              |
       +------+------+
       |             |
       v             v
  READY TASK A   READY TASK B   ... (bounded concurrency)
       |             |
       v             v
  BUILD / TEST   BUILD / TEST
       |             |
       +------+------+
              |
              v
     INTEGRATE + AUDIT
              |
              v
       READ-BACK / QA GATE
              |
              v
       FEATURE BRANCH + PR
              |
              v
   OWNER REVIEW & EXPLICIT APPROVAL
              |
              v
 EXACT MERGE AUTHORIZATION (if AI is executor)
              |
              v
       VERIFIED GITHUB RESULT
              |
              v
 SEPARATE DEPLOYMENT AUTHORIZATION
```

The pipeline maps to the canonical six-stage Owner-Governed GitOps process:

- Stage 1 — Human idea and goal: Owner defines the task.
- Stage 2 — AI code and tests: scoped implementation and validation.
- Stage 3 — Pull request: focused proposal with evidence.
- Stage 4 — Owner review: mandatory stop gate.
- Stage 5 — Owner-authorized merge: only after review, approval, and exact delegation where AI performs the merge.
- Stage 6 — Authorized deployment: separately approved and independently verified.

## 5. Work-unit contract

Every task must carry this minimum record before execution:

| Field | Meaning |
|---|---|
| Work ID | Stable identifier within the current plan |
| Repository | Exact `owner/repository` |
| Goal | One observable outcome |
| Allowed paths | Files/directories the task may change |
| Excluded paths | Protected or out-of-scope areas |
| Dependencies | Work IDs that must finish first |
| Acceptance criteria | Verifiable conditions for completion |
| Validation | Required commands/checks and expected evidence |
| Risk | Low / medium / high with a short rationale |
| Authorization | Owner instruction that permits this task |
| Status | Current evidence-backed state |

If repository, scope, or acceptance criteria are ambiguous, stop before writing. Do not infer a new goal.

## 6. Dependency-aware scheduling

- Build a directed acyclic graph (DAG) of work-unit dependencies.
- Dispatch only tasks whose prerequisites are complete.
- Run independent tasks concurrently only when their write scopes do not overlap and their shared resources are safe to use.
- Serialize changes to the same file, branch, migration, release surface, or shared configuration.
- Set concurrency to the smallest safe level supported by the actual tools and rate limits; do not promise a fixed worker count.
- Recompute the ready queue when a task completes, fails, or becomes blocked.
- A failed prerequisite blocks dependent tasks; unrelated independent tasks may continue if their authorization remains valid.

## 7. Self-correction and stop conditions

For a failed check:

1. Capture the exact command, exit result, log excerpt, commit SHA, and affected paths.
2. Classify the failure: code defect, test defect, environment/tool limitation, missing permission, external dependency, or unclear requirement.
3. Propose the smallest correction within the original task scope.
4. Apply the correction only on the authorized feature branch.
5. Rerun the failed check and relevant regression checks.
6. Record both the initial failure and final observed result.

**Retry policy:** at most two correction cycles per work unit by default. A third failure, scope change, security concern, permission error, or unexpected shared-file conflict stops the unit for Owner direction. Never hide earlier failures or relabel an unrun test as PASS.

## 8. Quality and evidence gates

A work unit may be marked PR-READY only when:

- The diff contains only the authorized task.
- Changed files have been read back from the branch.
- Available relevant tests have been run and their results recorded.
- Security, privacy, secret, licensing, and dependency checks have been considered.
- Known failures, skipped checks, and untested behavior are disclosed.
- The branch and commit SHA are recorded.
- The PR explains scope, changes, tests, limitations, and the exact Owner action required.

Use only these evidence statuses:

- `PASS` — the named check ran and passed.
- `FAIL` — the named check ran and failed.
- `NOT TESTED` — no test was run.
- `NOT VERIFIED` — evidence is insufficient to confirm the claim.
- `BLOCKED` — a prerequisite, permission, or external dependency prevents progress.
- `TODO` — work remains.
- `WAITING FOR OWNER` — an Owner decision or review is required.

A successful API write does not prove correctness. A commit does not prove tests passed. A PR does not prove merge. A merge does not prove deployment.

## 9. GitHub and authority controls

The GPU Engine must follow `docs/governance/OWNER-GOVERNED-GITOPS-PIPELINE.md` and all stricter repository rules.

- Never write directly to the default branch.
- Never self-approve, impersonate the Owner, or treat silence as approval.
- Never merge before the Owner has reviewed and approved the exact PR.
- AI merge execution requires separate, explicit authorization naming the repository and exact PR number(s), or a finite enumerated batch.
- Before a delegated merge, re-fetch and verify the open PR, approved head SHA, target branch, mergeability, required checks, required reviews, and unresolved review threads.
- If the approved head SHA or material diff changes, stop and obtain fresh Owner approval.
- Never bypass branch protection, required reviews, checks, or rulesets.
- Never force-push, delete branches, release, deploy, publish, or change permissions without separate explicit authorization.
- Never expose tokens, passwords, private keys, or sensitive personal data.

## 10. First proof-of-work pilot

**Pilot name:** GPU Engine Documentation and Governance Pilot  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Scope:** this workflow blueprint only.  
**Delivery:** one focused documentation PR.  
**Excluded:** production automation, autonomous multi-repository writes, new credentials, branch-protection changes, merge, release, and deployment.

Pilot acceptance criteria:

- [ ] Blueprint is stored in the repository.
- [ ] Pipeline maps accurately to the canonical six stages.
- [ ] Work-unit, dependency, retry, evidence, and authority contracts are documented.
- [ ] No claim of physical GPU execution or 100 real engineers is made.
- [ ] PR contains one task in one repository and identifies checks not run.
- [ ] Owner review remains pending until the Owner acts.

This documentation-only pilot does not activate a production orchestration service. Any later runtime implementation requires a new Owner-defined scope, architecture, threat model, permissions review, tests, and separate PR(s).

## 11. Operational dashboard fields

A future dashboard may display:

- Work ID, repository, task owner/lane, dependency state, and priority.
- Queue state: `READY`, `RUNNING`, `BLOCKED`, `FAILED`, `PR-READY`, `WAITING FOR OWNER`, `MERGED`, `VERIFIED`.
- Branch, commit SHA, PR URL, and changed-file summary.
- Test/check names, observed results, timestamps, and evidence links.
- Retry count, blockers, risk notes, and next required decision.

Do not display invented worker counts, GPU utilization, completion percentages, test results, or live system status. Show `NOT CONNECTED` or `NOT MEASURED` where no real telemetry exists.

---

**Owner authority remains final.** This blueprint proposes a governed workflow; it does not grant standing write, merge, release, deployment, or cross-repository authorization.
