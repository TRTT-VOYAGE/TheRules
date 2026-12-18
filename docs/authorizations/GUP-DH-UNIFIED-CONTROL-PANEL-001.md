# GUP Discovery Hub — Unified Control Panel Authorization

**Grant ID:** `GUP-DH-PANEL-001`  
**Owner:** ABU TAHER — TRTT-VOYAGE  
**Status:** PROPOSED — NOT ACTIVE UNTIL OWNER MERGES THIS PR AND CONFIRMS ACTIVATION  
**Prepared:** 2026-12-18  
**Target:** `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB` (repository ID `1491147427`)  
**Parent:** [Mother PR #41](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/41)

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![GUP control-panel authorization and security boundary preview](../../assets/brand/security-boundary-map.svg)

## 1. Decision requested

Authorize one integrated, bounded **GUP Unified Control Panel** Child PR. The requested outcome is one coherent panel and one connected local control-plane implementation—not a sequence of disconnected prototype PRs.

This grant is for a public-only, offline, deterministic, fail-closed **PLAN_ONLY** control panel. It is not a live GPU system, GPU driver, deployed worker fleet, autonomous GitHub operator, production scheduler, or authorization to execute repository writes.

The Owner merges this governance PR first. The grant remains inactive until the Owner completes the activation checks in Section 8.

## 2. Pinned target and baseline

| Field | Exact value |
|---|---|
| Repository | `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB` |
| Repository ID | `1491147427` |
| Visibility | Public |
| Parent Mother PR | #41 |
| Mother branch | `feat/gup-spider-web-mother-control-plane-20261218` |
| Mother head SHA observed after Child PR #43 merge | `85d60d4ca75d87a89fa1a96a1c27c84b165796de` |
| Proposed feature branch | `feat/gup-unified-control-panel-20261218` |
| Child PR base | `feat/gup-spider-web-mother-control-plane-20261218` |
| Expected Child base SHA | `85d60d4ca75d87a89fa1a96a1c27c84b165796de` |
| Expiry | `2027-01-18T23:59:59Z` |

If the Mother branch head changes, the grant is stale. Stop and obtain a fresh Owner-approved grant; do not silently rebase, amend, force-push or rewrite history.

## 3. One integrated deliverable

The single Child PR may implement and connect these components in one coherent control-panel surface:

1. **Public Repository Registry adapter** — reuse `config/public_repository_fleet.json` and `tools/validate_public_repository_fleet.py`; do not duplicate or expand the inventory.
2. **Core Contract gate** — reuse `control_plane/gup_core_contract.py`; preserve PUBLIC-only, allowlisted, fail-closed behavior.
3. **Evidence & Provenance checks** — validate supplied evidence metadata and, where source bytes are explicitly provided locally, independently calculate SHA-256 and compare it with the declared digest. Do not fetch URLs or claim source authenticity from a digest alone.
4. **Dependency Graph validation** — validate public endpoints, declared relationship labels, evidence-pointer shape, duplicate edges and cycles. Discovery/navigation links must never be silently upgraded to runtime/API/data/deployment dependencies.
5. **Deterministic Plan Compiler** — reuse and extend `control_plane/gup.py` without breaking its existing interface; produce a stable PLAN_ONLY manifest.
6. **MT partition planner** — present MT-00…MT-19 as logical planning partitions only; never describe them as physical GPUs, active workers or measured parallel capacity.
7. **Evidence, audit and recovery view** — show exact input/base/head identifiers, validation decisions, check states, blocked reasons and recovery guidance without rewriting history.
8. **Unified read-only dashboard** — one cohesive, responsive local HTML/JavaScript interface for the above components, with clear PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / WAITING FOR OWNER states.

All components must be connected through one documented local data contract and one panel. No remote API calls, network fetches, external telemetry, credentials, private inventory or side-effect execution.

## 4. Exact permitted new paths

Only these six new paths may be created:

1. `control_plane/gup_control_panel.py`
2. `schemas/gup-control-panel.schema.json`
3. `tests/test_gup_control_panel.py`
4. `docs/GUP-CONTROL-PANEL.md`
5. `dashboard/index.html`
6. `.github/workflows/gup-control-panel.yml`

No existing file may be updated, replaced or deleted under this grant. Existing registry, validator, Core Contract and GUP planner are read-only dependencies. If implementation requires an existing-file change or any seventh path, stop and request a revised grant.

## 5. Permitted GitHub write sequence

After activation, the only permitted GitHub writes are:

1. `create_branch` — create the single exact feature branch from the pinned Mother SHA.
2. `create_blob` — create blobs for the six exact new paths.
3. `create_tree` — create one tree based on the pinned Mother SHA containing exactly those six new paths.
4. `create_commit` — create exactly one commit with the pinned Mother SHA as its sole parent.
5. `update_ref` — non-force update of the already-created feature branch, requiring the expected pinned SHA.
6. `create_pull_request` — open exactly one Child PR to the pinned Mother branch.

One commit, one branch, one Child PR. No other write method is authorized.

## 6. Required engineering and safety conditions

- Keep all computation deterministic and offline.
- Reject PRIVATE, INTERNAL, UNKNOWN, non-allowlisted, malformed, duplicate or unverified inputs.
- Fail closed: a failed component must suppress any overall READY state and all partial accepted outputs where applicable.
- Treat evidence digests as integrity checks, not proof of authorship, repository visibility, provenance or truth unless independently established.
- Preserve the existing GUP planner interface and existing Core Contract behavior.
- Add synthetic unit tests for success, failure, malformed inputs, privacy boundaries, digest mismatch, duplicate graph edges, cycles, deterministic output and partition limits.
- Dashboard is a local read-only visualization; it must not make network requests, call GitHub, store credentials, mutate repositories or dispatch workflows.
- Workflow runs tests and schema checks only; it must not publish, deploy, dispatch or write to other repositories.
- Include documentation, dependency map, threat boundaries, failure/recovery behavior and exact evidence.
- Read back all six files and inspect the exact diff before opening the Child PR.
- Do not claim live GPU, runtime, production, autonomous or cross-repository capabilities.

## 7. Explicit exclusions

This grant does not authorize:

- Any physical GPU provisioning, GPU driver, CUDA, worker fleet, live scheduler or production runtime.
- GitHub API calls from the GUP implementation or dashboard.
- Branch/commit/PR creation by GUP, workflow dispatch, cross-repository writes, auto-approval or auto-merge.
- Writes to `main`, existing-file updates, deletion, force-push, amend, history rewrite or branch deletion.
- Deployment, release, publication, hosting, secrets, tokens, private repository metadata or personal data.
- Repository settings, rulesets, branch protection, GitHub App permissions or external integrations.
- Any additional repository, branch, PR, path, batch or later module.

ABU TAHER personally reviews and merges the Child PR. The assistant must not merge it.

## 8. Activation checklist — Owner confirmation required

After merging this governance PR, the Owner must confirm:

- [ ] This exact integrated panel scope and six paths are approved.
- [ ] The target repository identity and public visibility are re-read.
- [ ] Mother PR #41 remains open and the Mother branch head is exactly the pinned SHA.
- [ ] The proposed feature branch does not already exist.
- [ ] All six exact paths remain absent on the pinned Mother head.
- [ ] The active GitHub connection can perform only the listed Git Data sequence and open the one Child PR.
- [ ] Owner review/merge remains mandatory; no deployment or runtime permission is inferred.
- [ ] The grant has not expired or been revoked.

If any check fails or cannot be verified, the grant remains BLOCKED. Any change to repository, branch, SHA, path, action, task scope or expiry invalidates this authorization.

## 9. Definition of done

One integrated Child PR is ready for Owner review only when all six exact new files exist in one commit, the panel and local components are connected, tests and schema checks pass on the exact head, the existing registry/Core Contract/planner are reused without unauthorized edits, and limitations are accurately documented.

The result remains a **local PLAN_ONLY control panel**. A separate future authorization and real infrastructure would be required for any live runtime.

---

**ABU TAHER — OWNER REVIEW AND MERGE REQUIRED**  
**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**  
**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
