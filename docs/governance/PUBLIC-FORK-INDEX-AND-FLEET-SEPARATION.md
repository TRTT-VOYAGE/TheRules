# Public Fork Index and Spider Web Fleet Separation

**Policy ID:** `TRTT-GOV-PUBLIC-FORK-INDEX-001`  
**Owner / final authority:** ABU TAHER — TRTT-VOYAGE  
**Repository:** `TRTT-VOYAGE/TheRules`  
**Status:** PROPOSED — WAITING FOR OWNER REVIEW AND MERGE  
**Canonical public fork index:** [PR #34 — Public Fork Repository Name Index](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/pull/34)  
**Machine-readable index:** [`config/public_fork_repository_index.json`](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/blob/main/config/public_fork_repository_index.json)  
**Human-readable index:** [`docs/public-fork-repository-index.md`](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/blob/main/docs/public-fork-repository-index.md)

## Architecture preview

The diagram below shows the separation between the public fork-name index, the Spider Web public non-fork fleet, and opaque-only private inventory. Counts are the recorded PR #34 snapshot, not live totals or runtime evidence.

![Public fork index and Spider Web fleet separation](../../assets/architecture/public-fork-index-fleet-separation.svg)

## 1. Purpose

This policy keeps two different repository collections separate:

1. **Public fork index:** a durable inventory of public repositories identified by GitHub as forks.
2. **Spider Web operational fleet registry:** the deliberately scoped set of repositories selected for the Spider Web fleet.

A repository appearing in the fork index does not make it an operational Spider Web node, an active agent, a deployed service, or a technical dependency.

## 2. Canonical source of truth

The merged PR #34 in `TRTT-VOYAGE/GitHub-SEO-Spider-Web-` is the canonical public reference for the public fork-name inventory:

- `config/public_fork_repository_index.json` — machine-readable records.
- `docs/public-fork-repository-index.md` — human-readable inventory and classification notes.

Use these files as the persistent reference before recounting, naming, or classifying public forks. Do not rely on conversational recollection or an old copied list when the canonical index can be read.

The index is a metadata snapshot, not proof of repository activity, maintenance, quality, deployment, runtime integration, ownership of original code, or current availability. Refresh and verify it against GitHub before making a claim that requires current status.

## 3. Classification and counting rules

Use separate GitHub repository-search qualifiers:

| Classification | Required search qualifier | Meaning |
|---|---|---|
| Public forks | `user:TRTT-VOYAGE is:public fork:only` | Public repositories GitHub classifies as forks |
| Public non-forks | `user:TRTT-VOYAGE is:public fork:false` | Public repositories GitHub classifies as non-forks |
| Private forks | `user:TRTT-VOYAGE is:private fork:only` | Private repositories GitHub classifies as forks |
| Private non-forks | `user:TRTT-VOYAGE is:private fork:false` | Private repositories GitHub classifies as non-forks |

Do not substitute `is:fork` for these explicit `fork:only` and `fork:false` classifications in this inventory workflow. Do not infer a classification from a repository name, description, topic, or visual grouping.

When reporting a count:
- Record the exact query, visibility scope, retrieval date/time, pagination coverage, and result count.
- Retrieve every result page; do not treat a partial page as a complete inventory.
- Reconcile public forks and public non-forks as separate sets.
- Report discrepancies or incomplete pagination as `NOT VERIFIED`; do not silently estimate.
- Keep GitHub fork classification distinct from personal authorship. A non-fork classification alone does not prove who authored every line of code.

## 4. Snapshot recorded by the merged PR #34 index

The PR #34 index records the following snapshot:

| Classification | Recorded count |
|---|---:|
| Public forks | 263 |
| Public non-forks | 89 |
| Private non-forks | 15 |
| Private forks | 0 |
| Total non-forks | 104 |
| Total repositories represented | 367 |

The 104 non-fork total is the sum of 89 public and 15 private non-fork repositories. The Owner identifies these as their self-created repositories; the GitHub search qualifier verifies only the non-fork classification, not personal authorship.

These are snapshot values, not permanent live counts. A later report must refresh the source and state the retrieval time before presenting updated numbers.

## 5. Spider Web fleet separation

The public fork index and the Spider Web operational fleet registry MUST remain separate.

- Public fork names belong in the dedicated public fork index.
- Public forks MUST NOT be included in the non-fork operational fleet registry merely because they are visible under the account.
- The operational fleet registry must validate each included public repository against current GitHub metadata and the registry's explicit inclusion criteria.
- Private repository names, IDs, URLs, branch names, descriptions, code, and other identifying metadata MUST NOT be copied into a public index or public fleet artifact without separate explicit Owner authorization and a privacy review.
- If private non-fork repositories must be represented in a public-facing aggregate, use opaque placeholders only; do not expose identifiers or metadata that could reveal the private repository.
- Removing a repository from a registry or excluding it from a fleet is a metadata change only. It MUST NOT be described as deleting, archiving, transferring, disabling, or modifying the underlying GitHub repository unless that separate action actually occurred and was authorized.
- Registry membership is not proof of an active agent, running service, API connection, deployment, production readiness, or runtime integration.

The Spider Web registry's own repository documentation and validation tests remain authoritative for its implementation details. This policy defines the cross-repository governance boundary.

## 6. Change control and evidence

Any update to the canonical fork index or the fleet classification must:

1. Inspect the current default branch, existing open PRs, and canonical index before creating work.
2. Use a focused feature branch and one repository-specific PR when a repository change is authorized.
3. Preserve the complete public inventory, with pagination and duplicate checks.
4. Keep private repository details out of public artifacts.
5. Record the exact source queries, retrieval timestamp, counts, changed paths, commit SHA, and checks actually run.
6. Read back the committed files and verify that the index and its documentation agree.
7. Report missing tests, incomplete search coverage, or unavailable GitHub evidence as `NOT TESTED`, `NOT VERIFIED`, or `BLOCKED`, as appropriate.
8. Wait for Owner review and merge. A PR is a proposal; a merge is not deployment or runtime proof.

Do not create duplicate index files or duplicate PRs. Do not delete, archive, transfer, rename, or modify any listed repository as part of an index refresh.

## 7. Required status vocabulary

- `PASS` — the defined check ran and passed.
- `FAIL` — the defined check ran and failed.
- `NOT TESTED` — the check was not run.
- `NOT VERIFIED` — evidence is incomplete or was not read back.
- `BLOCKED` — a required source, permission, or dependency is missing.
- `WAITING FOR OWNER` — Owner review, decision, or merge is required.

**Governing principle: HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
