# GUP-DH-CORE-001 — Single-Commit Git Data API Amendment

**Status:** PROPOSED — NOT ACTIVE UNTIL OWNER MERGES THIS PR  
**Owner:** ABU TAHER — TRTT-VOYAGE  
**Parent grant:** [TheRules PR #235](https://github.com/TRTT-VOYAGE/TheRules/pull/235) (merged)  
**Implementation target:** [Discovery Hub Mother PR #41](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/41)

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![GUP Spider Web control-plane architecture](../../assets/architecture/master-spider-web-gup-blueprint.svg)

## Purpose

Amend only the GitHub write-method list for the one-time Core Contract pilot. The parent grant requires five exact new files in one commit, but its original `create_file` action would create one commit per file. This amendment authorizes the Git Data API sequence needed to satisfy the existing one-commit limit without changing the file scope.

## Pinned scope — unchanged

- Repository: `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB` (ID `1491147427`)
- Mother PR: #41
- Mother branch: `feat/gup-spider-web-mother-control-plane-20261218`
- Required base SHA: `566a817234641bed2f5f2d65b2bf75a3f930f331`
- Feature branch: `feat/gup-core-contract-pilot-20261218`
- Child PR base: the exact Mother branch above
- Exact new paths only:
  1. `control_plane/gup_core_contract.py`
  2. `schemas/gup-core-contract.schema.json`
  3. `tests/test_gup_core_contract.py`
  4. `docs/GUP-CORE-CONTRACT.md`
  5. `.github/workflows/gup-core-contract.yml`

No existing file may be updated, replaced or deleted.

## Additional permitted GitHub actions

If and only if this amendment is merged by the Owner and all parent-grant activation checks are confirmed, the following actions are added for this one Child PR only:

1. `create_tree` — create one tree based on the pinned Mother SHA, containing exactly the five new file entries and no other paths.
2. `create_commit` — create exactly one commit whose sole parent is the pinned Mother SHA and whose tree is the tree above.
3. `update_ref` — move the already-authorized feature branch from the pinned base SHA to that single commit, with a non-force update and expected-SHA lease.
4. `create_pull_request` — open exactly one Child PR targeting the pinned Mother branch.

The original `create_branch` permission remains unchanged. The original `create_file` permission is replaced by the single-tree/single-commit sequence above for this pilot only.

## Unchanged controls

- Exactly one feature branch, one commit, one Child PR, and five exact new files.
- Owner personally reviews and merges the Child PR. Assistant must never merge.
- No main-branch write, merge, self-approval, review submission, force update, history rewrite, branch deletion, workflow dispatch, deployment, release, publication, settings change, secrets access, private inventory, or cross-repository write.
- No network calls, GitHub API calls, credentials or autonomous GitHub execution inside the GUP implementation.
- GUP remains deterministic, public-only, fail-closed and PLAN_ONLY.
- Any changed repository, base SHA, branch, path, task, action or expiry invalidates this authorization.

## Activation

This amendment is **not active** until ABU TAHER merges this PR. After merge, the assistant must re-check the parent grant, Mother branch SHA, branch non-existence, exact file non-existence, repository access and expiry. If any check fails, stop and report it. No permission is inferred for later modules or other repositories.

**Expiry:** `2026-12-25T23:59:59Z` (same as parent grant).

---

**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**
