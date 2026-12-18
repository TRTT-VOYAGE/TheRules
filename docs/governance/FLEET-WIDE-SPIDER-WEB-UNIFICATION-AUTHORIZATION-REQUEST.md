# Fleet-Wide Spider Web Unification — Owner Authorization Request

**Document ID:** `TRTT-FLEET-SPIDER-WEB-AUTH-REQUEST-001`  
**Owner / final authority:** ABU TAHER — TRTT-VOYAGE  
**AI Engineering Partner:** DIAMOND KING  
**Status:** PROPOSED — WAITING FOR OWNER REVIEW  
**Requested outcome:** One governed Spider Web directory and traceable PR-to-repository-to-website navigation across the complete Owner-approved repository portfolio.

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

![Fleet-wide Spider Web governance architecture](assets/fleet-wide-spider-web-unification.svg)

## 1. Owner request and intended outcome

This proposal requests an Owner decision to unify the TRTT-VOYAGE repository portfolio through the existing Spider Web + GUP architecture, with **TRTT-CLIENTFLOW as a product/navigation hub** and **TheRules as the canonical governance authority**.

The intended reader and operator experience is:

`TRTT-VOYAGE HOME → CATEGORY → REPOSITORY → RELATED PRs → VERIFIED LIVE WEBSITE`

The intended operating experience is:

`OWNER CONTROL → CANONICAL INVENTORY → SPIDER WEB GRAPH → REPOSITORY-SCOPED WORK → PR EVIDENCE → OWNER REVIEW`

The goal is to make every eligible repository discoverable, classify its role, connect its relevant pull requests and verified live destinations, and show the relationship between the parts of the TRTT Voyage ecosystem.

**Unification means coordinated discovery, navigation, evidence and governed change. It does not mean merging separate repositories into one codebase, copying all code into ClientFlow, combining customer/private data, or claiming every project is one technical application.** Each repository keeps its own source of truth, licence, runtime, release lifecycle, data boundary and owner-approved scope.

## 2. Requested policy decision

The Owner is asked to review and, if satisfied, approve the following target operating model:

1. **Portfolio coverage:** establish one canonical, current inventory of every repository explicitly included by the Owner. Include public and private repositories only in an access-controlled inventory. Public outputs contain public repositories only.
2. **Read-only discovery first:** inspect repository identity, README, repository instructions, licence/provenance, default branch, open PRs, public website links, GitHub Pages settings and deployment evidence. Record inaccessible or unknown items honestly.
3. **One public-safe graph:** maintain one canonical Spider Web graph with stable repository IDs, category, role, verified relationships, related PR URLs, verified website URLs, evidence timestamps and status.
4. **PR traceability:** every relevant PR is linked to its exact repository node and task/change-scope record. A PR link is navigation/evidence only; it is not itself a runtime integration.
5. **ClientFlow hub:** link ClientFlow as the CRM/product hub to the canonical public directory and to verified repository/product destinations. Do not make ClientFlow the source of truth for other repositories' code or data.
6. **Staged repository-specific PR preparation:** after the inventory and permissions are verified, permit only exact, Owner-approved repository-specific branches, paths and PRs under the grant envelope in Section 5.
7. **Owner-only approval and merge:** Abu Taher reviews and approves every PR. No AI self-approval, merge, default-branch write, force-push, branch deletion, deployment or publication is authorized by this proposal.

## 3. Portfolio inventory and coverage rules

The programme's existing governance documents describe a 104-repository target portfolio. That target must not be mistaken for a verified current inventory.

Before claiming full coverage, build an access-controlled inventory with one row per exact repository. Verify:

- Stable GitHub repository ID and canonical `OWNER/REPOSITORY` name.
- Owner/account identity and whether the repository is within the Owner-approved portfolio.
- Visibility, archived state, fork/upstream relationship and access result.
- Default branch and observed base commit SHA.
- Existing open PRs, branches, repository instructions and applicable protections.
- Licence, copyright, third-party notices and source provenance.
- README category and actual repository responsibility.
- GitHub Pages/custom-domain configuration and published deployment evidence, where accessible.
- Related PRs, issues or release evidence, using exact URLs.
- Last-inspected timestamp, source evidence and status.

### Inclusion and privacy

- Include only repositories the Owner explicitly designates as part of this portfolio.
- Exclude customer repositories unless the Owner separately authorizes their inclusion and the relevant customer rights permit it.
- Never expose private repository names, URLs, source, metadata, counts, dependencies or PR links in public artifacts.
- Keep private inventory and evidence access-controlled. Public registry exports must be privacy-reviewed.
- Do not infer repository authorship, legal ownership or licensing from account ownership, contribution graphs or fork status.
- A repository that cannot be inspected is `INACCESSIBLE`; it must not be silently omitted or marked complete.

### Coverage states

Use one state per repository and per website destination:

- `VERIFIED` — inspected evidence supports the record.
- `NOT_INSPECTED` — no inspection evidence yet.
- `INACCESSIBLE` — inspection could not be completed.
- `NO_PUBLIC_WEBSITE_FOUND` — inspected sources contain no verified public destination.
- `WEBSITE_UNVERIFIED` — a URL is mentioned but the live destination/deployment was not verified.
- `ARCHIVED` — repository is archived; no write work is implied.
- `EXCLUDED_BY_OWNER` — explicitly outside the approved portfolio.
- `BLOCKED_LICENCE` — provenance/licence review is incomplete or incompatible.
- `BLOCKED_PERMISSION` — required access or authorization is absent.

A missing website is a visible status, not a reason to invent a URL. Repository coverage and website coverage are separate measures.

## 4. Canonical graph and connection semantics

Use the existing Spider Web graph and schema. Do not create a competing router, registry or Trigger hierarchy.

Every graph node should record, where verified:

- Stable repository ID and canonical repository URL.
- Public-safe display name and category.
- Responsibility / product role.
- Visibility class (public/private) without leaking private metadata.
- Canonical README and relevant documentation links.
- Related PR URLs and each PR's state as last observed.
- Verified homepage / GitHub Pages / custom-domain URL, if any.
- Evidence source, observed commit SHA and observation timestamp.
- Owner decision and current status.

Every graph edge must have a defined relationship type. At minimum distinguish:

- `public_navigation` — a reader can navigate between public destinations.
- `documentation_reference` — one repository documents another.
- `pull_request_traceability` — an exact PR is associated with a repository/task.
- `runtime_api` — a tested API/runtime integration, with interface and test evidence.
- `shared_data` — a tested shared-data contract, with security/privacy review.
- `deployment_dependency` — a verified build/deployment dependency.

Do not label navigation as a runtime integration. Unknown or inferred edges remain `UNKNOWN` or `UNVERIFIED`.

## 5. Requested write-preparation authorization model

The Owner is asked to approve **the target of staged repository-specific PR preparation**, not an unrestricted wildcard grant.

The existing Fleet Write Authorization Activation Checklist remains the control procedure. Before any repository write, every applicable gate must pass:

### Gate A — Governance decision

- Owner reviews and approves the governing policy PR.
- The exact policy version and approval evidence are recorded.
- Approval of this policy PR alone does not change GitHub App installation permissions or grant a write token.

### Gate B — Exact inventory

- Reconcile the intended portfolio against live GitHub repository metadata.
- Verify every repository ID, canonical name, visibility, archive/fork state, default branch and base SHA.
- Confirm inclusion/exclusion and privacy handling.
- Do not substitute an old public snapshot or an Owner-designated list for the current complete inventory.

### Gate C — Least-privilege GitHub App / authorized identity

- Owner configures the GitHub App or other approved identity in GitHub settings.
- Select only the verified target repositories.
- Use only the minimum permissions required for branch/file/PR preparation.
- No Administration, Actions, Workflows, Secrets, Deployments, Environments, DNS, billing or account-security permission is requested by this proposal.
- Read back the selected repository list and permission summary. Never share credentials or tokens in chat or repository files.

### Gate D — Exact per-repository grant envelope

Prepare one grant row for every repository to receive write preparation. Each row must contain:

- Immutable approval ID and Owner batch ID.
- Exact repository ID and canonical full name.
- Exact allowed actions, limited to `create_branch`, `create_file`, `update_file` and `create_pull_request`.
- Exact allowed paths; no wildcard paths.
- Exact feature branch name; no default branch.
- Expected base SHA and change-scope ID.
- Policy version, Owner approval reference and approval timestamp.
- Inventory evidence and App-installation evidence references.
- Expiry, revocation and one-time-consumption state.

No global `*` repository/action/path grant is allowed. A single Owner review packet may contain all rows, but each row must remain exact and independently revocable. Changed paths, branch, action, base SHA or repository identity require a refreshed grant.

### Gate E — One-repository pilot

- Owner selects the pilot repository and exact path scope.
- Verify branch protection and Owner review/merge requirements.
- Test allowed branch/file/PR actions and prove that out-of-scope actions are denied.
- Read back the branch, commit, PR, changed paths and audit record.
- Stop on any unexpected permission, stale SHA, conflict, duplicate PR or missing protection.

### Gate F — Staged fleet expansion

Only after Gates A–E pass, enable additional repositories in finite Owner-approved batches. Each repository gets its own branch and PR. One repository's failure must not change another repository's state.

## 6. PR-to-PR and repository connection standard

GitHub PRs remain repository-scoped: one PR has one base repository. There is no single GitHub PR that merges changes across the entire portfolio.

The Spider Web should connect PRs by **cross-repository traceability links**, not by pretending they are one PR:

- Every PR record identifies its repository, PR number, title, state, head/base SHA and exact URL.
- Related PRs may be grouped under one finite Owner batch or change-scope ID.
- Dependencies are ordered explicitly; a dependent PR must not assume another PR has merged.
- Duplicate PRs are detected by repository + change-scope identity before creating a new PR.
- PR state is refreshed from GitHub; stale snapshots are marked with their observation time.
- PR links do not imply approval, merge, deployment or runtime integration.

Example reader journey:

`Spider Web Category → Repository → Open PRs → Merged Evidence → Verified Live Website`

## 7. First hub and current related work

- **Governance hub:** [TheRules](https://github.com/TRTT-VOYAGE/TheRules).
- **CRM/product hub:** [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW).
- **ClientFlow Spider Web catalog proposal:** [TRTT-CLIENTFLOW PR #50](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW/pull/50) — open and awaiting Owner review at the time this request was prepared; it is not represented as merged.
- **Discovery hub:** [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-).
- **Publishing hub:** [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website).
- **Orchestration hub:** [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS).

These are navigation references, not proof that all six are currently integrated, deployed or authorized for writes. Repository-specific instructions and current PR state must be re-read before each task.

## 8. Required acceptance evidence

This programme may be reported as complete only when evidence supports the relevant claim:

| Acceptance item | Required proof | Initial status |
|---|---|---|
| Canonical portfolio inventory | Exact repository IDs, metadata and Owner inclusion decisions | NOT VERIFIED |
| Public/private separation | Privacy-reviewed public export and access-controlled private inventory | NOT VERIFIED |
| Repository discovery coverage | Every eligible inventory row has a disposition | NOT VERIFIED |
| Website coverage | Every discovered URL has live/deployment verification or an explicit no-website status | NOT VERIFIED |
| PR coverage | Exact repository-scoped PR links and refreshed states | NOT VERIFIED |
| Graph integrity | Schema validation, no duplicate nodes/edges, referential integrity | NOT TESTED |
| Connection semantics | Every edge has a relationship type and evidence | NOT TESTED |
| Write permissions | GitHub App selected-repository and permission read-back | NOT VERIFIED |
| Per-repository grants | Exact row-level grant envelope with Owner approval | NOT VERIFIED |
| Pilot safety | Allowed and denied action tests, branch protection and read-back | NOT TESTED |
| Fleet operation | Staged batch evidence and independent failure isolation | NOT TESTED |
| Owner approval/merge | Attributable review and exact merge evidence | WAITING FOR OWNER |

## 9. What this PR does and does not authorize

If merged, this document records the Owner-reviewed target architecture and the required authorization process. It does **not** by itself:

- Grant GitHub App or account permissions.
- Authorize wildcard writes to all current or future repositories.
- Authorize writes to customer repositories or private repositories not explicitly included.
- Authorize direct default-branch writes, merge, self-approval, force-push or branch deletion.
- Authorize GitHub Actions dispatch, secrets access, repository settings changes, deployment, release, DNS or publication.
- Prove that all repositories, PRs or websites have already been connected.
- Override stricter repository-specific rules or platform controls.

Until the Owner completes the exact inventory, App configuration, per-repository grant envelope and pilot, cross-repository writes remain **BLOCKED**. Read-only discovery and a public-safe directory can proceed only within existing access and privacy rules.

## 10. Owner decision requested

Please review this proposal and decide whether to adopt the fleet-wide Spider Web unification target and staged authorization process.

If approved, the next deliverable is the **complete exact repository inventory and public/private-safe connection map**, followed by the Owner-reviewed per-repository grant envelope and one-repository pilot. No additional repository writes begin merely because this PR is opened or merged.

**ABU TAHER — OWNER / SYSTEM BUILDER**  
**DIAMOND KING — AI ENGINEERING PARTNER**  
**TRUTH FIRST. EVIDENCE WINS. OWNER MERGES.**
