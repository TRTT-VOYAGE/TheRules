

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T49 Repository Passport Reconciliation — Archive entries #236–#241

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `TRTT-Python-100` | 1487214107 | public | independent | `main` | `ea7bd1c651a85f9aeec7b705815a6c7e55e64f7d` | NOASSERTION | issues-on |
| `TRTT-README` | 1487047639 | public | fork:othneildrew/Best-README-Template | `main` | `fc444eb7b04b2e4863f6080b1507a219e95103fa` | Unlicense | issues-off |
| `TRTT-VOYAGE-ALL-BACK-UP` | 1471725091 | private | independent | `main` | `b0a98645e13de6e6dd8296ea218bb05b8fb184ae` | NOASSERTION | issues-on |
| `TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-` | 1471727658 | public | independent | `main` | `b3c4b440dde74226a40feeda7d4c909600cd9d76` | NOASSERTION | issues-on |
| `TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT` | BLOCKED | private | not-returned | `NOT AVAILABLE` | `NOT AVAILABLE` | NOT AVAILABLE | NOT VERIFIED |
| `TRTT-VOYAGE-GIT-ALL-BACK-UP-FIVE` | 1478443083 | private | independent | `main` | `EMPTY REPOSITORY (HTTP 409)` | NOASSERTION | issues-on |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T49 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
