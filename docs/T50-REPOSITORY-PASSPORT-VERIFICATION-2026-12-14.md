

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T50 Repository Passport Reconciliation — Archive entries #242–#247

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-` | 1474749756 | public | independent | `main` | `a513d90de2b209cdfdccf1c3e0cd430d6b8a424b` | NOASSERTION | issues-on |
| `TRTT-Voyage-Publishing-Website` | 1397728099 | public | independent | `main` | `3f7cefbdbe77c01332496dc40cbfdeb42ece4637` | NOASSERTION | issues-on |
| `tutorials` | 1475092335 | public | fork:eugenp/tutorials | `master` | `f0a1eeb7bf4b389d073df45dc4ba2d390fcd016a` | MIT | issues-off |
| `undici` | 1473804684 | public | fork:nodejs/undici | `main` | `245306dc31b22316600bc963120f34714ebcdd0a` | MIT | issues-off |
| `varar` | 1483229395 | public | fork:varar-dev/varar | `main` | `235a31ae8819eda71455db00df494ece53487d69` | MIT | issues-off |
| `vscode` | 1475123719 | public | fork:microsoft/vscode | `main` | `aa8b6108589ac94b357e919d633f885c0fb12375` | MIT | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T50 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
