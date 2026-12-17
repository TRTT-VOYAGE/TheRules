

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T41 Repository Passport Reconciliation — Archive entries #188–#193

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `register` | 1475130410 | public | fork:is-a-dev/register | `main` | `19e76486b1c7e7d219796c61e0041e056adfc3c4` | MIT | issues-off |
| `remark-mermaid-dataurl` | 1483257628 | public | fork:aloisklink/remark-mermaid-dataurl | `master` | `78d369cc35a5e2231ff84c94394a991e9e58fdf9` | MIT | issues-off |
| `RepData_PeerAssessment1` | 1475129726 | public | fork:rdpeng/RepData_PeerAssessment1 | `master` | `80edf39c3bb508fee88e3394542f967dd3fd3270` | NOASSERTION | issues-off |
| `roundhouse` | 1483235379 | public | fork:jonasporto/roundhouse | `main` | `0c4327e831a31552a3403b008549fce01d35c616` | Apache-2.0 | issues-off |
| `saas-starter` | 1478546538 | public | fork:nextjs/saas-starter | `main` | `6e33e58b1e553a41fe22e6b941a7229a002de361` | MIT | issues-off |
| `scikit-learn` | 1475145167 | public | fork:scikit-learn/scikit-learn | `main` | `8fb0da7eae574949345276f4923091945e34efc3` | BSD-3-Clause | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T41 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
