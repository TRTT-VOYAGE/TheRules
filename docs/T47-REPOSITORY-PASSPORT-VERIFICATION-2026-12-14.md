

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T47 Repository Passport Reconciliation — Archive entries #224–#229

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `termux-tools` | 1480570244 | public | fork:termux/termux-tools | `master` | `5142f8da4e58ca7271b3b4cb8ce15f15c29ddf39` | GPL-3.0 | issues-off |
| `termux.github.io` | 1480569565 | public | fork:termux/termux.github.io | `master` | `f8d8791c10945c56ebb85775d70c3e504e9747f1` | NOASSERTION | issues-off |
| `text-to-diagram-site` | 1483247703 | public | fork:knsv/text-to-diagram-site | `master` | `13a7f0a57fb971b85976f49973ec8ab9742cea9a` | GPL-3.0 | issues-off |
| `TheRules` | 1487013965 | public | independent | `main` | `cb31d56326300e0d80872a46706bc6afb3e61c1c` | NOASSERTION | issues-on |
| `three.js` | 1475129129 | public | fork:mrdoob/three.js | `dev` | `964dce8ad33612b0f3b700da0d12b46420508301` | MIT | issues-off |
| `transformers` | 1475131379 | public | fork:huggingface/transformers | `main` | `e5bbd1d6fe33295fa200d34dabfbc20579d249cf` | Apache-2.0 | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T47 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
