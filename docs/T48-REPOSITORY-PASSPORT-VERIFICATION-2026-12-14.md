

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T48 Repository Passport Reconciliation — Archive entries #230–#235

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `TRTT-50-Projects` | 1487046460 | public | fork:bradtraversy/50projects50days | `master` | `c92b0bc3a87fc95d44b89552b7b6a2eeb36ca481` | MIT | issues-off |
| `TRTT-AI-Apps` | 1487025637 | public | fork:Shubhamsaboo/awesome-llm-apps | `main` | `6927eee5c8d460b17bf44c05915d15ca9bd94098` | Apache-2.0 | issues-off |
| `Trtt-frok-from-skill` | 1475144555 | public | fork:mattpocock/skills | `main` | `bbadaa631c37af594e5a05c9cefacd9956136b18` | MIT | issues-off |
| `TRTT-GSTACK` | 1483624052 | public | fork:garrytan/gstack | `main` | `2ea5d6d838a5084cc9188be6b123fbcd2cdea56f` | MIT | issues-off |
| `TRTT-LANGCHIAN` | 1475921272 | public | fork:langchain-ai/langchain | `master` | `392c1c847ccb7692653cc605d025059aacbe93b1` | MIT | issues-off |
| `TRTT-OS` | 1487037506 | public | fork:cfenollosa/os-tutorial | `master` | `8002382ee56f876119f77217220b8a5034e9bac1` | BSD-3-Clause | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T48 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
