

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T46 Repository Passport Reconciliation — Archive entries #218–#223

**Date:** 2026-12-14
**Scope:** Read-only GitHub repository metadata and default-branch ref reconciliation against canonical Archive blob `d2e2dea8d11ecae47997fbdd70e1a6853d17e2d1`. No target repository was modified.

| Repository | GitHub ID / result | Visibility | Fork/upstream | Default branch | HEAD SHA / result | Licence metadata | Issues |
|---|---:|---|---|---|---|---|---|
| `tauri` | 1483209972 | public | fork:jonasporto/tauri | `dev` | `056b3988c32a6261caaa36203285fc2e85da6c10` | Apache-2.0 | issues-off |
| `tenancy` | 1481032442 | public | fork:archtechx/tenancy | `master` | `6b9721ce581c8723fff513e7f440dd29012f834c` | MIT | issues-off |
| `tensorflow` | 1475081095 | public | fork:tensorflow/tensorflow | `master` | `390df4d006726df21d480a2a5e1e1a752a38c2ad` | Apache-2.0 | issues-off |
| `termux-app` | 1480567705 | public | fork:termux/termux-app | `master` | `8629e632fcb95da272221be327db653fb24befe9` | NOASSERTION | issues-off |
| `termux-boot` | 1480566869 | public | fork:termux/termux-boot | `master` | `a8493bd6ba016bc370af34aa65fcbe065cc00ced` | NOASSERTION | issues-off |
| `termux-packages` | 1480568847 | public | fork:termux/termux-packages | `master` | `c5182db426c07f3c24cee70dd8084c8baa6e8d97` | NOASSERTION | issues-off |

## Evidence and limits
- **PASS:** 59/60 repository objects returned sufficient identity metadata; 58 default-branch refs returned HEAD SHAs. The two exceptions are recorded explicitly: the private vault's metadata was not returned to this session, and the private backup-five repository is empty (Git ref API returned HTTP 409).
- **ISSUE CONFIGURATION:** `issues-off` means GitHub issue tracking is disabled; it does not prove no historical or external issues. `issues-on` means enabled; open issue counts were not queried in this batch.
- **NOT TESTED:** open pull-request counts, combined CI/status checks, source trees, file-level licence notices, dependency provenance, security, tests, builds, runtime and deployment.
- Licence values are GitHub repository metadata only. `NOASSERTION`, absent metadata, or inaccessible private metadata is not a licence grant or legal clearance.
- Private repositories were not opened beyond metadata; no private content, code, assets, secrets or customer data were inspected or copied.

**T46 STATUS: METADATA PASS WITH EXCEPTIONS (59/60 IDENTITY; 58/60 HEAD REFS); OPEN PR / ISSUE COUNTS NOT TESTED; CI NOT TESTED; SOURCE / SECURITY / BUILD NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
