

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T43 Repository Passport Reconciliation — Archive entries #200–#205

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `SmartThingsPublic` | 1475075963 | public | fork:SmartThingsCommunity/SmartThingsPublic | `master` | `eb3cee1775bc55148813909aa9e891631de1e2e8` | NOASSERTION | issues-off |
| `solid_cable` | 1483213429 | public | fork:jonasporto/solid_cable | `main` | `ef3924d6854b159ca87efff9a0745e68be4d2ad3` | MIT | issues-off |
| `SoulPlayer` | 1481702491 | public | fork:rudra00434/SoulPlayer | `main` | `d24a90a380a6dedc97645586d236d6f6abb0e6fa` | MIT | issues-off |
| `spark` | 1475140460 | public | fork:apache/spark | `master` | `06cc08c0c02d52d1d2121be4a5b75db3a976524f` | Apache-2.0 | issues-off |
| `spring-boot` | 1475125145 | public | fork:spring-projects/spring-boot | `main` | `cbbda2b408609f0931e2a88573a3e8bcb0979e27` | Apache-2.0 | issues-off |
| `spring-framework` | 1475127808 | public | fork:spring-projects/spring-framework | `main` | `c6383ca4d9109d72cc38e0cba61375e6647f666e` | Apache-2.0 | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T43 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
