# Owner Directive — 100,000-Trigger Integrated ClientFlow + OS-AI Program

**Owner:** Abu Taher — Founder / Owner, TRTT Voyage  
**Directive date:** 2026-12-13  
**Program status:** Authorized for scoped inspection, implementation, testing, documentation and review-ready PR preparation. This directive does not authorize protected production actions.

## 1. Active program

The active integrated program contains **100,000 triggers**. Each trigger contains **1–100 meaningful tasks**, according to its objective and acceptance criteria. A trigger may use up to **250 meaningful commits as a hard ceiling**, never as a quota.

ClientFlow and DR-DK SOVEREIGN AI OS are developed together as one integrated program. Do not treat them as disconnected programs or impose a fixed 80/20 allocation. Every trigger must state the relevant product, factory, integration, quality, security, documentation and evidence work that it actually requires.

Historical trigger records and superseded plans remain historical. Do not silently renumber completed work or invent a new numbering convention without recording it in the active ledger.

## 2. Repository responsibility boundaries

- `TRTT-VOYAGE/TRTT-CLIENTFLOW` owns the customer-facing product, CRM/ERP/Smart Invoice domain logic, UI, data contracts, migrations, tests and runtime behavior.
- `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` owns governed repository intake, GitOps orchestration, quality gates, test coordination, evidence and integration governance. It must not become a ClientFlow runtime dependency or hold customer business data.
- `TRTT-VOYAGE/TheRules` owns public governance and Owner-authority rules.

## 3. Trigger and commit rules

Every trigger must define:
- one clear objective;
- affected repository and paths;
- 1–100 bounded tasks;
- acceptance criteria and dependencies;
- risk classification and relevant tests/checks;
- evidence and final status.

A trigger is not complete because a document or commit exists. It is complete only when acceptance criteria are met and evidence is read back.

Commits must represent meaningful, reviewable changes. The 250-commit ceiling is not a target. Do not split work artificially, create empty commits, duplicate work or manufacture contribution activity.

## 4. Integrated GitOps and PR model

GitHub pull requests are repository-scoped; one PR cannot contain changes from multiple repositories. Prepare coherent PRs in the repository that owns each change and link companion PRs from the integrated master record. Inspect existing open PRs before creating duplicates. For old PRs, inspect the diff, changed files, checks, conflicts, overlap and current relevance before recommending merge.

## 5. Owner authority and protected actions

AI may inspect, plan, implement within the authorized scope, test, document and prepare PRs. **Abu Taher reviews and merges.** AI must not claim it will merge or self-merge. No self-approval, merge, branch deletion, force-push, release, production deployment, paid service, secret creation, production integration, live customer-data migration, repository settings change or public publishing without separate explicit authorization for that exact action.

## 6. Outcome focus

The two primary owner-facing outcomes are:
1. verified GitHub contribution activity that follows GitHub's actual eligibility rules and contains no artificial activity;
2. measurable ClientFlow SaaS progress toward a secure, usable, revenue-capable product.

OS-AI engineering, GitOps, tests, security, documentation and headless publishing support these outcomes and must be evidenced accurately.

## 7. Evidence vocabulary

Use only: PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, TODO and WAITING FOR OWNER. A successful API write is not a test; a PR is not a merge; a merge is not a deployment; a plan is not a live integration.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**  
**TRUTH BEFORE HYPE · OWNER MERGES.**
