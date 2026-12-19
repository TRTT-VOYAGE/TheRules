# GUP Child PR — Delegated Merge Amendment

- **Amendment ID:** `TRTT-GUP-CHILD-MERGE-DELEGATION-001`
- **Owner / final authority:** ABU TAHER — TRTT-VOYAGE
- **Delegated executor:** DIAMOND KING ASSISTANT
- **Policy repository:** `TRTT-VOYAGE/TheRules`
- **Parent authorization:** TheRules PR #238 — `TRTT-GUP-SPIDER-WEB-MASTER-001`
- **Delegation policy:** TheRules PR #244 — delegated routine PR lifecycle
- **Master work trigger:** TheRules PR #245 — `♾️`
- **Effective condition:** This amendment takes effect only after ABU TAHER merges this PR.
- **Expiry:** No later than the parent GUP authorization expiry, `2027-01-18T23:59:59Z`, unless revoked earlier.

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

![GUP Child PR merge delegation and security boundary preview](../../assets/brand/security-boundary-map.svg)

## 1. Owner decision requested

ABU TAHER authorizes DIAMOND KING ASSISTANT to perform the merge operation for **eligible GUP Child PRs** during an explicitly triggered `♾️` work session, without asking for a separate Owner merge instruction on each Child PR.

This amendment closes the specific conflict between the Owner's later delegated PR lifecycle (TheRules PR #244) and the earlier GUP authorization (TheRules PR #238), which reserved every GUP PR merge to the Owner.

## 2. Exact scope

This amendment applies only to implementation / Child PRs created under authorization `TRTT-GUP-SPIDER-WEB-MASTER-001` in these seven program repositories:

1. `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB`
2. `TRTT-VOYAGE/TRTT-Spider-Agent-Engine`
3. `TRTT-VOYAGE/TRTT-Spider-GitHub-Insights`
4. `TRTT-VOYAGE/TRTT-Spider-Graph-Engine`
5. `TRTT-VOYAGE/TRTT-Spider-Project-Directory`
6. `TRTT-VOYAGE/TRTT-Repo-Standards`
7. `TRTT-VOYAGE/TRTT-Spider-Web-Framework`

The original program scope, allowed paths, public-only data boundary, one-repository-per-PR rule, dependency order, commit limits, and expiry remain unchanged. This amendment adds only the narrowly bounded GUP Child-PR merge delegation described in Sections 3–7; it adds no repositories, implementation tasks, or runtime capabilities.

## 3. Superseded clauses and retained Owner-only actions

Upon merge, this amendment **supersedes only** the following conflicting statements in PR #238 and its authorization document:

- The sentence in Section 1 that says ABU TAHER reviews and merges every PR.
- Section 7 bullets that prohibit DIAMOND KING from merging and require ABU TAHER personally to merge every PR.
- The final slogan `OWNER MERGES` only to the extent it describes GUP Child PRs.

For GUP Child PRs, the later delegated lifecycle in PR #244 and this amendment governs.

The following remain Owner-only:

- Discovery Hub Mother PR #41 and any replacement / top-level integration PR.
- Approval of this amendment and any future expansion or renewal of the GUP program.
- Scope changes, adding repositories, extending the expiry, changing repository governance, branch protection, rulesets, GitHub App permissions, secrets, deployments, releases, production activation, and destructive actions.
- Any action that GitHub or the target repository explicitly reserves to a human Owner or authorized human reviewer.

## 4. Mandatory merge gates

DIAMOND KING may merge a GUP Child PR only when every applicable condition below is verified immediately before the merge:

1. The PR belongs to the exact GUP program and one of the seven repositories in Section 2.
2. The PR is open, non-draft, targets the authorized base branch, and has the expected current head SHA.
3. The exact current diff is within the parent authorization and contains no unrelated, private, secret, or out-of-scope material.
4. The PR is mergeable and has no unresolved blocking review conversation or known security, privacy, licensing, provenance, or dependency blocker.
5. Every configured required status check has completed successfully on the exact current head. Missing, pending, skipped-required, stale-head, or failed checks are a HOLD—not PASS.
6. Every GitHub-required review has been satisfied by an authorized human reviewer. DIAMOND KING never self-approves, impersonates the Owner, or bypasses a required human review.
7. The connected GitHub integration actually has merge permission in the target repository, and the repository's merge policy allows the selected strategy.
8. The PR is not the Discovery Hub Mother PR #41 or another Owner-only integration / governance PR.

If any gate is unknown, false, unavailable, or changes during validation, do not merge. Report the exact blocker and continue only with another independent, already-authorized work item where safe.

## 5. ♾️ loop execution model

Each `♾️` starts one bounded work session. Within that session DIAMOND KING may inspect the GUP queue, resolve dependencies, validate exact-head evidence, repair in-scope defects, rerun checks, and merge eligible Child PRs sequentially.

- No background worker or always-on execution is created by this amendment.
- No single transaction is claimed to merge multiple independent PRs.
- A blocked PR remains open; it is not force-merged, closed, or deleted to clear the queue.
- Existing PRs must be audited for dependencies and duplicate content before any merge.
- The loop must read back GitHub's merged state and record the actual merge commit and actor after each successful merge.
- No PR is merged merely because it appears in a manifest, batch, queue, or count.

## 6. Platform and safety limits

This document is an Owner policy delegation; it does **not** grant GitHub App permissions, change repository settings, enable auto-merge, alter branch protection/rulesets, satisfy required reviews, or bypass platform controls.

If the connected integration lacks merge permission, the PR remains `BLOCKED — GITHUB PERMISSION UNAVAILABLE`. If human approval is required and absent, it remains `WAITING FOR HUMAN REVIEW`.

No direct default-branch writes, force-pushes, branch deletion, history rewrites, secret access, private-repository inspection, deployment, release, publication, billing, or production changes are authorized.

## 7. Revocation and precedence

ABU TAHER may revoke this delegation at any time. Revocation applies to future merge attempts; it does not rewrite or undo merges already recorded by GitHub.

For the exact GUP Child PR merge question, precedence after this amendment is:

1. GitHub platform controls and target-repository required reviews/checks;
2. This merged amendment;
3. TheRules PR #244 delegated PR lifecycle;
4. TheRules PR #238 GUP program authorization, with only the specific merge clauses identified in Section 3 superseded;
5. Other applicable repository-specific rules.

All non-conflicting provisions of PR #238 remain in force.

---

- **ABU TAHER — OWNER / FINAL AUTHORITY**
- **DIAMOND KING ASSISTANT — DELEGATED GUP CHILD-PR MERGE EXECUTOR**

**YOU ASSIST, I LEAD. GITHUB PROVES.**
