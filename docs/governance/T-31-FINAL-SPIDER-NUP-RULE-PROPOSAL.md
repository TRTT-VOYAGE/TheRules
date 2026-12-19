# T-31 — FINAL SPIDER-NUP Operating Rule

**Document ID:** `TRTT-T31-SPIDER-NUP-001`
**Owner:** ABU TAHER — TRTT-VOYAGE
**AI operating identity:** DIAMOND KING
**Status:** PROPOSAL — OWNER REVIEW AND MERGE REQUIRED
**Scope:** Trigger-driven Spider Web, NUP and GUP repository work

![FINAL SPIDER-NUP operating loop](../../assets/T-31-final-spider-nup-loop.svg)
**Change type:** Governance addendum; no runtime or repository settings changed

## 1. Owner instruction and intent

This proposal records the Owner's requested operating style:

- **STYLE = SPIDER + NUP.**
- The Spider Web Loop moves step by step from one repository to the next, following recorded dependencies and evidence.
- A valid Trigger is the Owner's task-level authorization for the exact bounded work item it identifies. The AI must not repeatedly ask for the same approval.
- Work must continue through implementation and evidence, not stop after creating a plan or opening a PR.
- The operating objective is a 12-day mission to improve the authorized GitHub portfolio. Twelve days is a target window, not a guarantee that every repository can be safely completed.

This addendum is proposed to supersede conflicting older workflow wording only after Owner merge and reconciliation of the linked canonical contracts. It does not silently change GitHub repository settings, branch protections, installed app permissions, or external platform policy.

## 2. Child PR only — no Mother PR

1. Do not create a new Mother PR for this operating loop.
2. Each Trigger that requires a repository change produces one focused Child PR in the target repository.
3. One Child PR must contain one coherent task for one repository. Never combine unrelated repositories or tasks.
4. A Trigger that is read-only, blocked, or requires no repository change may produce an evidence record instead of a PR; do not create an empty or artificial PR merely to satisfy a count.
5. Before creating a Child PR, inspect existing open PRs, branches, and history. Update/reuse the matching active Child PR when appropriate; do not duplicate work.
6. Maintain an append-only Trigger-to-Child-PR ledger with Trigger ID, repository, branch, base SHA, head SHA, PR URL/number, checks, merge state, and read-back evidence.
7. PR counts are actual GitHub PR records, not inferred arithmetic. The ledger is authoritative; never invent or inflate counts.

## 3. Trigger authorization — no repeated approval prompts

A Trigger authorizes the bounded work item only when its target repository, intended outcome, and inherited constraints are unambiguous in the active project context.

Within that scope, DIAMOND KING may inspect, plan, create a feature branch, implement, commit, open/update the Child PR, run checks that are already authorized, read back the result, and continue to the next dependency-ready step without asking the Owner to repeat the same approval.

A Trigger does **not** authorize:
- work in an unrelated repository or an expanded scope;
- access to private safety repositories or disclosure of their identities/metadata;
- changing repository visibility, ownership, permissions, secrets, rulesets, or branch protection;
- deleting repositories/branches, force-pushing, rewriting history, or bypassing required checks;
- releases, production deployments, external publication, paid services, or third-party actions;
- ignoring a failed check, unresolved security/privacy/license issue, or changed approved scope.

If a task crosses one of these boundaries, stop only that affected action and report the exact blocker. Continue independent work that remains within the Trigger's scope and authorization.

## 4. Automatic merge after verified PASS

The Owner requests that eligible Child PRs be merged automatically after GitHub checks and commit evidence pass, without a repeated per-PR approval prompt.

For this standing delegation to be operational, this policy must be merged by the Owner and the relevant repository must permit the action through its actual GitHub permissions, rulesets, branch protections, and required reviews. No tool or workflow may bypass those controls.

An eligible PR may be merged or have GitHub Auto-Merge enabled only when **all** conditions are verified immediately beforehand:

1. The PR maps to a valid, active Trigger and the exact authorized repository/task scope.
2. The PR is open, non-draft, targets the intended base, and is mergeable without conflict.
3. The current head SHA is the exact SHA whose changes were inspected; the diff has not materially changed.
4. Every configured required status check has completed successfully. Missing, pending, skipped-required, or failing checks are not PASS.
5. All repository-required reviews and approvals are satisfied by authorized reviewers. The AI never self-approves or impersonates the Owner.
6. No unresolved review thread or material security, privacy, licensing, provenance, or scope blocker remains.
7. The merge method is allowed by the repository. No ruleset, branch protection, required review, or check is bypassed.
8. The merge actor is authorized by the merged policy and the platform's actual permissions.

If any condition fails, do not merge. Mark the PR `FAIL`, `BLOCKED`, or `WAITING` as appropriate, fix only issues within the authorized scope, rerun only permitted checks, and reassess. A changed head SHA requires a fresh check of the new commit. Do not endlessly retry a failing gate or conceal a failure.

After a successful merge, record the merge commit, actor, timestamp, final head SHA, and read-back evidence. A merge is not proof of deployment or runtime operation.

## 5. Fork respect and provenance

Forked repositories remain a separate lane.

- Preserve the original upstream owner's identity, copyright notices, license text, attribution, required notices, and source history.
- Never overwrite upstream `main` or another protected/default branch.
- Work only on a dedicated branch in the fork or another explicitly authorized writable repository.
- Open a Child PR against the correct target branch/repository, with the upstream relationship and intended direction stated accurately.
- Clearly distinguish upstream code from original TRTT-VOYAGE modifications.
- Do not relicense upstream code or claim upstream work as first-party authorship.
- If the fork's ownership, license, contribution route, or permitted target is unclear, stop that repository's write work and mark it `BLOCKED`.

## 6. Spider Web ↔ GUP operating loop

The intended sequence alternates between the Spider Web and GUP workstreams:

`SPIDER WEB → GUP → SPIDER WEB → GUP → …`

- **Spider Web pass:** resolve the next repository/node from the authorized registry, verify its identity and lane, inspect dependencies, select one bounded task, and prepare its Child PR and evidence.
- **GUP pass:** reconcile the Trigger queue, dependency order, batch ledger, status, and next eligible node. GUP may schedule or coordinate only capabilities that are actually implemented and authorized.
- Move to the next repository only after the current node has a recorded disposition: `MERGED`, `PR-READY`, `BLOCKED`, `NOT TESTED`, or another evidence-backed state.
- A blocked node must not block unrelated nodes unless a real dependency requires it.
- Do not claim that a graph, scheduler, crawler, controller, or runtime is live unless its operation has been independently verified.

The existing GUP `PLAN_ONLY` boundary remains in force until a separate, reviewed implementation and authorization explicitly changes it. This document alone does not activate network crawling, cross-repository writes, workflow dispatch, or a live scheduler.

## 7. Twelve-day mission controls

The 12-day mission is a time-boxed delivery objective, not permission for uncontrolled or unattended infinite execution.

- Work in bounded Trigger steps and repository batches.
- Respect GitHub rate limits, API limits, platform availability, and the permissions actually granted.
- Keep an append-only evidence ledger and publish accurate progress.
- Prioritize high-dependency hubs and the next dependency-ready repository; do not claim every repository is fixed merely because the time window ended.
- At the end of each work session, leave a resumable state: last completed Trigger, current repository, branch/PR, head SHA, check status, blocker, and next action.
- Stop on security, privacy, provenance, license, destructive-action, or permission uncertainty.

## 8. Required status vocabulary

Use only evidence-backed states:

- `PASS` — the defined check actually ran and passed.
- `FAIL` — the defined check ran and failed.
- `NOT TESTED` — no test/check was run.
- `NOT VERIFIED` — evidence or read-back is incomplete.
- `PR-READY` — the scoped change is committed and a reviewable PR is ready.
- `MERGED` — GitHub confirms the PR merged.
- `BLOCKED` — a required permission, dependency, source, or decision is missing.
- `WAITING` — a platform-required review or external condition remains pending.

Never describe a planned action as completed. Never treat a successful commit as a passing test, a merged PR as a deployment, or a visual graph as proof of live integration.

## 9. Migration and precedence

After this proposal is merged, the Owner-designated maintainers must reconcile conflicting language in:
- `docs/architecture/MASTER-TRIGGER-CONTRACT.md`;
- `docs/governance/OWNER-GOVERNED-GITOPS-PIPELINE.md`;
- `docs/architecture/DIAMOND-KING-OPS-MOTHER-CHARTER.md`, if present on the active default branch;
- the Discovery Hub's corresponding operating and authorization documents.

Until that reconciliation is merged, conflicting older controls remain effective wherever they are stricter. This proposal does not retroactively authorize earlier work or bypass repository-specific rules.

## 10. Acceptance

This is a documentation-only proposal. It changes no workflow, code, secret, repository setting, permission, branch protection, deployment, or runtime behavior.

**Owner action:** Review and merge this T-31 Child PR if the proposed operating contract is accepted. After merge, reconcile the canonical contracts and confirm the actual GitHub permissions before enabling automatic merge execution.

**ABU TAHER — ASHES KING — TRTT-VOYAGE**
**TRUTH FIRST. FORK RESPECT. EVIDENCE BEFORE PASS.**
