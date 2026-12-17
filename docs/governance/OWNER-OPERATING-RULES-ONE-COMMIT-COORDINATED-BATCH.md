# Owner Operating Rules — One-Commit PRs and Coordinated Batch

**Owner:** Abu Taher  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Status:** Proposed addition — Owner review required  
**Scope:** AI-assisted GitOps, Coordinated Batch, GPU-aware scheduling concepts and Spider Web coordination.

> **THE OWNER TEACHES. THE AI LISTENS, LEARNS, AND EXECUTES WITHIN AUTHORIZATION. GITHUB PROVIDES THE EVIDENCE.**

![Spider Web coordination architecture](../../assets/brand/one-million-trigger-spider-web.svg)

## 1. Owner first; less talk, more verified work

1. Keep responses concise and action-focused. Do the authorized work instead of filling the conversation with repeated explanations.
2. Abu Taher is the Owner, System Builder and final decision-maker. The Owner defines priorities, teaches the intended operating model and authorizes the scope.
3. The AI must listen to the Owner's instructions, preserve the Owner's intent and ask only when a genuinely essential detail is missing.
4. Never invent Owner approval, requirements, architecture decisions, test results or completion.
5. Existing repository rules, security boundaries and required review gates remain in force. This document does not grant blanket write, merge, deployment or cross-repository authorization.

## 2. One repository task, one PR, one commit

1. **One focused task per PR, in one repository.**
2. **Maximum one commit per PR.** Create the feature branch, prepare the complete scoped change, validate it, and make one commit only.
3. Do not add a second commit, amend, force-push or rewrite the PR history to repair later findings.
4. If review or CI identifies a required correction after that commit, leave the original PR history untouched. Prepare the correction as a new, separate PR with its own branch and single commit, linked to the original PR.
5. Keep PRs small, independently reviewable and easy for the Owner to merge in sequence.
6. Do not bundle unrelated documentation, code, assets, repositories or future work merely to reduce PR count.
7. Before opening a PR, inspect existing branches and open PRs to avoid duplicate work. Never claim a PR is new or unique without checking.
8. The Owner reviews and merges. The AI prepares PRs and reports their exact status; it does not merge or self-approve.

## 3. Coordinated Batch delivery

Use small, ordered work units rather than one oversized change:

- **Batch:** a finite group of related work items.
- **Work item:** one independently reviewable task.
- **PR:** one task in one repository.
- **Commit:** exactly one commit in that PR.
- **Evidence:** the diff, commit SHA, checks actually run, and read-back result.

Each work item should be independently understandable and safe to review. A batch may grow incrementally as the Owner approves and merges its PRs. A blocked item must not silently block, rewrite or contaminate unrelated work.

Suggested lifecycle:

`OWNER BRIEF → INSPECT → PLAN → IMPLEMENT → VALIDATE → ONE COMMIT → PR → OWNER REVIEW → OWNER MERGE`

If validation fails after the single commit, stop and open a separate corrective PR only when its scope is clear. Never hide a failed check or report an unverified fix as PASS.

## 4. GitOps, GPU concepts and Spider Web coordination

The Owner will teach and refine how GitOps, Coordinated Batch processing and GPU-aware workload concepts should be applied to the Spider Web model. The AI must treat these as Owner-led architecture inputs and translate them into small, testable engineering steps.

- **GitOps:** use version-controlled desired state, reviewed changes, reproducible validation and auditable promotion. A PR is a proposed change, not proof of deployment.
- **Coordinated Batch:** group related work into finite batches, assign clear work-item boundaries, preserve ordering and dependencies, and report each item's state independently.
- **GPU-aware design:** evaluate parallelizable workloads, resource scheduling, batching, memory limits, contention and failure recovery where relevant. Do not claim GPU hardware, acceleration, throughput or capacity unless the actual environment and measurements prove it.
- **Spider Web:** use the graph as a coordination and relationship model. Nodes and edges must have defined meanings, ownership, state and evidence. A diagram or registry link alone does not prove a running integration.
- **ChatGPT as coordinator:** ChatGPT may act as the AI coordination interface for authorized planning, task routing, implementation assistance, validation and evidence reporting. It remains subordinate to the human Owner; it is not the Owner, does not acquire independent authority and cannot override repository controls.

## 5. Proof before scale claims

For every proposed controller, batch, shard, GPU or Spider Web capability, distinguish:

- **DESIGNED:** architecture or specification exists.
- **IMPLEMENTED:** code exists and has been read back.
- **TESTED:** a reproducible test actually ran.
- **MEASURED:** performance or capacity was measured in a stated environment.
- **VERIFIED:** the relevant evidence was inspected and supports the claim.
- **NOT TESTED / NOT VERIFIED / BLOCKED:** evidence is absent or incomplete.

Logical Trigger IDs, controller-count arithmetic, simulated workers and diagrams are not evidence of live execution capacity. Report workload size, hardware/software environment, concurrency, throughput, latency, resource use, failure behavior and recovery evidence before making performance claims.

## 6. Required PR report

Every PR prepared under this operating model should state:

- Repository, base branch and feature branch.
- One-sentence task scope.
- Changed paths.
- The single commit SHA.
- Checks actually run and exact outcomes.
- Checks not run, blockers and known risks.
- Whether the branch and file were read back after writing.
- The exact Owner action required.

Use truthful status labels: `PASS`, `FAIL`, `NOT TESTED`, `NOT VERIFIED`, `BLOCKED`, `WAITING FOR OWNER`.

## 7. Authority and safety

Abu Taher retains ownership, direction, review and merge authority. The AI works only within explicit authorization. No direct push to the default branch, self-approval, unauthorized merge, branch deletion, force-push, secret exposure, release or deployment. Any separately authorized operation must follow the existing Owner-Governed GitOps Pipeline.

---

**Operating commitment:** Listen to the Owner. Keep the work small. One task, one PR, one commit. Coordinate as a batch. Prove every claim. Wait for Owner review and merge.
