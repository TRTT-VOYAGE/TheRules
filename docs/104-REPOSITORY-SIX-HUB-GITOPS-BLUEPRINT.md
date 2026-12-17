

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# 104-Repository Portfolio & Six-Hub GitOps Blueprint

**Status:** PROPOSED ARCHITECTURE — OWNER REVIEW REQUIRED
**Governance:** TheRules
**Owner:** Abu Taher
**Prepared:** 2026-12-13

## 1. Purpose

Define a safe, evidence-led way to organize the 104-repository non-fork inventory baseline around six operational hub repositories, while preserving the original repositories and their histories.

This blueprint does **not** authorize bulk migration, repository transfer, deletion, rename, archive, deployment, settings changes, or automatic code execution. It does not claim that any planned integration is already implemented.

## 2. Inventory scope and counting rules

The inventory snapshot previously recorded 104 GitHub repository search matches with `fork:false`: 89 Public and 15 Private. The 15 private repository names and confidential details must remain outside public documentation.

This is a search-result snapshot, not an absolute account audit. The `fork:false` field is repository metadata; it does not prove that every line of code was personally authored by the Owner. Forked repositories remain a separate source pool and require their own provenance, licence, and upstream review.

Every inventory record must be rechecked against live GitHub metadata before an operational decision is made. Do not interpret 104 as 104 finished products, production services, or migration-ready codebases.

## 3. Core architecture decision

**Default: preserve source repositories separately and coordinate them through six hubs.**

A central registry and GitOps control plane can discover, classify, validate, and coordinate work across repositories without copying all source code into one repository.

Code migration is selective and happens only after a repository or module passes the admission gate in section 7 and the Owner authorizes the specific change.

These are three different operations and must not be conflated:

1. **Registry/orchestration:** keep source repositories intact; record their identity, status, dependencies, and evidence centrally.
2. **Selective code migration:** copy or extract an approved module into a target repository while preserving provenance and required notices.
3. **Repository transfer:** change repository ownership/location; this is not a code merge and is outside this blueprint's authorization.

A monorepo or Git subtree may be appropriate for a particular approved module, but neither is the default for all 104 repositories. Subtree synchronization is an explicit maintenance operation, not automatic live mirroring.

## 4. Six operational hub repositories

The six operational hubs below are a responsibility architecture. They are distinct from the six-item marketing/showcase sequence on the Spider Web website.

| Hub | Repository | Canonical responsibility | Boundary |
|---|---|---|---|
| 1 — Factory | [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Repository intake, registry consumption, GitOps orchestration, quality gates, tests, repair proposals, evidence and PR preparation. | It builds and maintains products; it is not the customer-facing CRM or a place to store customer data. |
| 2 — CRM product | [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | Customer-facing CRM UI, domain logic, data contracts, customer workflows and product runtime. | CRM product code and customer data remain under ClientFlow's approved architecture, not in AI-OS. |
| 3 — Publishing | [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Editorial workspace, news/travel content, content quality, organic audience acquisition and publishing handoff. | A draft, commit or workflow does not prove publication, indexing, traffic or revenue. |
| 4 — Blogger design | [TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | Blogger XML theme, design tokens, responsive layout, navigation/menu, UI assets and theme validation. | A theme in GitHub is not proof that it is installed or live on Blogger. |
| 5 — Registry/map | [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | Public discovery map, repository catalogue, categorized links and safe public status/evidence references. | A directory is not proof of a running crawler, exhaustive scan or completed SEO audit. |
| 6 — Governance | [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Constitution, Owner authority, workflow policy, privacy, security, licensing, attribution and change-control standards. | Governance defines required conduct; each target repository still needs independent verification. |

The founder profile and other showcase destinations may remain linked from Spider Web, but they are not substitutes for these six operational responsibilities.

## 5. Registry: one record per repository

The registry should use a structured, reviewable record for each repository. Public registry output must not disclose private repository names, private URLs, source contents, credentials, or confidential business details.

Recommended fields:

- Stable GitHub repository ID and canonical full name.
- Visibility, archived state, default branch, and fork status.
- Upstream repository, original owner, licence, copyright notices, and provenance.
- Primary purpose and assigned domain/hub.
- Current verified status: ACTIVE, PAUSED, ARCHIVE-CANDIDATE, REFERENCE-ONLY, or UNKNOWN.
- Dependencies, integrations, and known consumers.
- Last inspected commit SHA and inspection date.
- Tests/build/workflow evidence, with links where safe.
- Migration decision: KEEP-SOURCE, REFERENCE-ONLY, MODULE-CANDIDATE, APPROVED-FOR-MIGRATION, BLOCKED, or REJECTED.
- Proposed target hub and rationale, if applicable.
- Owner authorization reference and PR/commit evidence for any approved change.

Unknown values must remain UNKNOWN or NOT VERIFIED; never fill gaps by guessing.

## 6. GitOps operating model

The intended control loop is:

`INTAKE → INVENTORY → CLASSIFY → INSPECT → DEPENDENCY MAP → ADMISSION REVIEW → OWNER AUTHORIZATION → FEATURE BRANCH → IMPLEMENT → TEST → PR → READ-BACK → OWNER MERGE → POST-MERGE VERIFY`

The control plane should:

1. Read repository metadata and approved registry records.
2. Detect changes to tracked source repositories where supported.
3. Create a reviewable task or report; do not silently copy or execute source code.
4. Run only approved, least-privilege checks in the target repository.
5. Prepare a focused feature branch and pull request.
6. Attach exact commit, test, workflow, and read-back evidence.
7. Wait for the Owner to review and merge.
8. Verify the merged state separately; deployment and production behavior require their own authorization and evidence.

Cross-repository dispatch or automation may be considered only after its token permissions, event scope, security boundaries, failure handling, and audit trail are reviewed. No broad personal access token or write-all permission should be introduced for convenience. A workflow being present is not proof that it is operational.

## 7. Migration admission gate

No source code enters a hub until all applicable checks pass:

1. **Purpose fit:** a documented problem exists in the target hub; the module is not merely being moved to increase repository size.
2. **Provenance:** exact upstream/source, creator, contributors, and modifications are identified.
3. **Licence:** licence is present, understood, compatible with intended use, and all notices/obligations can be preserved. Missing or unclear licence = BLOCKED.
4. **Security:** inspect scripts, install hooks, network access, secrets handling, permissions, dependencies, and known vulnerabilities before execution.
5. **Architecture:** runtime, language, framework, data model, and dependency fit the target hub.
6. **Quality:** inspect maintenance state, tests, build, documentation, accessibility/performance where relevant, and known defects.
7. **Dependency impact:** identify callers, shared packages, external services, version constraints, and migration side effects.
8. **Migration design:** choose the smallest maintainable method—reference link, package/module, subtree, or carefully attributed copy—and define update/rollback ownership.
9. **Owner approval:** obtain explicit approval for the specific source, target, scope, and PR before migration.

A failed or unknown gate means KEEP-SOURCE, REFERENCE-ONLY, or BLOCKED—not automatic migration.

## 8. Migration decision outcomes

| Outcome | Meaning |
|---|---|
| KEEP-SOURCE | Repository remains independent; no code copied. |
| REFERENCE-ONLY | Reuse documentation, ideas, or links only where permitted; no source import. |
| MODULE-CANDIDATE | Further technical review is needed; no migration authorization yet. |
| APPROVED-FOR-MIGRATION | The Owner approved a specific bounded migration after admission checks. |
| BLOCKED | Licence, security, provenance, dependency, access, or evidence gap prevents migration. |
| REJECTED | The module does not fit the target or creates unacceptable risk/cost. |

The source repository remains preserved unless the Owner separately authorizes a different lifecycle action.

## 9. Phased delivery

### Phase 0 — Baseline and governance
- Reconfirm the 104 non-fork search-result baseline and current visibility.
- Keep private repository details in an access-controlled inventory.
- Confirm the six hub repositories and their current default branches, instructions, licences, open PRs, tests, and workflows.
- Record unknowns instead of assuming readiness.

### Phase 1 — Registry and dependency blueprint
- Build a complete record for each in-scope repository.
- Assign a primary responsibility and candidate hub.
- Map known dependencies and source provenance.
- Publish only a privacy-safe public summary.

### Phase 2 — GitOps control-plane design
- Define read-only inventory first.
- Design least-privilege event handling and validation.
- Specify branch/PR creation, evidence format, failure handling, and audit trail.
- Keep automatic code execution and production actions disabled until separately approved.

### Phase 3 — Pilot
- Select one low-risk, well-licensed module with a clear target and tests.
- Complete the admission gate and obtain explicit Owner authorization.
- Prepare one small PR; compare the source and target; test and read back.
- Stop and reassess if provenance, tests, or integration evidence is insufficient.

### Phase 4 — Controlled expansion
- Repeat the same admission and PR process for each approved module.
- Maintain source attribution and update responsibility.
- Do not set a migration quota; quality and product value determine priority.

### Phase 5 — Operations and maintenance
- Track upstream changes, dependency drift, security advisories, tests, and stale integrations.
- Review each proposed update through a PR.
- Periodically verify registry accuracy and remove stale claims—not source repositories.

## 10. Initial scope and non-goals

This blueprint proposes documentation and a staged architecture only.

It does not:
- merge all 104 repositories into one or six repositories;
- transfer, rename, delete, archive, or make private repositories public;
- create empty repositories;
- copy forked or third-party code without licence/provenance review;
- execute unreviewed source code;
- add paid services, subscriptions, or new external infrastructure;
- create broad credentials or weaken repository security;
- deploy, publish, change DNS, or alter live Blogger settings;
- claim any new cross-repository automation is already running.

## 11. Evidence and status reporting

For each phase, report:

- repositories inspected and the exact inventory snapshot;
- files, branches, commits, and PRs actually changed;
- licence/provenance and dependency findings;
- tests and workflow runs actually executed;
- read-back and diff evidence;
- skipped checks, unknowns, blockers, and Owner decisions;
- migration status per module.

Use the TheRules vocabulary: PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, TODO, and WAITING FOR OWNER. A documentation PR does not increase runtime readiness.

## 12. Owner decision required

Review and approve or revise:

1. The six operational hub responsibilities.
2. The default rule to keep source repositories separate.
3. The registry fields and privacy boundary.
4. The migration admission gate.
5. The phased, one-module-at-a-time pilot approach.

**No code migration or operational automation is authorized by approval of this document alone.** Each implementation task still requires its own scoped Owner authorization and reviewable PR.

---

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
**TRTT Voyage — Truth before hype; evidence before claims.**

## GitHub-Native Architecture Contract

This Markdown document is the primary text reference for the architecture. No separate SVG asset is required for the operating contract.

| Contract | Required meaning |
|---|---|
| SIX CORE HUBS | Six repositories have distinct, documented responsibilities; source ownership remains with each repository. |
| AUTOMATED GITOPS | Intake, inventory, classification, inspection, dependency mapping, admission review, Owner authorization, branch, tests, PR, read-back and post-merge verification form the controlled workflow. |
| HEADLESS AI-POWERED CONTENT PIPELINE | Source provenance, fact-checking, quality review, editorial approval, publish handoff and measurement remain separate gates. |
| PRIVATE BOUNDARY | Private repository names, URLs, source and metadata are excluded from public output. |
| OWNER AUTHORIZATION | Every write is limited to the exact repository and scope explicitly authorized by the Owner. |
| OWNER MERGE | The human Owner reviews and merges; assistants prepare PRs and do not self-approve or merge. |
| 1M TRIGGER LEDGER | Programme progress is evidence-based; planned work, duplicate tasks and untested activity do not count as completed outcomes. |

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
