# GUP + Six Public Operating Hubs + Spider Web — Master Program Authorization

**Authorization ID:** `TRTT-GUP-SPIDER-WEB-MASTER-001`  
**Owner / final authority:** ABU TAHER — TRTT-VOYAGE  
**AI Engineering Partner:** DIAMOND KING  
**Policy repository:** `TRTT-VOYAGE/TheRules` (repository ID `1487013965`)  
**Status:** PROPOSED — becomes active when ABU TAHER merges this PR  
**Prepared:** 2026-12-18  
**Program sequence:** GUP Control Plane → Six Public Operating Hubs → Spider Web / GPU-style Integration Test  
**Program expiry:** 2027-01-18T23:59:59Z

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![GUP master program authorization and security boundary preview](../../assets/brand/security-boundary-map.svg)

## 1. Owner decision requested

Authorize one finite, integrated engineering program across the repositories and workstreams explicitly named in this document:

1. Build and validate the GUP Control Plane in Discovery Hub.
2. Connect six already-selected public operating hubs through documented, testable contracts.
3. Integrate the Spider Web registry graph and run deterministic, synthetic GPU-style scheduling, dependency, concurrency and recovery tests.

This authorization is intended to remove repeated permission requests for ordinary engineering preparation **inside this exact program scope**. Once this PR is merged, DIAMOND KING may inspect the named public repositories, prepare scoped feature branches, create commits, run permitted checks, and open the required repository-specific PRs without asking for another permission to perform those same preparation steps.

This is not blanket authority over all TRTT-VOYAGE repositories, all future projects, all PRs, or all GitHub actions. It does not authorize the assistant to approve or merge any PR. ABU TAHER reviews and merges every PR.

## 2. Verified program baseline

| Item | Verified state |
|---|---|
| This policy repository | `TRTT-VOYAGE/TheRules`, public, repository ID `1487013965` |
| Prior GUP authorization | TheRules PR #237, merged at `58ff8764ffe3428789f0b756fc80cf16e6b43d91` |
| Discovery Hub | `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB`, public, repository ID `1491147427` |
| Discovery Hub Mother PR | #41, OPEN; only ABU TAHER may merge |
| Mother branch | `feat/gup-spider-web-mother-control-plane-20261218` |
| Mother branch head inspected | `85d60d4ca75d87a89fa1a96a1c27c84b165796de` |
| Public fleet snapshot | `config/public_repository_fleet.json`, observed 2026-12-18 |
| Fleet evidence | 89 public non-fork repository records; 9 pilot-selected candidates; roles not yet code-verified |
| GUP Core Contract pilot | Child PR #43 merged into the Discovery Hub Mother branch |
| GUP Control Panel grant | PR #237 merged; this master authorization supersedes its separate activation-confirmation step for the exact six Control Panel paths listed in that grant |

The public fleet snapshot verifies repository visibility, non-fork classification, default branch and archived flag as recorded on 2026-12-18. It does not prove implementation capability, live availability, deployment, runtime integration or ongoing maintenance. Re-read GitHub metadata before writing to any target.

## 3. Exact target repositories

### 3.1 GUP Control Plane — primary implementation repository

| Repository | ID | Base |
|---|---:|---|
| `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB` | `1491147427` | Child PRs target the current Mother branch in PR #41 |

The Discovery Hub Mother PR #41 remains the single integration line for Discovery Hub implementation. Every Discovery Hub implementation PR must be a Child PR linked to #41 and based on its current Mother branch. Do not create another Mother PR.

The six-path Control Panel scope previously proposed in PR #237 remains exact:
- `control_plane/gup_control_panel.py`
- `schemas/gup-control-panel.schema.json`
- `tests/test_gup_control_panel.py`
- `docs/GUP-CONTROL-PANEL.md`
- `dashboard/index.html`
- `.github/workflows/gup-control-panel.yml`

This master grant activates that exact scope after this PR is merged. Existing-file edits or additional paths must be justified in the same program and listed in the relevant Child PR diff; do not silently exceed the six-path Control Panel grant.

### 3.2 Six Public Operating Hubs

The six repositories below are selected from the existing nine `PILOT_SELECTED` records in the public fleet snapshot because their declared roles directly support agent operations, evidence, graph topology, project registry, compliance and integration contracts.

| Hub | Repository | Repository ID | Registry role |
|---|---|---:|---|
| 1 — Agent Operations | `TRTT-VOYAGE/TRTT-Spider-Agent-Engine` | `1492811942` | `AGENT_OPERATIONS_LEAD` |
| 2 — Evidence & GitHub Insights | `TRTT-VOYAGE/TRTT-Spider-GitHub-Insights` | `1492815704` | `GITHUB_EVIDENCE_ANALYST` |
| 3 — Graph Topology | `TRTT-VOYAGE/TRTT-Spider-Graph-Engine` | `1492814947` | `GRAPH_TOPOLOGY_LEAD` |
| 4 — Project Registry | `TRTT-VOYAGE/TRTT-Spider-Project-Directory` | `1492818842` | `PROJECT_REGISTRY_STEWARD` |
| 5 — Policy & Compliance | `TRTT-VOYAGE/TRTT-Spider-Repo-Standards` | `1492819695` | `POLICY_AND_COMPLIANCE_GATE` |
| 6 — Integration Contract | `TRTT-VOYAGE/TRTT-Spider-Web-Framework` | `1492813588` | `INTEGRATION_CONTRACT_STEWARD` |

These are six **selected targets**, not six verified live services. Their current implementation and runtime states remain `NOT CODE-VERIFIED` / `NOT TESTED` until inspected.

The other three pilot-selected repositories — `TRTT-Spider-API-Directory`, `TRTT-Spider-DOM-Parser` and `TRTT-Spider-SEO-Portal` — are outside this authorization. Do not modify them under this grant.

## 4. Authorized work — one connected program

### Phase A — GUP Control Plane

Build one coherent, local, deterministic, fail-closed control plane that:
- Reuses the existing public repository fleet registry and validator.
- Reuses the merged Core Contract and existing GUP planner interfaces.
- Validates public repository identity, allowlist membership and evidence metadata.
- Validates dependency graph edges, provenance pointers, duplicates and cycles.
- Compiles bounded, deterministic `PLAN_ONLY` work plans.
- Represents MT-00…MT-19 as logical partitions only.
- Provides an integrated, local read-only dashboard, audit view and recovery guidance.
- Reports exact PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / WAITING FOR OWNER states.

### Phase B — Six hub contracts and integration

For each of the six named hubs:
- Inspect the repository, its current default branch, README, TheRules instructions, existing open PRs, workflows, licenses and current code before writing.
- Define its role-specific input/output contract, schemas, validation rules, evidence requirements and dependency boundary.
- Reuse existing code; do not create duplicate engines or competing registries.
- Prepare only the smallest coherent repository-specific change needed to connect that hub to GUP / Spider Web.
- Add synthetic fixtures and automated tests for success, failure, privacy, malformed inputs and deterministic behavior.
- Keep one repository and one focused task per PR.

### Phase C — Spider Web / GPU-style integration test

Build and test the connected graph and scheduler model using:
- Public, allowlisted repository metadata only.
- Deterministic graph fixtures and dependency-edge validation.
- Synthetic work records and synthetic load.
- Logical partition assignment and bounded concurrency simulations.
- Idempotency, duplicate detection, failure injection, recovery and replay tests.
- Exact commit, input, output and test evidence.

A passing software simulation is evidence of the tested software behavior only. It is not evidence of physical GPU acceleration, live worker capacity or production readiness.

## 5. Program-wide permissions granted after this PR merges

Within the exact repositories, phases, limits and expiry in this document, the assistant is authorized to:

1. Read public repository metadata, source, schemas, documentation, tests, workflow definitions, branches, PRs and CI evidence.
2. Create dedicated feature branches from the verified authorized base SHA.
3. Create and update scoped files on those feature branches.
4. Create commits and trees using normal non-force Git operations.
5. Open repository-specific implementation / Child PRs with this master authorization and, for Discovery Hub work, Mother PR #41 linked.
6. Run local deterministic tests, schema validation, static checks and repository CI that do not require secrets or privileged external services.
7. Read back committed files, inspect exact diffs and check exact-head workflow results.
8. Prepare corrections on the same feature branch only when the correction does not rewrite history; otherwise use a new scoped correction PR.
9. Continue through the defined phases in dependency order without requesting another permission for these same preparation and PR-creation actions.

### Commit and PR limits

- One focused commit is preferred; maximum three commits per PR.
- Never amend, force-push, rewrite history or delete branches.
- One task per PR and one repository per PR.
- No mass PR generation. Open only the PR required for the next validated work unit; keep the program status and dependency map current.
- Do not create duplicate PRs or branches.

## 6. Cross-repository operating rule

This authorization is the Owner-approved, finite exception to the current Discovery Hub Mother PR #41 statement that cross-repository writes remain blocked until TheRules is updated and merged.

The exception applies only to the six repositories in Section 3.2 and the primary Discovery Hub in Section 3.1, for the program in Section 4, until the expiry in Section 2.

Each target repository still receives its own focused PR. No single PR may combine changes from multiple repositories. Repository-specific governance, licensing, security, branch protection and required checks remain in force.

If a target repository's current rules prohibit the proposed action, stop that action and report the exact blocker. This document does not override GitHub rulesets, branch protection, required reviews or platform permission checks.

## 7. Merge, approval and deployment boundaries

- ABU TAHER personally reviews and merges every PR.
- DIAMOND KING must not approve, merge, squash, rebase-merge or click/invoke any merge operation.
- Approval of this master authorization permits scoped implementation and PR preparation; it is not approval of any implementation diff.
- No direct write to `main` or any default branch.
- No automatic approval, auto-merge, branch deletion, force-push or history rewrite.
- No release, publication, hosting, deployment, production activation or external service enablement.
- The Mother PR #41 is merged only by ABU TAHER.
- A merged Child PR is an integration event, not deployment or proof of a live service.

## 8. Network, privacy, security and licensing boundary

**GUP Control Plane and dashboard**
- Keep the control-plane planner and dashboard offline and deterministic.
- No remote API calls or network fetches from the GUP planner or browser dashboard.
- No credentials, tokens, private repository metadata, private inventory or sensitive personal data.

**Spider Web public discovery adapters**
- Public-only, read-only HTTP(S) GET may be implemented for explicitly allowlisted public resources where a hub's contract requires it.
- No authentication tokens, cookies, secrets, write methods, form submissions, crawling behind login, private/internal hosts, localhost, link-local addresses or SSRF paths.
- Apply bounded timeouts, response-size limits, rate limits, allowlist checks and safe content handling.
- No public data may be republished unless its license and redistribution rights permit it.
- Preserve upstream notices and licenses; do not copy source code merely because a repository is public.

**GitHub operations**
- GitHub writes are limited to the scoped feature-branch / commit / PR preparation operations in Section 5.
- No repository settings, rulesets, branch protection, GitHub App permissions, secrets, Actions variables, collaborators or organization administration changes.

## 9. GPU / runtime truth boundary

“GPU-style” means logical partitioning, parallel-work scheduling concepts and synthetic concurrency/load testing in software.

This grant does **not** authorize or claim:
- Physical GPU access, CUDA or driver installation.
- Provisioning or purchasing hardware/cloud compute.
- A live autonomous agent fleet or production scheduler.
- Live multi-worker execution or measured throughput.
- Production credentials, private datasets or real customer workloads.

Any future physical GPU benchmark or production runtime requires a separate environment-specific authorization, safety review and measured evidence. Do not describe a simulation as a GPU hardware test.

## 10. Required delivery evidence

Every PR must include:
- Exact repository, repository ID, base branch and feature branch.
- Parent authorization ID and, where applicable, Mother PR #41.
- Exact base/head SHA and changed-path list.
- Dependency map and role-specific hub contract.
- Tests and workflows actually run, with exact results.
- Checks not run and known limitations.
- Security, privacy, licensing and network-boundary review.
- Read-back and diff inspection result.
- Recovery / rollback approach that preserves history.
- The precise Owner action required.

Use only evidence-backed labels: `PASS`, `FAIL`, `NOT TESTED`, `NOT VERIFIED`, `BLOCKED`, `TODO`, `WAITING FOR OWNER`.

## 11. Activation, expiry and revocation

This authorization becomes active automatically when ABU TAHER merges this PR. No second activation message or repeated permission request is required for work inside the exact scope.

It expires at `2027-01-18T23:59:59Z`, or earlier if ABU TAHER revokes it, the target repository becomes private/archived, the registry evidence is invalidated, a target's governance blocks the action, or the scope materially changes.

Before the first write to each repository, re-read its live GitHub identity, visibility, default branch, rules and current head. If the repository ID differs from Section 3, it is not the same target and is BLOCKED.

Any new repository, seventh hub, additional integration, privileged action, deployment, physical GPU test or change to the permission boundary requires a new Owner-reviewed authorization.

## 12. Definition of done

The program is ready for final Owner assessment only when:
- GUP Control Plane components are connected and pass exact-head tests.
- All six named hubs have documented contracts and their authorized PRs are merged by the Owner.
- Spider Web graph integration passes deterministic and negative tests.
- GPU-style synthetic scheduling, concurrency and recovery tests have reproducible results.
- No private data, secrets, unauthorized code or unsupported runtime claims are present.
- The final evidence report maps every component to its repository, commit, PR and test result.

Until then, the overall system status remains `IN PROGRESS`, with each component reported separately. A diagram, merged governance PR, open implementation PR or logical partition count is not proof of a running system.

---

**ABU TAHER — OWNER / FINAL AUTHORITY**  
**DIAMOND KING — AUTHORIZED AI ENGINEERING PARTNER, WITHIN THIS GRANT ONLY**  
**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**  
**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
