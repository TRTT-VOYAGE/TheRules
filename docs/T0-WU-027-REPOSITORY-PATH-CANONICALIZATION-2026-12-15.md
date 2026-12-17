

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-027 — Repository and Path Scope Canonicalization

**Observed:** 2026-12-15
**Repository:** `TRTT-VOYAGE/TheRules`
**Branch:** `trigger/t0-master-consolidation-2026-12-14`
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Outcome

Added canonical GitHub repository identity handling to the existing offline reference validator.

- Repository identities must use exactly `owner/repository`, with valid non-empty components and no whitespace, backslashes, traversal-like components or extra separators.
- Owner and repository identity are case-folded for comparison, so `TRTT-VOYAGE/TheRules` and `trtt-voyage/therules` resolve to the same canonical identity.
- Repository admission compares canonical identities rather than raw case-sensitive strings.
- Path traversal and separator rejection remain in place. Path spelling/case is preserved because Git repository paths are case-sensitive; path case is not silently rewritten.

## Evidence

- Changed source: [`scripts/verify_t0_batch_prerequisites.py`](../scripts/verify_t0_batch_prerequisites.py)
- Commit: [`c55cd406895b4b6de67147461a2b9de345c43c62`](https://github.com/TRTT-VOYAGE/TheRules/commit/c55cd406895b4b6de67147461a2b9de345c43c62)
- Workflow: [Repository Quality #49557971725](https://github.com/TRTT-VOYAGE/TheRules/actions/runs/49557971725) — **SUCCESS**
- The workflow's “Verify governance, portal and all Python test suites” step completed successfully.
- Changed file was fetched back from the PR branch after commit; read-back matched the submitted content.

## Acceptance

| Case | Result |
|---|---|
| Canonical owner/repository identity | PASS |
| Case-insensitive repository identity | PASS |
| Missing owner/repository component | PASS — rejected |
| Extra separator, whitespace, backslash, traversal-like identity | PASS — rejected |
| Case-insensitive repository admission | PASS |
| Unlisted repository identity | PASS — rejected |
| Existing path traversal/separator checks | PASS |
| Git path case preservation | PASS — intentional |

**Limit:** This is an offline reference validator, not enforcement of GitHub permissions or a production repository controller.

**T-0/WU-027 status: TESTED.**
