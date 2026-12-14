# T-2 — One-Million Trigger Engine Architecture & Capacity Blueprint

**Date:** 2026-12-14  
**Owner:** Abu Taher  
**Governance repository:** `TRTT-VOYAGE/TheRules`  
**Status:** BLUEPRINT IN PROGRESS · NO ENGINE IMPLEMENTATION CLAIMED  
**Programme target:** 1,000,000 meaningful Programme Triggers  
**Operating rule:** HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. T-2 objective and scope

Define a credible path from the existing trigger-related work in DR-DK SOVEREIGN AI OS to a governed system that can **track and eventually execute** one million independently verifiable work units.

T-2 is a design, evidence-mapping and capacity-test-planning batch. It does not implement a scheduler, start a background worker, change another repository, deploy a service, or prove million-trigger capacity.

This document is committed only to TheRules because the current Spider Web execution contract authorizes TheRules as the sole merge-authorized repository. The other five mandatory repositories remain read-only.

## 2. Trigger arithmetic and terminology

| Unit | Meaning | Programme value |
|---|---|---:|
| Programme Trigger | One distinct, bounded, independently verifiable work unit | 1,000,000 total target |
| Owner Trigger | One Owner-issued batch envelope | 100 child slots per batch |
| Child Work Unit | One task slot inside an Owner Trigger | 100 slots per batch |

At full target: **1,000,000 Programme Triggers ÷ 100 child slots = 10,000 Owner Trigger batches.**

These are separate counters. A slot, plan, issue, commit, test run or PR is not automatically a completed Programme Trigger. Completion requires the unit's own acceptance criteria and evidence.

## 3. Current architecture discovered — reuse, do not duplicate

Read-only inspection found substantial trigger-related material in `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`, including:

- `governance/docs/KINGS-TRIGGER-SYSTEM-DESIGN-V1.md` — command intake, policy gate, task lifecycle, checkpoint, PR and Agent Bridge boundaries.
- `governance/docs/KINGS-TRIGGER-DURABLE-TASK-STATE-V1.md` and `governance/schemas/kings-trigger-task-state.schema.json` — versioned task-state contract and validator direction.
- `governance/docs/KINGS-TRIGGER-GITHUB-QUEUE-V1.md` and `operations/scripts/kings_trigger_queue.mjs` — GitHub Issue queue record, task idempotency key and deterministic checkpoint event IDs.
- `governance/docs/KINGS-TRIGGER-AGENT-BRIDGE-PHASE4-V1.md` — authenticated event ingress and adapter boundary.
- `operations/scripts/dk_event_idempotency_audit.mjs` and `operations/agent-bridge/file-event-store.mjs` — deterministic duplicate/retry/locking audit design.
- `operations/tests/` — trigger queue, state, worker, bridge, dispatch and event-store test files.
- Existing `.github/workflows/*trigger*.yml` files — GitHub Actions-based paths already present in that repository.

**Inspection is not execution:** the files above were read from the public default branch; their test suites were not run as part of T-2. The presence of code, workflows or tests does not prove a live end-to-end trigger runtime.

### Important implementation gaps found

1. The inspected queue builder constrains `trigger_id` to 1–50. That field is not yet a demonstrated global one-million Programme Trigger counter.
2. The queue's task ID / idempotency scheme is useful prior art, but no one-million-record registry, partitioning strategy or reconciled completion ledger was verified.
3. The inspected event-idempotency audit includes a 12-delivery concurrency scenario and a single-host file-store path. This is not proof of distributed multi-host locking or million-event throughput.
4. The Agent Bridge documentation says there is no production HTTPS endpoint, host-managed persistent volume or approved model/agent runtime configured. Automatic ChatGPT wake-up remains **NOT VERIFIED**.
5. The existing OS-AI queue design relies on manually dispatched GitHub Actions for some persistence steps. T-2's target path below does **not** depend on GitHub Actions.
6. No measured million-trigger throughput, storage, GitHub API quota, recovery or long-duration soak result was found.

## 4. Target architecture — Actions-free control and execution path

```text
OWNER COMMAND (T-2 / next Owner Trigger)
        |
        v
CHATGPT INTAKE + BATCH ENVELOPE
        |
        v
100 CHILD-WORK-UNIT SLOTS
        |
        v
POLICY / SCOPE / DUPLICATE ADMISSION GATE
        |
        v
DURABLE TRIGGER REGISTRY + APPEND-ONLY EVENT LEDGER
        |
        v
MANUAL, BOUNDED CHATGPT EXECUTION WHEN INVOKED
        |
        v
TESTS + DIFF REVIEW + READ-BACK + EVIDENCE
        |
        v
ONE COHERENT REPOSITORY-SCOPED PR WHEN CODE CHANGES
        |
        v
OWNER REVIEW AND MERGE
        |
        v
POST-MERGE VERIFICATION + LEDGER UPDATE
```

### Component responsibilities

| Component | Responsibility | Required invariant |
|---|---|---|
| Owner intake | Accept one explicit batch command and preserve the original brief | No inferred permission or hidden scope expansion |
| Batch planner | Assign up to 100 distinct child work units | No filler; unneeded slots remain unassigned |
| Registry | Allocate stable, globally unique Programme Trigger IDs | No duplicate ID; counters never reset |
| Admission gate | Validate owner, repository, paths, risk, dependency and approval | Fail closed on unknown or unauthorized scope |
| Event ledger | Record state transitions and evidence append-only | No silent overwrite; replay is idempotent |
| Executor | ChatGPT works only while an authorized interaction/runtime is active | No claim of background work or automatic wake-up |
| Verification | Run relevant checks and read back GitHub evidence | PASS only when the named check actually ran |
| PR handoff | Package related changes into a repository-scoped PR | No PR-per-trigger quota; no cross-repository PR fiction |
| Owner gate | Owner reviews and merges | AI never self-approves or merges |

### Actions-free meaning

- Do not add, dispatch or depend on GitHub Actions for the T-2 target path.
- GitHub remains the inspectable source of truth for approved source changes, PRs, commits and evidence.
- A ChatGPT interaction can perform bounded work using available GitHub tools while the interaction is active. It does not run continuously after the interaction ends.
- Any future always-on worker or automatic model invocation is a separate architecture and authorization decision; hosting, credentials, rate limits, privacy and possible costs must be reviewed first.

## 5. Registry and durable-state design requirements

The final storage implementation is **not selected** by this blueprint. Capacity tests must compare candidate storage patterns before adoption.

Required logical records:

- **Programme Trigger:** stable ID, outcome, owning repository, path scope, dependencies, risk, acceptance criteria, status, evidence references and timestamps.
- **Owner Batch:** stable batch ID, original Owner brief, 100 child slots, assigned/unassigned counts, batch status and evidence.
- **Event:** deterministic event ID, trigger ID, event type, actor, timestamp, prior state, new state and evidence reference.
- **Execution checkpoint:** branch/head SHA, completed step, next step, checks run, checks not run, blockers and PR URL.
- **Approval record:** exact protected action, scope, Owner decision and evidence reference.

Required lifecycle states:

`UNASSIGNED → PLANNED → INSPECTED → IMPLEMENTED → TESTED → PR-READY → MERGED → VERIFIED`

Exceptional states: `BLOCKED`, `NOT TESTED`, `NOT VERIFIED`, `WAITING FOR OWNER`, `CANCELLED`.

State transitions must be validated. A PR-open state is not merged; merged is not deployed; deployed is not proof of correct production behavior.

### Scale-safe storage principles

- Partition records by programme and Owner batch; never load the entire million-record ledger to process one task.
- Keep a compact batch manifest with 100 child slots and references to detailed evidence.
- Use deterministic IDs and idempotency keys for commands, events and retries.
- Use optimistic concurrency/version checks or an equivalent atomic claim mechanism; never allow two workers to own the same active task silently.
- Preserve an append-only event history and a separately derived current-state view.
- Define retention, archival, backup, restore and corruption-recovery behavior before production use.
- Do not assume GitHub Issues, repository files, a single-host JSONL file or a free database can sustain the target without measurement.
- Do not store credentials, customer records or private-repository details in public trigger records.

## 6. Capacity and reliability test plan — NOT YET RUN

Use synthetic, non-sensitive fixtures only. No production customer data and no private-repository inventory.

| Test stage | Synthetic scale | Required evidence |
|---|---:|---|
| Contract correctness | 100 work units | Schema validation, valid/invalid transitions, exact counts |
| Batch replay | 100-slot batch repeated 2–10 times | Duplicate deliveries create no duplicate work or side effects |
| Registry growth | 1,000 and 10,000 records | Stable lookup, partition correctness, no ID collisions |
| Portfolio-scale simulation | 100,000 records | Memory, storage, lookup, indexing and recovery measurements |
| Mission-scale simulation | 1,000,000 records | Full reconciliation, partition scans, count accuracy and resource profile |
| Concurrency | 1, 2, 4, 8, 16, 32, 64 synthetic workers | Exactly one accepted claim per active work unit |
| Failure injection | Claim, write, acknowledgement and restart boundaries | No lost accepted event; safe replay; visible terminal failure |
| Rate-limit behavior | Controlled API throttling and 429/5xx simulation | Backoff, retry budget, checkpoint preservation and stop behavior |
| Long-run soak | Duration set after baseline | Memory growth, lock leakage, queue lag and recovery report |

### Non-negotiable correctness gates

- Zero duplicate accepted Programme Trigger IDs.
- Zero duplicate side effects from replaying the same idempotency key.
- No lost acknowledged event during injected failure/restart tests.
- Every completed item reconciles to its evidence and exact repository commit/PR where applicable.
- Every batch reconciles to exactly 100 slots, including explicitly unassigned slots.
- Unknown or unauthorized repository/path/action requests fail closed.
- Rate-limit exhaustion pauses work safely; it never creates a false PASS.
- All capacity claims name the exact dataset size, environment, tool versions, run count and results.

**No throughput target is invented here.** First collect a reproducible baseline, then define the required throughput and latency budget with the Owner. One million tracked records and one million executed tasks are separate capabilities.

## 7. Mandatory six-repository baseline — 2026-12-14

All six Owner-designated repositories were checked for repository metadata, latest default-branch commit, open PR count and reported commit status. All six resolved as public, non-archived repositories on `main`. The open-PR count was zero for each at inspection time.

| Mandatory repository | Latest inspected main SHA | Open PRs | Open issues | T-2 handling / status |
|---|---|---:|---:|---|
| [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | `3f7cefbdbe77c01332496dc40cbfdeb42ece4637` | 0 | 0 | Read-only; no trigger code change. Vercel status on this SHA is **FAIL**; cause not investigated in T-2. |
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | `bddf43b652cff68ad17d8fe68000e798b490af42` | 0 | 0 | Read-only; no trigger code change. No status contexts returned; runtime status **NOT VERIFIED**. |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | `20c6516793d6a10378bfa32d473eefc92636c950` | 0 | 0 | Read-only; no product code change. Trigger integration not tested; **NOT VERIFIED**. |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | `26420c194150125fe5ba29ce6ffeb9e0da469068` | 0 | 0 | Central T-2 blueprint repository; only repository changed by this PR. |
| [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | `20248539771c315edd163df1bac7a6688508f8fd` | 0 | 9 | Read-only architecture/source inspection. Existing trigger components found; million-scale and production runtime **NOT VERIFIED**. |
| [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | 0 | 0 | Read-only; no trigger code change. Live registry integration not tested; **NOT VERIFIED**. |

For the five latest commits other than Publishing, GitHub returned no status contexts. Absence of status contexts is **not** a green check. Commit dates and repository metadata were fetched on 2026-12-14 UTC; exact SHAs above identify the inspected snapshots.

### Permission and dependency boundary

- TheRules is the only merge-authorized repository under the current programme contract.
- The other five repositories were inspected read-only. Their inclusion in this table grants no write permission.
- No cross-repository runtime dependency was proven by this metadata audit. Role descriptions and links are not verified integration edges.
- The 9 open OS-AI issues were observed but not triaged or changed in T-2.
- The Publishing Vercel failure was observed but not diagnosed or repaired.

## 8. Governance drift and unresolved risks

The current TheRules constitution and Owner Memory specify a **1,000,000** Programme Trigger target. However, the inspected OS-AI `AGENTS.md` and `governance/docs/1000-TRIGGER-MASTER-ORCHESTRATION-PLAN.md` still describe a **100,000** trigger programme. This is a documentation conflict in the read-only OS-AI repository.

The latest canonical TheRules directive controls this T-2 blueprint. The OS-AI files were not edited because the current one-merge rule does not authorize changes there. Reconcile this drift only through a separately authorized OS-AI change path.

Other unresolved risks:
- GitHub API quotas and practical issue/commit scale are not benchmarked.
- The final registry backend, sharding, backup and restore model is not selected.
- Production Agent Bridge, model runtime and always-on worker are not verified.
- Distributed locking, multi-worker fairness, dead-letter handling and long-run recovery need tests.
- Zero monetary cost and 24/7 execution cannot both be promised without a proven runtime and capacity budget.

## 9. T-2 child-work ledger

Only meaningful, bounded units are assigned. Remaining slots are intentionally unassigned.

| Child ID | Outcome | Status | Evidence / limitation |
|---|---|---|---|
| `T-2/WU-001` | Refresh mandatory six-repository metadata and PR/status baseline | INSPECTED | Six metadata/commit/status snapshots recorded in Section 7 |
| `T-2/WU-002` | Map existing OS-AI trigger architecture and implementation gaps | INSPECTED | Public docs/source paths listed in Section 3; tests not run |
| `T-2/WU-003` | Define Actions-free target architecture and registry requirements | PR-READY | This document, Sections 4–5 |
| `T-2/WU-004` | Define million-scale capacity/reliability acceptance plan | PLANNED | Section 6; no benchmark executed |
| `T-2/WU-005` | Record 1M vs 100K governance drift and preserve read-only boundary | BLOCKED FOR REMEDIATION | Conflict documented in Section 8; OS-AI edit not authorized |
| `T-2/WU-006`–`T-2/WU-100` | No distinct bounded outcome assigned yet | UNASSIGNED | No filler tasks created |

## 10. T-2 acceptance and next gate

T-2 architecture documentation is ready for Owner review when the PR diff, changed file and evidence table have been read back. This does **not** mean the Trigger Engine is implemented or million-scale capacity is proven.

Before implementation:
1. Owner reviews and merges this TheRules PR.
2. Owner explicitly authorizes any implementation work in the repository that owns the runtime. Under the current contract, OS-AI remains read-only and its code changes are blocked.
3. Reconcile the 1M/100K documentation drift through the authorized path.
4. Select a storage/queue design only after synthetic capacity and recovery benchmarks.
5. Prove one bounded end-to-end task before increasing concurrency or batch volume.

**Current T-2 result:** architecture and capacity plan documented; implementation **NOT STARTED**; capacity **NOT TESTED**; automatic ChatGPT wake-up **NOT VERIFIED**; Owner review **WAITING FOR OWNER**.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
