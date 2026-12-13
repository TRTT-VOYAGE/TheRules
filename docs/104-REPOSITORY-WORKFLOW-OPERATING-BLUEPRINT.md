# 104-Repository Workflow Operating Blueprint

**Status:** PROPOSED OPERATING BLUEPRINT — OWNER REVIEW REQUIRED  
**Governance source:** TheRules README and GitHub Usage Policy  
**Owner:** Abu Taher  
**Inventory baseline:** 104 repositories marked fork:false; prior visibility snapshot 89 Public / 15 Private  
**Prepared:** 2026-12-13

## 1. Purpose and boundaries

This blueprint defines how the TRTT Voyage repository portfolio is inventoried, classified, connected, reviewed and maintained under Automated GitOps and the Headless AI-Powered Content Pipeline.

The portfolio is a governed network, not a mandate to merge 104 repositories into one codebase. Source repositories and their Git histories remain separate by default. The 104 count is a GitHub search-result baseline, not proof of 104 finished products, personally authored codebases, active services or migration-ready modules. Reconfirm metadata before any operational decision.

The 15 private repositories are governed by the same process, but their names, URLs, code, business details and dependencies must remain in restricted records. This public blueprint does not expose private inventory.

This document authorizes no repository transfer, rename, deletion, archive, visibility change, deployment, live publishing, paid service, broad credential, bulk migration or automatic execution of unreviewed code.

## 2. Six operational hubs

| Hub | Canonical repository | Responsibility | Must not become |
|---|---|---|---|
| Factory | DR-DK SOVEREIGN AI OS | Intake, inventory orchestration, quality gates, tests, repair proposals, evidence and PR preparation | CRM runtime or customer-data store |
| CRM product | TRTT-CLIENTFLOW | Customer-facing CRM UI, domain logic, data contracts, workflows and product runtime | AI-OS control plane |
| Editorial | TRTT Voyage Publishing Website | Research, editorial workspace, news/travel content, SEO and publishing handoff | Unreviewed auto-publisher |
| Presentation | Blogger Theme Design Center | Blogger XML theme, design tokens, responsive layout, navigation and visual assets | Proof of a live installed theme |
| Registry/map | GitHub SEO Spider Web | Privacy-safe repository catalogue, project discovery, links and verified status references | Assumed proof of a running crawler |
| Constitution | TheRules | Owner authority, policies, GitOps, privacy, security, licensing, attribution and evidence standards | Runtime automation or product implementation |

These hubs own distinct responsibilities. Other repositories remain independent supporting projects until a real dependency and target are verified.

## 3. Universal GitOps workflow

**INTAKE → INVENTORY → CLASSIFY → INSPECT → DEPENDENCY MAP → ADMISSION REVIEW → OWNER AUTHORIZATION → FEATURE BRANCH → IMPLEMENT → TEST → DIFF REVIEW → PR → READ-BACK → OWNER MERGE → POST-MERGE VERIFY**

1. **Intake:** capture the requested outcome, affected repository candidates and constraints.
2. **Inventory:** confirm canonical repository, visibility, default branch, archived/fork status, permissions and latest commit.
3. **Classify:** assign one primary responsibility and any secondary consumers; do not classify by name alone.
4. **Inspect:** read README, repository instructions, source tree, licence, workflows, tests, open PRs and existing changes.
5. **Dependency map:** identify upstream producers, downstream consumers, interfaces, data ownership, version constraints, external services and failure boundaries.
6. **Admission review:** check purpose, provenance, licence, security, architecture, quality, maintenance and migration cost.
7. **Owner authorization:** obtain explicit approval for code migration or any sensitive operation. A portfolio blueprint is not blanket authorization.
8. **Feature branch:** create a focused branch from the verified default branch; never make governed changes directly on main.
9. **Implement:** smallest complete change; preserve unrelated files and history.
10. **Test:** run repository-appropriate checks and report exact commands/results. Never execute unknown scripts or unreviewed third-party code.
11. **Diff review:** inspect the entire diff, secrets exposure, licence notices, dependency changes and documentation accuracy.
12. **PR:** one coherent PR with purpose, scope, changed files, evidence, limitations and Owner action.
13. **Read-back:** fetch changed files from GitHub and confirm the committed content.
14. **Owner merge:** Abu Taher reviews and merges. AI does not self-approve or merge.
15. **Post-merge verify:** confirm merged SHA and relevant checks. Deployment and production behavior require separate authorization and evidence.

## 4. Domain routing and workflow contracts

### 4.1 AI-OS, GitOps, agents and quality tooling → Factory

- Read repository metadata and approved registry records.
- Classify work and route it to the correct product or publishing repository.
- Run read-only checks first; enable write actions only with least privilege and explicit scope.
- Inspect workflow permissions, token scope, event triggers, artifact exposure and failure handling.
- Prepare repair proposals and PRs; do not silently copy or execute source.
- Record exact evidence and wait for Owner merge.

### 4.2 CRM, ERP/CRM and business workflows → ClientFlow

- Inspect the existing ClientFlow architecture before selecting any candidate source.
- Keep CRM UI, domain logic, customer data contracts and runtime in ClientFlow's approved boundary.
- Review authentication, authorization, tenant boundaries, privacy, data retention and migration safety.
- Reuse only modules that fill a demonstrated gap and pass provenance/licence/security/architecture review.
- Test customer workflows, validation, error handling, accessibility and relevant data migrations.
- Do not claim production readiness without real environment and service verification.

### 4.3 News, travel content and publishing → Publishing Website

- Research and identify primary sources.
- Verify facts, dates, claims, rights and attribution.
- Draft structured content and attach source/provenance notes.
- Run editorial, factual, accessibility and SEO quality checks.
- Submit for human editorial review and explicit Owner approval.
- Prepare a publishing handoff; do not publish live without authorization.
- Measure post-publication status, indexing, traffic and conversions from actual connected evidence.

### 4.4 Blogger XML, theme, layout and menu → Theme Design Center

- Inspect the current theme and existing design tokens before edits.
- Preserve Blogger XML compatibility and existing widgets/data attributes where required.
- Validate XML structure, responsive breakpoints, navigation, accessibility and performance.
- Keep design assets and theme source versioned with provenance.
- Prepare a PR and preview evidence.
- Owner approval is required before installing or changing the live Blogger theme.

### 4.5 Spider Web, repository registry and SEO discovery → Registry/map

- Maintain canonical links, public categories, project roles and privacy-safe status.
- Distinguish a registry record from a live repository scan.
- Record scan timestamp, scope, failures and missing permissions for any actual crawler.
- Do not expose private names, URLs, source contents or confidential dependencies.
- SEO claims require evidence from actual crawl or search analytics, not repository metadata alone.

### 4.6 Governance, policy, privacy and attribution → TheRules

- Keep the README as the first-stop operating manual and policy index.
- Maintain Owner authority, approval gates, status vocabulary, security/privacy and licence rules.
- Keep runtime implementations in their canonical product/factory repositories.
- Update rules through focused PRs and preserve historical decisions.
- Never describe a documented workflow as implemented automation.

### 4.7 Supporting repositories

Supporting projects route by verified function:

- **Developer frameworks and learning resources:** reference or module candidate only after language/framework, licence, maintenance and test review.
- **Travel, affiliate and commerce:** editorial discovery routes to Publishing; approved lead/customer workflows route to ClientFlow; disclose affiliate relationships and verify offer accuracy.
- **Security, privacy, evidence and backup:** enforce least privilege, data minimization, retention, recovery ownership and auditability; never publish secrets or private records.
- **Infrastructure, utilities and experiments:** isolate until safety, purpose, maintenance and product value are verified.
- **Portfolio, profile and community:** maintain accurate identity, documentation and navigation; these are not product-runtime substitutes.

## 5. One record per repository

The controlled inventory should contain exactly one record for each in-scope repository:

- Stable GitHub repository ID and canonical full name.
- Visibility, default branch, archived state and fork status.
- Primary purpose, primary hub and secondary consumers.
- Current Owner-approved lifecycle state.
- Upstream URL, original creator, licence, notices and provenance.
- Dependencies, interfaces, data/API contracts and version constraints.
- Last inspected commit SHA and inspection timestamp.
- README, build, test, workflow and security evidence.
- Known risks, privacy boundary and required permissions.
- Migration decision, proposed target and rationale.
- Open PR, blocker, next action and Owner authorization reference.

Unknown facts remain UNKNOWN or NOT VERIFIED. Private repository records stay in access-controlled storage; the public README contains no private names or links.

## 6. Admission and migration decisions

Every proposed source or module must pass these gates:

1. **Purpose fit:** a demonstrated gap exists in the target.
2. **Provenance:** source, original creator, contributors and modifications are identified.
3. **Licence:** intended use is permitted and all obligations/notices can be met. Missing or unclear licence = BLOCKED.
4. **Security:** scripts, install hooks, network access, permissions, secrets handling and vulnerabilities are reviewed before execution.
5. **Architecture:** runtime, framework, data model and dependencies fit.
6. **Quality:** maintenance, tests, build, documentation and known defects are assessed.
7. **Dependency impact:** callers, consumers, services and migration side effects are mapped.
8. **Maintenance ownership:** update, support and rollback responsibilities are assigned.
9. **Owner authorization:** source, target, exact scope and PR are approved.

Decision states:

- **KEEP-SOURCE:** preserve independent repository; no code copied.
- **REFERENCE-ONLY:** link or permitted documentation reference; no source import.
- **MODULE-CANDIDATE:** further review needed; no migration approval.
- **APPROVED-FOR-MIGRATION:** only the exact bounded scope approved by Owner may proceed through a PR.
- **BLOCKED:** licence, provenance, security, access, dependency or evidence gap.
- **REJECTED:** no target fit or unacceptable risk/cost.

A fork is not automatic permission for commercial reuse. Preserve upstream attribution and notices. No bulk migration or migration quota is implied.

## 7. Priority and handoff order

1. **ClientFlow baseline:** inspect its current runtime, architecture, README, tests, open PRs and blockers.
2. **AI-OS support:** verify the inventory, readiness checks, safe routing and PR-preparation capabilities that can support ClientFlow.
3. **Candidate evaluation:** inspect only relevant supporting repositories and admit one bounded module at a time.
4. **Publishing workflow:** develop the research/editorial/approval/handoff path separately from CRM runtime.
5. **Theme and discovery:** validate Blogger presentation and Spider Web registry independently.
6. **Governance:** keep TheRules accurate as the shared operating constitution.

This is a priority sequence, not a guarantee of delivery time or production readiness.

## 8. Readiness and evidence

Use only these labels:

- **PASS:** the named check ran and the result was inspected.
- **FAIL:** the named check ran and failed.
- **NOT TESTED:** no test was run.
- **NOT VERIFIED:** evidence is missing or insufficient.
- **BLOCKED:** a specific dependency, permission or decision prevents progress.
- **TODO:** work remains.
- **WAITING FOR OWNER:** an explicit Owner decision is required.

Do not assign readiness percentages from a README, plan, inventory entry or documentation-only PR. A successful workflow proves only the checks that actually ran. A commit is not a test; a PR is not a merge; a merge is not a deployment; deployment is not proof of correct live behavior.

## 9. Portfolio completion criteria

The 104-repository workflow blueprint can be called operationally established only when:

- all 104 repository records are reconciled against live metadata;
- private records are complete in restricted storage and excluded from public output;
- each repository has a verified purpose, primary route and lifecycle state;
- relevant upstream provenance, licences and dependencies are recorded;
- each active repository has an accurate README contract;
- cross-repository interfaces and data ownership are documented;
- the six hubs have tested, least-privilege handoffs where implemented;
- each operational capability has test and read-back evidence;
- unresolved blockers and Owner decisions are visible;
- no unapproved migration, deployment or publishing action occurred.

Until then, status remains **PROPOSED / IN PROGRESS**. This document is a blueprint, not proof that GitOps automation, headless publishing or all 104 repository workflows are already running.

---

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**  
**TRUTH BEFORE HYPE · EVIDENCE BEFORE CLAIMS · OWNER MERGES.**
