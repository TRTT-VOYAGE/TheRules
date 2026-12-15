

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T42 Repository Passport Reconciliation — Archive entries #194–#199

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `ScrewFast` | 1478546008 | public | fork:mearashadowfax/ScrewFast | `main` | `b3dd1278324462910e2646234ccd9ce3cdac4cb7` | MIT | issues-off |
| `security-audit-skill` | 1473793668 | public | fork:cloudflare/security-audit-skill | `main` | `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8` | MIT | issues-off |
| `sentiment-classifier-service` | 1475062189 | public | fork:jwasham/sentiment-classifier-service | `master` | `580e5bb0a27914105e0ef84db8d2fe3b28594334` | NOASSERTION | issues-off |
| `sherlock` | 1473800364 | public | fork:sherlock-project/sherlock | `master` | `c588d7c8b476df9f9c84912a05d1430fb8cdcdae` | MIT | issues-off |
| `simple-java-maven-app` | 1475132555 | public | fork:jenkins-docs/simple-java-maven-app | `master` | `d8c45db560796d68a6f4a0906c0b0fcfd81ab75e` | MIT | issues-off |
| `skills` | 1473794677 | public | fork:anthropics/skills | `main` | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | NOASSERTION | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T42 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
