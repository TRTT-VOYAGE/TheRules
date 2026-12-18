# GUP Discovery Hub — Core Contract Pilot Authorization

**Grant ID:** `GUP-DH-CORE-001`  
**Policy basis:** TheRules Owner-Governed GitOps Pipeline; T-0 Fleet Write Authorization Activation Checklist  
**Owner:** ABU TAHER — TRTT-VOYAGE  
**Status:** PROPOSED — NOT ACTIVE UNTIL OWNER MERGES THIS PR AND CONFIRMS THE ACTIVATION CHECKS  
**Prepared:** 2026-12-18

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![GUP Spider Web control-plane architecture preview](../../assets/architecture/master-spider-web-gup-blueprint.svg)

*Context diagram: the wider GUP Spider Web architecture. This grant authorizes only the exact Core Contract pilot described below.*

## 1. Decision requested

Approve one narrowly scoped implementation pilot for the GUP Core Contract in the Discovery Hub. This is not a fleet-wide grant, not a standing authorization for future Child PRs, and not permission to modify other repositories.

The Owner has requested that the GUP Control Plane be built in dependency order, with the Owner personally merging this governance PR and all implementation PRs. This document turns that request into one reviewable, bounded pilot grant.

**This PR does not activate the grant merely by being opened.** The grant becomes eligible for use only after the Owner merges this PR, confirms the exact repository/connection access and branch/PR controls below, and the proposed Child PR still matches every pinned value.

## 2. Exact target and baseline

| Field | Pinned value |
|---|---|
| Repository | `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB` |
| Repository ID | `1491147427` |
| Visibility / fork / archived | Public / not a fork / not archived (read-back 2026-12-18) |
| Default branch | `main` |
| Observed default-branch SHA | `31b74107ed0c243e7ce861b1b3f5313402548657` |
| Parent Mother PR | [Discovery Hub PR #41](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/41) |
| Mother branch | `feat/gup-spider-web-mother-control-plane-20261218` |
| Mother head SHA observed | `566a817234641bed2f5f2d65b2bf75a3f930f331` |
| Proposed Child branch | `feat/gup-core-contract-pilot-20261218` |
| Child PR base | `feat/gup-spider-web-mother-control-plane-20261218` |
| Expected Child base SHA | `566a817234641bed2f5f2d65b2bf75a3f930f331` |

If the Mother branch head changes before the Child branch is created, this grant is stale. Stop, refresh the exact base SHA, and obtain a new Owner-approved grant; do not silently rebase or rewrite history.

## 3. Exact permitted actions

After activation, and only for this grant, the permitted actions are:

- `create_branch` — create the single feature branch named above from the pinned Mother branch SHA.
- `create_file` — create only the five exact new files listed below on that feature branch.
- `create_pull_request` — open one Child PR from that feature branch to the pinned Mother branch.

No other GitHub write action is authorized by this grant.

### Exact allowed file paths

1. `control_plane/gup_core_contract.py`
2. `schemas/gup-core-contract.schema.json`
3. `tests/test_gup_core_contract.py`
4. `docs/GUP-CORE-CONTRACT.md`
5. `.github/workflows/gup-core-contract.yml`

No wildcard paths, directory-wide write permission, existing-file replacement, deletion, or additional file is included. If an exact path already exists when the grant is activated, stop and request a revised grant rather than replacing it.

## 4. Child PR requirements

The single Child PR must:

- Contain one bounded Core Contract task and no unrelated work.
- Contain one commit only.
- Target the exact Mother branch above, never `main`.
- Include public-only, allowlist, verified-evidence and fail-closed validation.
- Reject side-effect / execution requests; remain deterministic and local.
- Include a JSON Schema, unit tests, documentation and a read-only CI workflow.
- Use no credentials, secrets, private repository identifiers, external network calls, GitHub API calls, branch/commit/PR creation logic, merge logic, dispatch, deployment or publication.
- Read back all five files and report exact test/check outcomes, including anything not tested.
- Link to this grant and PR #41.

If the implementation requires more paths, more commits, an existing-file update, a different base, a new branch, or any additional action, it is outside this grant and requires a separate Owner-reviewed authorization.

## 5. Explicitly prohibited

This grant does not authorize:

- Any write to `main` or another default branch.
- Any write to TheRules or any repository other than the exact Discovery Hub target.
- Any other Child PR, future module, batch, repository, branch or path.
- Updating or deleting existing files.
- Merge, self-approval, review submission, branch deletion, force-push, history rewrite, release, deployment, publication, workflow dispatch, repository settings, branch protection, secrets or GitHub App settings changes.
- Use of private inventory, private repository metadata, credentials or sensitive personal data.
- Claims that GUP is a live GPU, deployed worker fleet, autonomous GitHub operator or production scheduler.

**ABU TAHER personally reviews and merges the Child PR.** The assistant must not merge it, even if checks pass.

## 6. Activation checklist — Owner confirmation required

The Owner should confirm the following after merging this governance PR and before implementation begins:

- [ ] This exact grant and its five paths are approved.
- [ ] The active GitHub connection has access to this exact public repository and only the listed actions are used.
- [ ] The pinned Mother branch still exists and its head SHA is exactly `566a817234641bed2f5f2d65b2bf75a3f930f331`.
- [ ] The proposed feature branch does not already exist.
- [ ] The repository's PR workflow and Owner-only merge process are understood. The current `main` branch protection read-back was disabled; this PR does not change repository settings or claim technical enforcement of Owner-only merge.
- [ ] The grant has not expired or been revoked.

If any check fails or cannot be verified, the pilot remains BLOCKED. The assistant must report the specific failed check, not claim that permission is active.

## 7. Expiry and revocation

- Expiry: `2026-12-25T23:59:59Z`.
- One-time use: one feature branch, one Child PR, five exact new files.
- The grant is consumed when the Child PR is opened.
- The Owner may revoke the grant before the Child PR is opened.
- Any change to repository ID/name, base branch/SHA, feature branch, action, path, expiry or task scope invalidates this grant.

## 8. Evidence record

- Discovery Hub repository metadata and ID were read from GitHub on 2026-12-18.
- The Discovery Hub `main` branch SHA and its unprotected status were read from GitHub on 2026-12-18.
- Mother PR #41 was read as OPEN, not merged, with the pinned head SHA above.
- TheRules PR #194 (fleet authorization activation procedure) and PR #207 (Owner-delegated merge authority) are merged. Their merge does not by itself activate this exact repository/path grant.
- No live GitHub App installation-selection evidence or branch-protection enforcement evidence is asserted by this document.

## 9. Owner decision

**Requested:** Review and merge this PR if the exact one-time pilot grant is acceptable. Then complete the activation checklist. Only after those steps may the assistant prepare the one specified Child PR.

**Not requested:** merging PR #41, changing repository settings, activating the wider fleet, or authorizing any later GUP module.

---

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**  
**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**
