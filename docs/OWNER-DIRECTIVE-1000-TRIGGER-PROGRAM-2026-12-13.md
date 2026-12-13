# Owner Directive — 1,000-Trigger ClientFlow + OS-AI Program

**Owner:** Abu Taher — Founder / Owner, TRTT Voyage  
**Directive date:** 2026-12-13  
**Program status:** Authorized to plan and execute scoped work through review-ready pull requests. This document does not authorize merge, production deployment, paid services, secret creation, live customer-data migration, or publication.

## 1. Superseding Owner decision

The Owner's explicit 2026-12-13 instruction changes the prior 100-trigger freeze for this coordinated program. The active program contains exactly **1,000 trigger IDs: T-000 through T-999**. No T-1000 or higher is included unless the Owner issues a later explicit directive.

- **800 ClientFlow product triggers:** T-000–T-799.
- **200 OS-AI orchestration/integration triggers:** T-800–T-999.
- Both workstreams proceed in parallel, with ClientFlow as the primary product outcome and OS-AI as the governed software factory/control plane.

This is a program-specific, explicit Owner override of the previous T-0–T-99 freeze. Historical trigger records remain historical and must not be silently renumbered.

## 2. Repository responsibility boundaries

- `TRTT-VOYAGE/TRTT-CLIENTFLOW` owns the customer-facing product, CRM/ERP/Smart Invoice domain logic, UI, data contracts, migrations, tests and runtime behavior.
- `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` owns governed repository intake, GitOps orchestration, quality gates, test coordination, evidence and integration governance. It must not become a ClientFlow runtime dependency or store customer business data.
- `TRTT-VOYAGE/TheRules` owns this program's governance and Owner-authority rules.

## 3. Trigger and commit rules

A trigger is a bounded work package with:
- one clear objective;
- affected repository/path(s);
- acceptance criteria;
- dependencies and risk classification;
- relevant tests/checks;
- evidence and final status.

A trigger is not complete because a document or commit exists. It is complete only when its acceptance criteria are met and evidence is read back.

Commits must represent meaningful, reviewable changes. **There is no fixed ten-commit quota per trigger.** Do not split work into artificial commits, create empty commits, or manufacture contribution activity. One trigger may require one or more meaningful commits according to the actual change.

## 4. Pull-request model

GitHub pull requests are repository-scoped; one PR cannot contain changes from multiple repositories. Therefore:
- prepare a ClientFlow product PR for ClientFlow changes;
- prepare an OS-AI master/orchestration PR for OS-AI changes and cross-repository program tracking;
- prepare a TheRules governance PR for this directive and trigger-rule alignment.

The OS-AI master PR may index companion PRs and evidence, but it does not replace them. Keep PRs coherent and avoid duplicate or unrelated changes.

## 5. Owner authority and protected actions

AI may inspect, plan, implement within this authorized scope, test, document and prepare PRs. **Abu Taher reviews and merges.** No self-approval, merge, branch deletion, force-push, release, production deployment, paid service, secret creation, production integration, live customer-data migration, repository settings change or public publishing without separate explicit authorization for that exact action.

Existing open PRs must remain untouched unless the Owner separately authorizes work on them. Do not close or merge them as part of this program.

## 6. Initial allocation

| Workstream | Trigger range | Count |
|---|---:|---:|
| ClientFlow identity, organization, authentication and tenancy | T-000–T-099 | 100 |
| ClientFlow CRM core and customer lifecycle | T-100–T-199 | 100 |
| ClientFlow pipeline, tasks, calendar and collaboration | T-200–T-299 | 100 |
| ClientFlow ERP foundations and operational records | T-300–T-399 | 100 |
| ClientFlow Smart Invoice and finance foundations | T-400–T-499 | 100 |
| ClientFlow localization, accessibility and experience | T-500–T-599 | 100 |
| ClientFlow integrations, import/export and notifications | T-600–T-699 | 100 |
| ClientFlow quality, security, privacy, release and onboarding | T-700–T-799 | 100 |
| OS-AI repository intake, dependency mapping and GitOps orchestration | T-800–T-899 | 100 |
| OS-AI test orchestration, evidence, governance and release controls | T-900–T-999 | 100 |
| **Total** | **T-000–T-999** | **1,000** |

Detailed trigger acceptance criteria are expanded in controlled batches before execution. This allocation is a roadmap, not a claim that 1,000 triggers are already implemented.

## 7. Evidence vocabulary

Use only: PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, TODO, and WAITING FOR OWNER. A successful API write is not a test; a PR is not a merge; a merge is not a deployment; a plan is not a live integration.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**  
**TRUTH BEFORE HYPE · OWNER MERGES.**
