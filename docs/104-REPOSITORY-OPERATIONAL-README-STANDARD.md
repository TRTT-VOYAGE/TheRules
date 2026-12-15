

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# 104-Repository Operational README Standard

**Status:** Operating standard proposal for repository-specific README preparation. It is not proof that every repository has been audited or updated.

## 1. Purpose
Give DR-DK SOVEREIGN AI OS and human maintainers a reliable, concise contract for understanding each repository, routing work safely, verifying changes and keeping public claims truthful.

## 2. Required README sections
Every active repository should contain the applicable parts of this contract:
1. **Identity & role** — canonical repository name, purpose, system role and Owner/maintainer where appropriate.
2. **Mission & scope** — what belongs here and what explicitly does not.
3. **Current capability status** — IMPLEMENTED, PARTIAL, PLANNED, NOT TESTED or BLOCKED, backed by evidence.
4. **Code Overview** — architecture, key directories, entrypoints, data boundaries and important modules.
5. **Inputs & outputs** — expected inputs, generated outputs, formats, ownership and data sensitivity.
6. **Setup & usage** — supported environment, exact install/run commands and configuration requirements, when applicable.
7. **Tests & quality gates** — exact checks, expected outcomes and known gaps.
8. **Dependencies & provenance** — upstream sources, third-party packages/services, dependency boundaries and attribution.
9. **GitOps workflow** — inspect, plan, feature branch, implement, test, diff/read-back, PR, Owner review/merge and post-merge verification.
10. **Headless content workflow** — only for repositories handling research, editorial content, media, SEO or publishing; keep draft, approval and publication states separate.
11. **Security & privacy** — secrets, personal data, access, retention and safe public disclosure.
12. **Owner approval boundaries** — merge, deploy, publish, paid services, production settings, secrets, migrations and destructive actions.
13. **Evidence & limitations** — commit/PR links, test results, verification dates and explicit NOT TESTED/NOT VERIFIED statements.

## 3. Shared GitOps contract
- Inspect current repository metadata, default branch, existing branches/PRs, workflows, tests and working tree before changing files.
- Create a focused feature branch; do not write directly to the default branch.
- Make the smallest coherent change and preserve source provenance.
- Run relevant tests and security/quality checks; do not invent results.
- Review the full diff and read back changed files before opening a PR.
- A PR is ready for Owner review; the assistant does not merge it.
- After Owner merge, verify the merged commit and resulting files.

## 4. Shared evidence vocabulary
- PASS: exact check ran and passed.
- FAIL: exact check ran and failed.
- NOT TESTED: check was not run.
- NOT VERIFIED: evidence is insufficient to confirm the claim.
- BLOCKED: a named permission, decision, credential or dependency prevents progress.
- PLANNED: described future work, not implemented.
A README statement, diagram, mock, branch or workflow file alone does not prove a live capability.

## 5. Headless content contract
For content repositories, use: source intake → research → fact verification → draft → media/provenance review → SEO/accessibility review → editorial review → explicit Owner approval → publishing handoff → platform read-back → measurement. PUBLISHED requires verified platform evidence. AI may prepare content but cannot self-approve or bypass Owner authorization.

## 6. Role-specific tailoring
- **AI-OS / orchestration:** inventory, policy routing, dependency mapping, tests, security gates, PR preparation and evidence; no implicit cross-repository write permission.
- **CRM / product:** product domain, data contracts, user workflows, privacy, integration status and runtime boundaries.
- **Publishing / editorial:** sources, content states, editorial checks, SEO, media provenance and publishing handoff.
- **Theme / presentation:** design tokens, templates, responsive/accessibility checks, widget/layout preservation and live-install boundary.
- **Registry / discovery:** verified metadata, canonical links, upstream relationships, privacy filtering and freshness.
- **Governance / policy:** authority, policies, approvals, security, privacy, provenance and change control.
- **Backup / archive / learning / third-party snapshot:** retention, restore/read-only boundaries, source attribution and actual intended use; do not label as active runtime without evidence.

## 7. Admission and scope gates for the 104-repository inventory
The GitHub repository search `user:TRTT-VOYAGE fork:false` returned 104 non-fork repositories in the 2026-12-14 snapshot: 89 public and 15 private; none were marked archived in the returned metadata. This is a dated search snapshot, not proof that every repository is active, maintained or eligible for changes. A direct README fetch audit of all 89 public repositories found 88 readable `README.md` files. The remaining public repository, `TRTT-VOYAGE/trtt-news-bot`, returned GitHub API 404 for `README.md` because the repository is empty. The 15 private repositories were not content-inspected. This verifies README presence/readability only, not README quality, project activity, security, runtime health or deployment. Before touching any repository, confirm current owner/access, visibility, default branch, fork/upstream state, active/paused/archive role, README presence, existing open work and whether the repository is eligible for changes. Private identifiers and contents must never be copied into public README files.

## 8. Completion record for each README PR
Each PR should state repository role, changed sections, why they apply, files changed, checks actually run, test status, limitations, privacy review and any Owner decision required. A repository counts as updated only after the PR exists; it counts as merged only after Owner merge and read-back verification.

## 9. Explicit non-goals
This standard does not perform license changes, duplicate cleanup, repository renames, mass creation, deployment, publication, secret changes, cross-repository automation or automatic merges. Those require separate scope and Owner authorization.

## 10. README visual system and Diamond preservation

The README is the repository's visual gateway, not an empty placeholder and not a substitute for the full documentation set. Apply the [Diamond-first README Visual System](TRTT-VOYAGE-DIAMOND-README-STANDARD.md) together with this operational contract.

- Keep the README concise, scannable and mobile-friendly: identity, one-line purpose, project-specific visual, truthful status, short overview, useful Quick Start where applicable, and links to deeper documentation.
- **Preserve existing Diamond artwork.** Never delete, replace, rename, crop, hide or break an existing Diamond image or its source reference. The current TheRules README hero image and existing Diamond-related embeds remain protected.
- Keep the identity relationship clear: **Falcon = Face; Diamond = Heart.** Falcon supports the public identity; it must not replace or obscure the Diamond.
- Prefer self-contained, accessible SVG for meaningful diagrams. Use raster images only when they add explanatory value; provide useful alt text and optimize size.
- Use Markdown for concise explanations and navigation. Include code blocks only for commands/examples verified against the actual repository, or label them clearly as untested examples.
- Reuse the Family Diamond design tokens where applicable, while keeping each repository's actual role, product identity and architecture distinct.
- Preserve useful existing README content and links. Move long-form material into verified documentation destinations rather than deleting it.
- A shared standard is not blanket write authorization. Each repository requires its own inspection, explicit scope authorization, feature branch, repository-specific PR and Owner review.

## 11. Repository autonomy and shared-service boundaries

The 104-repository inventory is a collection of distinct projects, not a pool of files that a small central group may absorb. Each repository retains its own project identity, purpose, README, source files, commit history, issues, pull requests, releases and maintainer/Owner approval boundaries, subject to the actual GitHub permissions and repository settings.

- **No default centralization:** the six designated core repositories may provide shared governance, registry, design, automation, publishing, security or other platform services only where their actual roles are verified. They do not automatically own, replace or absorb the work of the other repositories.
- **Repository-local ownership:** project-specific code, content, assets, data contracts and decisions stay in the repository where they belong unless an explicitly reviewed architecture decision authorizes a move.
- **Integration before transfer:** prefer documented links, versioned packages, APIs, workflow calls or other explicit interfaces when repositories need to cooperate. An integration does not transfer ownership of the source repository's files or history.
- **No silent migration or deletion:** copying, moving, consolidating, archiving, renaming or deleting repository assets requires a written scope, source/destination mapping, provenance and impact review, plus explicit Owner authorization. Preserve history where feasible and record any unavoidable loss.
- **Inventory is evidence-bound:** the 104 count is a dated inventory snapshot, not proof that all repositories remain active, accessible, public or eligible for changes. Revalidate each repository before work; do not invent the identities or responsibilities of the six core repositories.
- **Independent change control:** each repository gets its own inspection, least-privilege authorization, focused branch/PR, checks and Owner review. A central README standard or central service is not cross-repository write permission.

**Principle:** 104 repositories, 104 distinct identities, shared intelligence through explicit interfaces — no forced ownership or blanket consolidation.

## 12. Batch README audit — GitOps-style baseline (2026-12-14)

### 12.1 Scope and evidence
A fresh GitHub repository search for `user:TRTT-VOYAGE fork:false` returned 104 non-fork repositories in this dated snapshot: 89 public and 15 private. All 89 public repository README paths were checked. Eighty-eight returned readable README content; `TRTT-VOYAGE/trtt-news-bot` returned GitHub API 404 because the repository is empty. Private repositories were not content-inspected.

A static content pass over the 88 readable README files found:
- README content was retrievable for all 88.
- Each readable README contained image markup with a non-empty Markdown alt-text or HTML alt attribute according to the static pattern check.
- Diamond/Falcon references and Quick Start/documentation signals varied across repositories. This is expected to require project-specific interpretation, not a blanket failure or instruction to make every README identical.
- The pass did not render images, resolve every image URL, compare image bytes or visual appearance, validate every link, verify code examples, assess project activity, or test runtime/deployment.

### 12.2 GitOps operating model
Treat the repository inventory and README audit as versioned desired-state evidence:
1. **Inventory:** capture repository full name, visibility, default branch, archived/fork state, README path, fetched blob SHA and audit timestamp.
2. **Observe:** read repository content only; never infer missing content or treat a failed fetch as an empty README without confirming the API response.
3. **Evaluate:** apply shared baseline checks plus repository-role-specific checks. Report findings per repository; do not flatten distinct identities into one template.
4. **Diff:** compare each observation with the previous recorded snapshot and show additions, removals, changed blob SHAs, missing files and inaccessible repositories.
5. **Plan:** produce a proposed remediation manifest with exact repository, path, reason, preservation notes and intended diff. No write operation is implied by a finding.
6. **Approve:** require explicit Owner authorization for each target repository or a clearly bounded batch authorization that names all targets, allowed paths and permitted change classes.
7. **Apply:** only after approval, create repository-specific feature branches and PRs. Never write directly to default branches or auto-merge.
8. **Verify:** re-fetch changed files and record PR, commit/blob SHAs, checks and Owner merge status. A proposed, committed, merged or visually unverified change must not be reported as fully verified.

### 12.3 Preservation and identity gates
- Existing Diamond artwork and its source reference are protected. A static text scan is not proof of visual preservation; before any image-affecting edit, inspect the actual source reference and compare rendered output.
- Falcon = Face; Diamond = Heart remains the shared identity relationship where applicable. Do not force every repository to repeat both terms or use identical hero artwork.
- Preserve repository-specific purpose, naming, content, history, links and technical role.
- A missing Quick Start is a review signal only; it is not automatically a defect for a documentation-only, archive, directory or policy repository.
- Keep alt text meaningful and verify that referenced images actually load; markup presence alone is insufficient.
- Keep status claims evidence-backed. Do not turn planned, scaffolded, untested or inactive work into a PASS claim.

### 12.4 Batch execution boundary
This audit is a read-only baseline, not a mass README rewrite. It does not create branches, commits, PRs or workflow runs in the 88 repositories. This PR changes TheRules only. The other repositories remain read-only until the Owner explicitly authorizes a bounded remediation batch. The 15 private repositories remain outside this public-content audit.

### 12.5 Current result
- Public inventory: 89 repositories.
- Readable README files: 88.
- Empty public repository with no readable README: 1 (`TRTT-VOYAGE/trtt-news-bot`).
- Private repositories content-inspected: 0 of 15.
- Cross-repository README writes: 0.
- Image rendering / visual Diamond-preservation verification: NOT TESTED.
- Link validity, project health, runtime and deployment: NOT TESTED.

## 13. Owner Builder identity and canonical contact footer

The merged [Owner Builder Presence & Ethical Monetization Standard](OWNER-BUILDER-PUBLIC-PRESENCE-AND-ETHICAL-MONETIZATION-STANDARD-2026-12-15.md) is the portfolio-wide policy. Apply it together with this operational README contract.

- Default README placement is a compact Owner/project footer at the bottom, after the technical documentation. Do not push technical identity, setup, tests or safety information below promotional content.
- Suggested neutral pattern: **Built and maintained by Abu Taher · TRTT Voyage** · [Owner Profile & Contact](https://github.com/TRTT-VOYAGE/ABU-TAHER) · [TRTT Voyage](https://trttvoyage.com) · [TheRules](https://github.com/TRTT-VOYAGE/TheRules).
- Change the attribution wording to match verified provenance: Created by, Built and maintained by, Maintained by, Contributed by, Fork of / Upstream, Reference only or Archived. Never claim original authorship for a fork, mirror, third-party project or contribution.
- For an existing Owner-controlled Pages/product website, use a small Builder identity link in the About/author area or navigation where appropriate, plus a consistent footer with source repository and canonical Owner Profile & Contact. Keep product value and customer tasks first.
- The canonical profile is the single contact destination. Do not copy mobile numbers, bKash/Nagad identifiers or other payment details into repository READMEs, SVGs, code, issue templates or multiple sites.
- Public-facing localization baseline is English, Bangla and Italian. Prioritize the canonical profile, primary product pages, navigation and support instructions; do not mechanically translate all source files or READMEs.
- Recheck visibility before every change. Only repositories verified public may receive public-facing updates. Private repositories and their identifiers/relationships remain excluded.
- This is a presentation-only change class. It does not authorize Pages activation, DNS/domain changes, deployment, hosting changes, licence changes, source migration, repository renames or paid services.
- Each repository must receive its own inspected feature branch and PR. TheRules PR #185 defines the shared standard; one PR cannot change another repository.
- The Owner's 2026-12-15 direction authorizes planning a presentation-only rollout across the currently verified public portfolio. The live target list must be regenerated from GitHub immediately before work. Skip private, empty, archived, third-party or provenance-unclear repositories where the footer would be misleading or unauthorized. Preserve repository-specific identity and existing Diamond artwork.
