# Governance Amendment — Controlled PR Entry and Owner Exceptions

**Policy repository:** `TRTT-VOYAGE/TheRules`  
**Human Owner / final authority:** ABU TAHER  
**AI engineering partner:** DIAMOND KING ASSISTANT  
**Status:** PROPOSED — effective only after Owner review and merge  
**Prepared:** 2026-12-20

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## Controlled PR entry flow

![Controlled pull request entry workflow](assets/controlled-pr-entry.svg)

## 1. Purpose

Clarify how documentation and implementation pull requests may be prepared when repository workflows, existing governance instructions, or automated checks could otherwise block safe progress.

This amendment does not silently repeal earlier Owner decisions. It defines a controlled, auditable exception process and preserves the Owner's final authority.

## 2. Owner authority

1. ABU TAHER remains the sole Human Owner and final decision-maker.
2. Every PR remains subject to Owner review and merge.
3. DIAMOND KING ASSISTANT may prepare scoped branches, commits and PRs only within currently valid authorization and repository permissions.
4. The assistant must not approve or merge its own PR, bypass review, write to protected default branches, force-push, or delete branches.
5. A chat instruction from the Owner may authorize a clearly bounded task-specific exception, but must never be represented as a permanent policy change unless recorded in and accepted through the repository's governance process.

## 3. No-test and workflow execution rule

The no-test instruction in the merged full-ecosystem authorization remains the default:

- Do not manually run tests, CI, workflow dispatches, crawlers, benchmarks, or synthetic load/concurrency jobs without a separate Owner decision.
- Inspect workflow definitions and trigger conditions before creating or updating a PR.
- Do not claim that a test passed, ran, or was verified unless supported by execution evidence.
- Record assistant-run test status accurately as `NOT RUN` when no test was executed by the assistant.

A PR event may automatically activate an existing GitHub Actions workflow. Such an event is distinct from a manual workflow dispatch, but it can still execute tests. The assistant must disclose this risk before the PR is opened and must not describe an automatic run as a manual test.

## 4. Bounded Owner exception

The Owner may explicitly authorize a one-task or one-PR exception to a prior no-test or workflow restriction.

Every exception must identify:

- The exact repository and task or PR.
- The specific workflow or test activity being allowed.
- Whether automatic PR-triggered execution is accepted.
- The exception's duration and scope.
- Any activities that remain prohibited.

An exception is limited to its stated scope. It does not authorize unrelated workflow dispatches, crawler runs, benchmarks, production actions, settings changes, or future PRs.

## 5. This PR's recorded exception

The Owner explicitly instructed the assistant in the conversation dated **2026-12-20** to create this Governance Amendment PR after being informed that the active `quality.yml` workflow has a `pull_request` trigger and runs automated quality and test commands, responding: **“I need pr. no problem.”**

For this PR only, that instruction is treated as Owner acceptance of the known automatic PR-triggered workflow risk. The assistant did not manually dispatch the workflow or run tests. GitHub may execute the workflow automatically because of the PR event.

This record does not grant a general test permission or authorize automatic workflow execution for other PRs.

## 6. Safe PR-entry checklist

Before opening a PR, record:

1. Canonical repository identity and default branch.
2. Current base commit SHA.
3. Existing branch and open-PR duplicate/conflict check.
4. Repository instructions and relevant governance.
5. Workflow state and event triggers.
6. Owner authorization and any bounded exception.
7. Exact changed paths and commit SHA.
8. Test status and known untested risks.

If any required evidence is missing or stale, stop and report `HOLD` rather than guessing.

## 7. Documentation preparation

Architecture, schemas, registry records, dependency maps, audit formats, and implementation plans may be prepared in scoped feature branches when the relevant authorization permits it.

Preparation does not prove runtime integration, test success, deployment readiness, or production operation. Each repository change must remain isolated, reviewable, and traceable to its source evidence.

## 8. Authorization status and historical accuracy

When a merged PR grants an authorization, its document status must not continue to imply that the grant is merely awaiting merge. Update status metadata through a separate reviewed change that preserves the original decision and history. Do not silently rewrite historical records.

## 9. Truthful status vocabulary

Use these labels consistently:

- `DESIGNED` — specification or architecture prepared.
- `IMPLEMENTED` — change committed and read back.
- `NOT RUN` — assistant did not execute the test or workflow.
- `AUTOMATIC WORKFLOW MAY RUN` — a repository event can activate configured automation.
- `NOT VERIFIED` — evidence is insufficient.
- `HOLD` — a concrete authorization or evidence gate is unresolved.
- `WAITING FOR OWNER` — Owner review or merge is next.
- `MERGED` — GitHub confirms the Owner merged the PR.
- `RUNTIME VERIFIED` — only with separate, authorized runtime evidence.

## 10. Explicit exclusions

This amendment does not authorize:

- Assistant approval or merge.
- Direct default-branch writes, force-push, or branch deletion.
- Changes to repository settings, rulesets, protections, secrets, or workflow permissions.
- Manual workflow dispatch or test execution beyond a separately recorded Owner exception.
- Live crawling, production data changes, deployment, release, or external account actions.
- Access to private repositories, secrets, credentials, or private account data.
- Work in excluded repositories.

## 11. Acceptance criteria

- Owner authority and personal merge control remain unchanged.
- The no-test instruction remains the default unless an exact exception is recorded.
- Automatic PR-triggered workflows are disclosed before PR creation.
- Exceptions are task-specific, time-bounded, and auditable.
- No workflow, repository setting, or permission is changed by implication.
- Test and runtime claims are supported by actual evidence.
- Historical authorization records remain traceable.

---

**ABU TAHER — HUMAN OWNER / FINAL AUTHORITY**  
**DIAMOND KING ASSISTANT — AI ENGINEERING PARTNER**  
**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**