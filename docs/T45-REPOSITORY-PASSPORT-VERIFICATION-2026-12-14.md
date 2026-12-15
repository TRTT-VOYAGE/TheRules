

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T45 Repository Passport Reconciliation — Archive entries #212–#217

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `swot` | 1475128574 | public | fork:leereilly/swot | `master` | `ae78ccc3e799430160debd215095af2f2e2878de` | MIT | issues-off |
| `system-design-primer` | 1475085554 | public | fork:donnemartin/system-design-primer | `master` | `ae9bbd7b02d90b9866215de185217d33f39ab733` | NOASSERTION | issues-off |
| `system-prompts-and-models-of-ai-tools` | 1475131845 | public | fork:x1xhlol/system-prompts-and-models-of-ai-tools | `main` | `162db92f54d717d8ebd12292e155aeef32bb4b3c` | GPL-3.0 | issues-off |
| `t3code` | 1473794433 | public | fork:pingdotgg/t3code | `main` | `9f96e0d9cb52e5c0e1f408c43d81e7a35a80c15f8` | MIT | issues-off |
| `tailwind-nextjs-starter-blog` | 1478548001 | public | fork:timlrx/tailwind-nextjs-starter-blog | `main` | `b45bef66b40c63b6f57c15ee8cd090682238df4c` | MIT | issues-off |
| `tailwindcss` | 1478550371 | public | fork:tailwindlabs/tailwindcss | `main` | `f95406ebb8d9c53d377e0ebb5467c318704c93cf` | MIT | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T45 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
