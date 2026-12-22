# Public Spider Web Registry Refresh

![Diamond King — Sovereign GitOps Command](../assets/brand/diamond-king-sovereign-gitops.svg)

**Canonical file:** `registry/public-spider-web-graph.json`
**Repository:** `TRTT-VOYAGE/TheRules`
**Owner:** Abu Taher

## Purpose

Generate a refreshed public repository metadata snapshot for the Spider Web directory. The refresh is scheduled weekly and can also be started manually from GitHub Actions.

## Data source and privacy boundary

- Uses GitHub's public user-repositories REST endpoint: `GET /users/TRTT-VOYAGE/repos?type=public`.
- Includes only records returned as public and owned by `TRTT-VOYAGE`.
- Excludes forks.
- Never queries the private repositories endpoint, and never records private repository identifiers, URLs, metadata or counts.
- Stores only public repository identity, canonical URL, default branch, archived status and existing reviewed classification metadata.
- New repositories remain unclassified until a human reviews their README/source. Metadata is not a code, security, dependency, runtime or deployment audit.

## Delivery and authority

The workflow creates or updates a dedicated automation branch and opens a pull request. It does not write to `main`, merge, deploy, delete branches, or modify other repositories. Abu Taher retains final authority over every change. A delegated merge is permitted only under the Owner's explicit authorization and only after the exact PR, head SHA, required checks and repository mergeability are verified; GitHub-enforced reviews and required checks remain hard blockers and are never bypassed.

The workflow uses the repository-scoped `GITHUB_TOKEN` with `contents: write` and `pull-requests: write` only in the refresh job. No personal access token or third-party secret is required. The token is not written to the registry or logs. GitHub repository settings must permit Actions to create pull requests; if that setting is disabled, the workflow may leave a proposal branch without opening a PR. Do not broaden that setting without Owner approval.

## Failure behavior

- API errors, malformed payloads, duplicate identifiers, empty discovery results or pagination ceiling are fatal.
- The generator refuses to publish a possibly truncated result.
- Previously reviewed category/hub labels are preserved for matching public repository IDs.
- Edges are retained only when both endpoint nodes still exist.
- An unchanged registry produces no commit or pull request update.

## Validation

Run offline tests:

```bash
node --check scripts/refresh-public-spider-web-registry.mjs
node --test scripts/test-public-spider-web-registry.mjs scripts/test-public-spider-web-workflow.mjs
```

The registry tests cover public-only filtering, fork exclusion, preservation of reviewed metadata, safe handling of new repositories, canonical URL validation, duplicate detection and fail-closed behavior. Workflow contract tests verify schedule/manual dispatch boundaries, validation-only behavior, least-privilege permissions, dedicated proposal branches, PR creation/update, and the absence of direct-main pushes, auto-merge commands or deletion operations.

## Status vocabulary

- **SOURCE PRESENT:** generator and workflow are committed in the feature branch.
- **PASS:** an observed workflow/test completed successfully.
- **NOT TESTED:** live scheduled GitHub Actions execution has not occurred.
- **WAITING FOR OWNER:** the PR has not been reviewed/merged.
- **NOT VERIFIED:** no claim of a refreshed live website until the merged registry is fetched by the published Pages site.
