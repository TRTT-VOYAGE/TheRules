# Owner Directive — 1,000,000 Integrated Triggers

**Owner:** Abu Taher · TRTT Voyage
**Issued:** 2026-12-13
**Program target:** **1,000,000 meaningful triggers**. This is a long-range target, not a completion claim or permission to manufacture work.
**Delivery standard:** ClientFlow first; production-grade, secure, maintainable code only. No demo-only completion claims. A feature is live only after deployment and real-service verification.
**Priority:** TRTT-CLIENTFLOW → DR-DK SOVEREIGN AI OS → Blog / Publishing.

## Trigger contract
- One trigger is **one independently verifiable work unit** with a clear outcome.
- Normal size: **1–5 meaningful tasks**. Hard maximum: **10 tasks**. Split larger work into separately reviewable triggers.
- Commits are implementation details, not a target. No minimum commit count and no commit quota.
- Preserve historical trigger IDs. Reconcile the authoritative ledger before assigning new IDs; never reset or silently renumber.
- No duplicate tasks, empty commits, artificial contribution activity, unnecessary code, or splitting work merely to inflate counts.
- Completion requires objective, repository, branch/commit, changed artifacts, acceptance criteria, tests actually run, read-back evidence, risks, and status.

## Responsibility map
| Repository | Owns |
|---|---|
| **TRTT-CLIENTFLOW** | Customer-facing CRM/SaaS, UI, domain logic, tenant data model, auth, billing and product runtime |
| **DR-DK SOVEREIGN AI OS** | GitOps, repository intake, provenance/licence checks, test/security gates, PR preparation, evidence ledger and release coordination |
| **Publishing Website** | News/editorial, SEO, affiliate catalogue, content operations and publishing handoff |
| **Blogger Theme Design Center** | Blogger XML theme, responsive layout, widgets, navigation and theme assets |
| **GitHub SEO Spider Web** | Repository discovery, public project map and safe status links |
| **TheRules** | Governance, policy, authority, privacy, licensing and change control |

Other repositories receive work only according to verified purpose, dependency, ownership and provenance. Any portfolio count is a dated search snapshot, not proof every repository is active or migration-ready.

## Concise visual-first README
Each repository gets a short, role-specific README: one banner/SVG or compact diagram; one-line purpose; evidence-backed status; 3–6 responsibility bullets; small code map; exact setup/test commands where relevant; provenance/licence; and links to detailed docs. No long essays, repeated boilerplate, fake counters or unsupported badges.

## Licence and Wiki policy
- Inspect ownership, upstream origin, contributors, current licence, dependencies and intended commercial use before changing a licence.
- Never apply one licence blindly to all repositories. Original standalone utilities/libraries may use a permissive licence only when rights are clear; product/application repositories may need a proprietary or source-available decision.
- Preserve third-party notices and obligations. Missing, conflicting or unclear rights = **BLOCKED** for reuse. Never invent authorship or replace an upstream licence.
- Licence changes alter public/legal permissions: prepare a per-repository recommendation and PR; do not silently overwrite an existing licence.
- GitHub Wiki is optional. Use it only when supported/enabled and useful. If unavailable, disabled, or not worth maintaining, omit it; keep canonical docs in README.md and docs/.

## App/tool migration rules
Inventory every tool/app in Publishing Website. Identify runtime, callers, data, build/deploy target, licence, dependencies and owner before moving it.
- Editorial and publishing tools → Publishing Website.
- Blogger XML/theme assets → Blogger Theme Design Center.
- CRM/product features → ClientFlow.
- Repository automation, validators and GitOps orchestration → OS-AI.
- Shared design tokens → designated design-system source, consumed through controlled references.
- Ideas, backups and third-party snapshots → reference-only until provenance/licence/security admission passes.

No deletion of source copies until destination tests, read-back and Owner-approved cutover. Preserve history and attribution. No bulk move based on filenames alone.

## Vercel, Cloudflare and Blogger
- Modernize the Vercel site with the current TRTT Voyage design system, updated navigation, verified affiliate registry, accessible responsive UI and ClientFlow Live Work & Proof surface where appropriate.
- Inspect Vercel project/build/domain/deployment settings first. No paid plan or production cutover without approval.
- Cloudflare is separate from Blogger theme editing. First inspect whether the blog is hosted/proxied there. If the current account and architecture support it, prepare a staging/live preview; do not change DNS, nameservers, cache rules or production routing without explicit approval.
- Develop Blogger theme v2 separately; preserve current live theme and posts until Owner approves installation.
- Repository changes do not prove live website delivery.

## GitOps and release gates
`INTAKE → INVENTORY → CLASSIFY → DEPENDENCY MAP → LICENCE/SECURITY REVIEW → FEATURE BRANCH → IMPLEMENT → TEST → DIFF/READ-BACK → PR → OWNER REVIEW/MERGE → POST-MERGE VERIFY → LIVE VERIFY`

AI may inspect, plan, implement within scope, test and prepare PRs. **Abu Taher retains final review and merge authority.** No production deploy, live publication, DNS/account change, destructive migration, paid service, secret change or customer-data migration without separate explicit approval for that exact action.

## Evidence
Use **PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / TODO / WAITING FOR OWNER** accurately. A diagram is not implementation; a PR is not a merge; a merge is not a deployment; a deployment is not proof of correct live behavior.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
**TRUTH BEFORE HYPE · OWNER MERGES.**