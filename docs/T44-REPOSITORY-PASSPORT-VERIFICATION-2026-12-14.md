

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T44 Repository Passport Reconciliation — Archive entries #206–#211

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `spring-petclinic` | 1475136961 | public | fork:spring-projects/spring-petclinic | `main` | `3aae6ccdd35535054dc972439a461243d41655e2` | Apache-2.0 | issues-off |
| `stable-diffusion-webui` | 1475138251 | public | fork:AUTOMATIC1111/stable-diffusion-webui | `master` | `82a973c04367123ae98bd9abdf80d9eda9b910e2` | AGPL-3.0 | issues-off |
| `startbootstrap-agency` | 1478548893 | public | fork:StartBootstrap/startbootstrap-agency | `master` | `b2d5d5c6b1396bc5b0e8dd92c693b106cfb7cee1` | MIT | issues-off |
| `stimulus` | 1483233201 | public | fork:jonasporto/stimulus | `main` | `4145d2672562389ba06bc38138761edf86450899` | MIT | issues-off |
| `stitch-skills` | 1473788248 | public | fork:google-labs-code/stitch-skills | `main` | `75f4696f162000fb69fca6a31489b5b21d47a506` | Apache-2.0 | issues-off |
| `superpowers` | 1473784251 | public | fork:obra/superpowers | `main` | `22f0b463e7a5e579904dd6211a520321035526f7` | MIT | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T44 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
