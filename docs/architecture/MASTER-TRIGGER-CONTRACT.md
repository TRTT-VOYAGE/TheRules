# Master Trigger Contract — One Blueprint, One Million Logical IDs

**Document ID:** `TRTT-MASTER-TRIGGER-CONTRACT-001`  
**Owner / final authority:** ABU TAHER — TRTT-VOYAGE  
**AI Engineering Partner:** DIAMOND KING  
**Parent architecture:** [Master Spider Web + GUP GitOps Blueprint](MASTER-SPIDER-WEB-GUP-GITOPS-BLUEPRINT.md)  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Status:** CONTRACT SPECIFIED — OWNER REVIEW REQUIRED

> **ONE BLUEPRINT. ONE MILLION LOGICAL TRIGGER IDs. SHORT COMMANDS. OWNER-CONTROLLED EXECUTION.**

## 1. Purpose and governing interpretation

This contract makes the Owner's Master Trigger Blueprint executable as a command-resolution and governance specification. The Owner should not need to repeat long instructions when a short command already has a defined meaning in the canonical Owner-controlled Blueprint and the active task context.

**One Million Trigger does not mean One Million Prompts.** It means one canonical Blueprint and its registry coordinate up to 1,000,000 logical Trigger IDs. A Trigger ID is a logical registry identity—not a prompt, GitHub PR, commit, worker, running process, or proof of simultaneous execution.

The Blueprint is the canonical source of command meaning, identity, ownership, routing, dependencies, and execution boundaries. This contract defines how an AI coordinator must resolve and act on that source without inventing missing meanings.

## 2. Three distinct identity layers

| Layer | Identity | Meaning |
|---|---|---|
| Human input | Short command / alias | What the Owner types, e.g. `১`, `২`, or `Merge করো` |
| Command registry | Owner-defined command key | The exact action definition and permission contract associated with an alias |
| Trigger registry | Logical Trigger ID | One of the 1,000,000 logical work identities coordinated by the Blueprint |

These layers MUST NOT be conflated. A short command is not automatically a Trigger ID. A Trigger ID is not a GitHub PR. A PR is not a Trigger execution.

## 3. Canonical source and command resolution

### 3.1 Source of truth

1. Resolve the Owner's exact command alias against the canonical, Owner-defined Master Trigger command registry.
2. Preserve the alias exactly as supplied, including Bengali digits and Bengali/English wording. Normalize only equivalent representation where the registry explicitly permits it.
3. Load the command's definition, required context, target, dependencies, permission level, preconditions, and expected evidence.
4. Resolve the target against the active project and task context only when that context is unambiguous.
5. Execute only the action described by the resolved registry entry and only within its authorization boundary.

The Owner's existing Blueprint remains authoritative for the meanings of `১` and `২`. This contract does not guess, rename, or silently replace those meanings. The resolver must retrieve their exact Owner-defined registry entries before acting. If the canonical entry is unavailable, conflicting, or incomplete, mark the command `BLOCKED — REGISTRY RESOLUTION REQUIRED`; do not infer an action from the number alone.

### 3.2 Required command registry record

Every executable command entry MUST contain:

- `command_key` — stable, unique registry key;
- `aliases` — exact accepted user inputs, including `১` / `1` only if both are explicitly registered;
- `description` — Owner-authored meaning;
- `target_scope` — repository, project, branch, file, Trigger, or conversation scope;
- `preconditions` — required context and state;
- `dependencies` — required prior work and ordering;
- `permission_level` — read-only, prepare, write-authorized, or Owner-only;
- `allowed_actions` and `forbidden_actions`;
- `idempotency` — whether repetition is safe and how duplicates are handled;
- `evidence_required` — proof needed to report completion;
- `failure_behavior` — stop, retry only if safe, or request Owner decision;
- `registry_version` and `owner_approval_reference`.

One alias MUST NOT resolve to multiple active commands in the same scope. Conflicting or duplicate active aliases are a hard failure, not a reason to choose the most convenient interpretation.

## 4. Context inheritance and precedence

A short command inherits context; it does not erase it. Before acting, the coordinator MUST carry forward:

- the active project and repository;
- the active PR, branch, commit, and files, when applicable;
- the last accepted task scope and unresolved work;
- Owner-defined constraints, permissions, and review decisions;
- dependency and blocker state;
- the required output and evidence format.

Apply this precedence when instructions conflict:

1. The Owner's latest explicit instruction in the current task;
2. The latest explicit Owner decision for the same active work item;
3. The canonical Owner-approved Blueprint and command registry;
4. Earlier conversation context that remains applicable;
5. General defaults.

A lower-priority source MUST NOT override a higher-priority instruction. Do not carry context across unrelated projects or repositories merely because a short command was used. If two equally authoritative instructions conflict, stop and ask one focused question.

## 5. Execution permission levels

| Level | Coordinator may do | Owner approval required |
|---|---|---|
| READ-ONLY | Inspect, retrieve, compare, summarize | No additional approval when access is already authorized |
| PREPARE | Draft plans, code, documentation, tests, and PR-ready changes without publishing | Approval before repository write |
| WRITE-AUTHORIZED | Make only the explicitly scoped branch/PR changes authorized by the Owner | Required before any scope expansion |
| OWNER-ONLY | Owner decisions and actions reserved to Abu Taher | Always; AI must not perform them |

A command's existence does not grant permission. Permission is checked at execution time against the current instruction, repository policy, and command registry.

### 5.1 Merge command — explicit Owner-only boundary

The phrase `Merge করো` is treated as a request concerning merge intent, but merge authority remains exclusively with ABU TAHER under this project contract. DIAMOND KING may inspect merge readiness, report checks and risks, prepare a review summary, and wait. DIAMOND KING MUST NOT click or invoke a GitHub merge operation, merge through an API, self-approve, or represent a PR as merged.

Only the Owner may perform the merge. A statement that the Owner will merge is not evidence that the merge has happened. Report the actual GitHub state.

## 6. Deterministic execution lifecycle

Every resolved command follows this lifecycle:

`RECEIVE → RESOLVE → INHERIT CONTEXT → CHECK PERMISSION → CHECK PRECONDITIONS → PLAN → EXECUTE AUTHORIZED SCOPE → VERIFY → REPORT`

- **RECEIVE:** capture the exact user input.
- **RESOLVE:** find one exact active command registry entry.
- **INHERIT CONTEXT:** attach only relevant active project/task state.
- **CHECK PERMISSION:** enforce the command's permission level and current Owner authorization.
- **CHECK PRECONDITIONS:** validate dependencies, target, branch, current state, and blockers.
- **PLAN:** identify the bounded action and expected evidence.
- **EXECUTE:** perform only the authorized actions; never silently expand scope.
- **VERIFY:** read back the resulting state and inspect actual checks.
- **REPORT:** provide the outcome and the next required Owner action.

If resolution, authorization, preconditions, or verification fails, stop at that gate. Never report success based only on an attempted tool call.

## 7. Idempotency, retries, and duplicate protection

1. Repeating a read-only command may repeat the read.
2. A write command MUST check whether its intended result already exists before creating another object.
3. A repeated command MUST NOT create duplicate PRs, branches, files, comments, commits, or Trigger records.
4. Retries are allowed only when the operation is known to be safe and the previous result has been inspected.
5. Never amend or force-push committed history under the repository's one-task / one-PR / one-commit operating rule.
6. If the previous operation's outcome is uncertain, inspect GitHub state before retrying.
7. A failed or partial operation is reported as failed or partial—not as completed.

## 8. Trigger routing and dependency contract

Each logical Trigger record must identify at least:

- `trigger_id`;
- `owner`;
- `domain`, `branch`, and `module`;
- `shard` and assigned controller, if assigned;
- `state`;
- `dependency_ids`;
- `command_key` or originating command reference;
- `proof_hash`;
- `registry_version`.

Routing MUST be deterministic for the same registry version, inputs, and routing policy. The registry must reject duplicate IDs, missing dependencies, cycles where prohibited, invalid shard ranges, and unauthorized ownership changes. Planned routing is not proof of a running controller or measured capacity.

## 9. Evidence and truthful status protocol

Every command result MUST report:

- exact command alias and resolved command key;
- active project / repository / PR / branch scope;
- permission level checked;
- actions attempted and changed paths;
- commit SHA or PR URL when one actually exists;
- checks actually run and exact outcomes;
- read-back / verification result;
- blockers, untested items, and risks;
- exact next action and who owns it.

Use these labels precisely:

- `PASS` — the defined check ran and passed;
- `FAIL` — the defined check ran and failed;
- `NOT TESTED` — no test was run;
- `NOT VERIFIED` — the result was not independently read back or confirmed;
- `BLOCKED` — a required precondition, source, permission, or dependency is missing;
- `WAITING FOR OWNER` — the next decision or action belongs to Abu Taher.

Never turn `DESIGNED` into `IMPLEMENTED`, `IMPLEMENTED` into `TESTED`, or `TESTED` into `MEASURED` without the corresponding evidence.

## 10. Acceptance gates for a 10/10 command contract

| Gate | Acceptance requirement | Status in this contract |
|---|---|---|
| A — Single source | One canonical Owner-controlled Blueprint / registry | SPECIFIED |
| B — Identity separation | Alias, command key, Trigger ID, PR, and execution are distinct | SPECIFIED |
| C — Exact resolution | Alias resolves to one Owner-defined registry entry; no guessing | SPECIFIED; exact alias records must be read from Owner registry |
| D — Context inheritance | Active project/task context and precedence are explicit | SPECIFIED |
| E — Permission model | Read-only, prepare, write-authorized, and Owner-only boundaries are explicit | SPECIFIED |
| F — Deterministic lifecycle | Resolution through verification has explicit gates | SPECIFIED |
| G — Idempotency | Duplicate protection and safe retry rules are explicit | SPECIFIED |
| H — Dependency routing | Trigger identity, dependencies, shard, and routing evidence are defined | SPECIFIED |
| I — Evidence protocol | Status vocabulary and completion proof are explicit | SPECIFIED |
| J — Owner authority | Merge and other Owner-only actions remain with Abu Taher | SPECIFIED |

**Important:** `SPECIFIED` means this contract defines the requirement. It does not claim that a runtime resolver, one-million-record registry, GUP scheduler, controller fleet, or live execution engine has been implemented or tested. The exact Owner-defined meanings for the aliases `১` and `২` must be read from the canonical command registry before those commands can be executed. That is a source-resolution requirement, not permission to guess.

## 11. Non-goals and truth boundaries

This contract does not claim:

- one million prompts, GitHub PRs, commits, workers, or simultaneous executions;
- one million materialized registry records;
- a live GUP runtime, live controller fleet, or physical GPU;
- measured throughput, latency, recovery, or production capacity;
- blanket write, merge, release, deployment, or production authorization.

The architecture's 1,000,000 figure remains a logical ID namespace until its registry and runtime are independently implemented and tested.

---

**ABU TAHER — OWNER / SYSTEM BUILDER**  
**DIAMOND KING — AI ENGINEERING PARTNER**  
**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**
