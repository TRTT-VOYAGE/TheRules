

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# TRTT Voyage — Public GitHub, Blog & Vercel Experience Design Blueprin

**Status:** DESIGN BLUEPRINT — OWNER REVIEW REQUIRED
**Owner / final decision-maker:** Abu Taher
**Governance source:** [TheRules](https://github.com/TRTT-VOYAGE/TheRules)
**Review PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Prepared:** 2026-12-14
**Scope:** Public-facing GitHub identity and eligible public repositories, TRTT Voyage Blog/Blogger presentation, and the Vercel-hosted TRTT Voyage website.
**Delivery rule:** Blueprint first. No target-repository edits, theme installation, live publication, Vercel configuration change, deployment, DNS change or production cutover is authorized by this document.

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
> **TRTT VOYAGE — BROTHERHOOD · VISION · INNOVATION · TRUTH**

## 1. Executive design intent

Create one recognizable TRTT Voyage experience across three connected public surfaces without turning them into one application or moving ownership between repositories:

1. **Public GitHub presence:** a coherent, truthful presentation of eligible public repositories, profile surfaces, project READMEs and the public Spider Web discovery experience.
2. **TRTT Voyage Blog:** a readable editorial experience with clear categories, article navigation, source/provenance, SEO metadata and an honest path to relevant TRTT Voyage products.
3. **Vercel-hosted website:** the primary responsive web experience, with clear navigation, editorial discovery, product pathways and evidence-backed status.

The result should feel like one brand family while each surface retains its own purpose, source code, data, runtime, release process and repository ownership. This is a design blueprint, not a claim that the three surfaces have already been redesigned or integrated.

## 2. Source-of-truth hierarchy and reconciled scope

Apply these sources in this order when requirements conflict:

1. The current Owner-approved rules and decisions in **TheRules**.
2. The latest Owner directive and **docs/OWNER-MEMORY-AND-GITHUB-RULES.md**.
3. The canonical **docs/design-system/MASTER.md** for shared visual tokens and TheRules UI constraints.
4. Existing role-specific blueprints and repository-local instructions.
5. This document as the coordinated design plan for the three public surfaces.

### Public GitHub scope and privacy firewall

- The recorded 104-repository non-fork inventory is a historical snapshot of **89 Public and 15 Private** repositories. It is not a current live inventory guarantee.
- This design scope includes only repositories whose current GitHub metadata confirms they are public, owned by the TRTT-VOYAGE account, and eligible under the non-fork/provenance rules.
- **Exclude all private repositories completely** from public lists, diagrams, README navigation, screenshots, search indexes, public registries, metadata, examples and design mockups. Do not reveal private names, URLs, source, relationships or identifying details.
- Exclude forks, upstream mirrors and third-party snapshots from bulk branding. Review them separately for provenance and licence before any proposed reuse.
- Recheck visibility, owner, fork status, archived state and default branch immediately before any future repository-specific work. If uncertain, exclude and mark **NOT VERIFIED**.
- The historical 89-public figure must not be presented as a current verified count without a fresh dated metadata audit.

### Repository sovereignty

- **TheRules:** governance, visual governance references, privacy, licensing and approval rules.
- **GitHub SEO Spider Web:** public repository discovery, safe catalogue and verified public relationship links.
- **Publishing Website:** editorial content, SEO, content lifecycle and publishing handoff; its Vercel-hosted web experience remains within its own product boundary.
- **Blogger Theme Design Center:** Blogger XML theme, widgets, layout, responsive navigation and theme validation.
- **TRTT-CLIENTFLOW:** customer-facing CRM product and customer data; it is a separate product destination, not a blog feature or a data store for the website.
- **DR-DK SOVEREIGN AI OS:** governed orchestration and evidence collection; it does not become the owner of the Blog, website or ClientFlow runtime.

A link between repositories or websites is navigation, not proof of an API, data flow, deployment or automated integration.

### Baseline findings from read-only inspection — 2026-12-14

These findings shape the design and must be resolved or explicitly accepted before any redesign is called ready:

- **Publishing / official domain:** the Publishing Website README identifies www.trttvoyage.com as the official website and describes the main domain as Blogger-managed. A direct live-browser check was not available during this review, so current HTTP behaviour remains **NOT VERIFIED**.
- **Vercel project identity:** the connected Vercel account shows a project named trttvoyage linked to TRTT-Voyage-Publishing-Website. It is a separate project from the Blogger-managed canonical domain; do not present it as the primary site unless the Owner confirms that role.
- **Vercel deployment health:** the project-level live flag is false. The latest production deployment was ERROR, and the five most recent deployment records returned by the account inspection were all ERROR. No production readiness or live Vercel website is claimed. The Vercel project had no confirmed canonical custom domain in the inspected project metadata.
- **Public profile consistency:** the public Founder profile README contains a privacy statement saying private stores are not exposed, while another section contains links labelled as private stores. This is a public-document consistency/privacy-review item. This blueprint deliberately does not repeat those repository identifiers; the profile owner must review the public links before redesign approval.
- **Spider Web freshness:** the public Spider Web README still contains a legacy “13 Repos” description, which conflicts with the newer six-hub / 104-repository governance context. Treat the 104 count as a historical non-fork inventory snapshot (89 public / 15 private), not a current verified public count.
- **Blogger theme source access:** the referenced Blogger Theme Design Center README was not retrievable in this read-only check. Its current visibility, default branch, theme files and instructions are **NOT VERIFIED**. Do not assume it is public or use its contents in public design assets until identity and visibility are confirmed.

These are evidence findings, not authorization to edit the profile, Spider Web, Blogger theme, Publishing Website or Vercel project.

## 3. Shared brand and design language

Use the existing TRTT Voyage identity and canonical design tokens. Do not invent a competing palette or replace a repository's legitimate product identity.

### Core brand anchors

- Cosmic GitOps Crown artwork as the master brand reference, where appropriate and accessible.
- **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
- **BROTHERHOOD · VISION · INNOVATION · TRUTH**
- Truth before hype; clear evidence and lifecycle labels.

### Shared color tokens

| Token | Value | Use |
|---|---|---|
| Royal Navy | #11152D | Core brand canvas |
| Deep Canvas | #0B0E1C | Dark background |
| Gold | #D6A542 | Restrained brand emphasis |
| Rose | #E98BAF | Editorial/identity accent |
| Rosewood | #B77991 | Secondary accent |
| Cyber Cyan | #67E8F9 | Links, active information, focus |
| Sky Blue | #87CEEB | Supporting identity accent |
| Royal Purple | #7851A9 | Innovation accent |
| Peace White | #FFFFFF | Clear surfaces and contrast |
| Kathali Rose Pink | #E8A0BF | Optional family identity accent |
| Piyaji Rose | #C98AA7 | Optional family identity accent |
| Crown Gold | #FFD700 | Rare highlight only |

Use semantic status text alongside color. Green means verified success only. Never communicate PASS/FAIL through color alone.

### Typography and layout baseline

- Use the existing Design System typography direction: Space Grotesk for display and DM Sans for body, subject to availability/licensing and each platform's actual capabilities.
- Comfortable reading size, clear hierarchy, generous whitespace and restrained card use.
- Mobile-first, content-first layouts. Avoid oversized hero graphics that push useful content below the fold.
- Keep shared brand elements consistent, but do not force identical page structures on GitHub, an editorial blog and a product website.

## 4. Surface A — Public GitHub design

### Desired experience

A visitor should quickly understand what TRTT Voyage is, which public projects are real, what each repository owns, how projects relate, and what is currently verified.

### Profile and public entry surfaces

- Present the Owner's public identity and TRTT Voyage mission accurately, without unsupported job titles, product claims, metrics or contribution claims.
- Use one consistent brand header/visual lockup, concise mission statement and clear navigation to the public Spider Web, Blog, website and ClientFlow where those destinations are verified.
- Keep personal profile content, organization identity and product claims distinct; do not imply that every repository is a production product.
- Provide accessible text alternatives for banners and SVGs; keep important information in text, not image-only graphics.

### Eligible public repository README pattern

Each eligible repository gets a tailored README, not a copied template that misstates its role:

1. Compact brand lockup and exact repository name.
2. One-sentence purpose and verified lifecycle status.
3. What exists now / partial / planned.
4. Repository-specific architecture and responsibility boundary.
5. Setup, usage and exact test commands where applicable.
6. Licence, provenance, dependencies, security and contribution notes.
7. Public six-hub navigation where relevant, with the current repository identified.
8. Evidence links, known limitations and next Owner decision.

Archives, experiments, backups and reference-only repositories must remain labelled honestly. Do not make them look like active products for visual consistency.

### Public Spider Web design

- Organize public repositories by verified role/hub and searchable categories.
- Show only verified public repository names and public-safe metadata.
- Show relationship edges only when source, target, relationship type and evidence are recorded. Unknown edges remain **UNKNOWN** or **UNVERIFIED**.
- Separate repository directory coverage from implementation, integration, SEO audit and production status.
- Provide useful filters/search, compact repository cards or rows, visible status labels, last-verified dates and accessible keyboard navigation.
- Do not publish a private-repository inventory or infer a private project from public link patterns.

## 5. Surface B — TRTT Voyage Blog design

### Editorial goals

Make articles easy to discover, read, trust and navigate. Editorial quality and source accuracy take priority over decorative effects or affiliate placement.

### Information architecture

- Clear primary navigation: Home, News/Articles, verified editorial categories, About, Contact and relevant product links.
- Category and tag pages with meaningful descriptions and useful internal links.
- Article page with title, author/editor attribution where known, publication/update dates, category, reading experience, source/provenance notes and related articles.
- Search and archive navigation that work on mobile.
- A restrained footer with policy, contact and verified social/product links.

Only include categories, destinations and business claims supported by the actual editorial catalogue. Do not fabricate author credentials, reviews, ratings, prices or publication dates.

### Article reading experience

- Readable line length, clear heading structure, accessible images and descriptive alt text.
- Distinguish editorial content, sponsored/affiliate links and calls to action.
- Preserve canonical URLs, structured metadata, breadcrumbs and internal linking where supported.
- Avoid intrusive popups, deceptive buttons, excessive ads, layout shift and autoplay.
- Bengali and English content should have clear language metadata and a deliberate translation/review workflow; machine translation must not be presented as human-reviewed unless it is.

### Blogger theme boundary

The Blogger Theme Design Center owns Blogger XML/theme presentation. Theme changes must be prepared and validated separately from editorial content and separately from the Vercel website. A theme file in GitHub is not proof that it is installed or live on Blogger. Preserve the current live theme and posts until the Owner explicitly approves installation/cutover. The 2026-12-14 read-access limitation noted below was superseded on 2026-12-15: the public repository, README, AGENTS.md and Diamond Horizon XML were fetched successfully; source-level inspection counted 20 unique Blogger widget IDs. Live rendering and installation remain NOT TESTED.

## 6. Surface C — Vercel-hosted TRTT Voyage website design

### Role

The Vercel website is the primary web presentation surface for the Publishing Website workstream, subject to live project/repository inspection. It should connect editorial discovery and relevant product journeys without taking ownership of ClientFlow's CRM runtime or Blogger's theme code.

### Page and navigation blueprint

- **Home:** concise TRTT Voyage identity, current editorial highlights, clear pathways into the Blog and verified product destinations.
- **News / Blog index:** searchable/filterable editorial cards with category, date and clear content labels.
- **Article detail:** focused reading layout, metadata, source/provenance, related content and non-deceptive CTA.
- **About:** mission, editorial principles, project boundaries and truthful ownership information.
- **Contact / policies:** only verified contact routes and required privacy/legal pages.
- **ClientFlow pathway:** a clear, accurate product link or CTA when the destination is verified; do not imply CRM functionality runs inside the Publishing Website.
- **Public GitHub / Spider Web pathway:** link to the public project map and relevant repositories without exposing private project data.

### Visual and interaction rules

- Shared TRTT Voyage brand tokens with a surface-specific editorial layout.
- Responsive navigation that remains usable on touch screens and keyboard.
- Clear hierarchy between editorial stories, product promotion and utility navigation.
- Accessible focus states, semantic landmarks, descriptive link text, reduced-motion support and sufficient contrast.
- Optimize image dimensions, font loading, layout stability and page weight.
- Preserve SEO fundamentals: unique titles/descriptions, canonical URLs, indexability, structured data only when accurate, sitemap and robots directives aligned to actual content.

### Vercel operational boundary

Before any future implementation, inspect the actual Vercel project, connected repository, build settings, domains, environment-variable names (never values), deployment logs/status and preview workflow. Resolve the current ERROR deployment state and project live=false condition before any claim of production readiness. Do not change project settings, secrets, DNS, domains, billing, production deployment or traffic routing without separate explicit Owner approval. A GitHub PR or preview deployment is not proof of production correctness.

## 7. Cross-surface journey and navigation contract

Intended public journey:

**Public GitHub / Spider Web → TRTT Voyage Website → Blog Article → relevant verified product or information destination**

The reverse navigation should remain easy: Blog and website footers can link to the public GitHub/Spider Web and About page.

Rules:

- Use canonical HTTPS URLs and verify every destination before publishing a link.
- Label external destinations clearly.
- Do not create a circular maze of links or duplicate the same navigation block everywhere.
- Keep CRM sign-up/customer data flows inside ClientFlow's approved product architecture.
- Do not imply single sign-on, shared database, live API integration or automated publishing unless independently tested.

## 8. Delivery sequence and gates

The overall programme priority remains **ClientFlow → OS-AI → Blog/Publishing**. This design initiative coordinates the public-facing design surfaces; it does not silently reorder product delivery priority.

| Phase | Work | Required output | Gate |
|---|---|---|---|
| 0 — Baseline | Verify public repository eligibility, live site identity, Blog platform/theme, Vercel project association and existing design assets | Dated inventory and source/evidence map | Unknown ownership or visibility = BLOCKED |
| 1 — Brand system | Reconcile tokens, logo/brand assets, typography, spacing, status labels and accessibility rules | Shared brand contract with per-surface adaptations | TheRules design-system alignment |
| 2 — GitHub public UX | Profile/entry design, eligible README pattern, Spider Web information architecture and privacy review | Public GitHub design spec and sample layouts | Private/fork exclusion proven |
| 3 — Blog UX | Navigation, category/archive, article template, language and editorial labels | Blog information architecture and responsive wireframe/spec | Publishing and Blogger ownership clear |
| 4 — Vercel UX | Sitemap, page templates, content/product journeys, responsive and SEO requirements | Vercel website design spec and page inventory | Connected repository/project verified |
| 5 — Cross-surface QA | Link integrity, responsive, keyboard, contrast, content accuracy, SEO and privacy review | Test matrix and defect list | No unresolved critical/high issue |
| 6 — Owner decision | Review design options, scope, priorities and any implementation boundary | Owner decision record | WAITING FOR OWNER before target-repo changes |
| 7 — Implementation (separate authorization) | Scoped work in each owning repository | Separate repository-specific PRs and evidence | No cross-repository PR fiction; Owner merges |

## 9. Acceptance criteria — what “design complete” means

A design package may be called **DESIGN REVIEW READY** only when all applicable criteria below have inspectable artifacts:

| ID | Acceptance criterion | Evidence required |
|---|---|---|
| D-01 | Public-only GitHub scope | Dated metadata snapshot; every included repository confirmed public and eligible |
| D-02 | Private-repository privacy | Explicit exclusion check for public pages, screenshots, diagrams, registries and links; resolve private-labelled link inconsistency in public profile README |
| D-03 | Repository sovereignty | Responsibility map for GitHub discovery, Publishing, Blogger theme, ClientFlow and OS-AI |
| D-04 | Shared brand consistency | Token/asset references to TheRules design system; no competing palette |
| D-05 | GitHub UX | Profile/entry, README pattern and Spider Web information architecture |
| D-06 | Blog UX | Sitemap, navigation, category/archive and article-page specification |
| D-07 | Vercel UX | Verified project/repository association, actual route inventory, intended product role, deployment baseline and page-template specification |
| D-08 | Cross-surface journeys | Canonical link map and no unsupported integration claims |
| D-09 | Responsive design | Layout specifications and QA at 360, 390, 768, 1024 and 1440 px |
| D-10 | Accessibility | Keyboard, focus, semantic structure, contrast, alt text and reduced-motion review |
| D-11 | Content and SEO | Metadata, canonical/indexability, language, provenance and content accuracy checks |
| D-12 | Operational safety | No unauthorized target-repo write, theme installation, publication, Vercel setting change or deployment |
| D-13 | Owner approval | Explicit Owner decision recorded before implementation |
| D-14 | Read-back and evidence | Exact document/design artifact paths, commit SHA, checks and review status |

A criterion without its evidence is **NOT TESTED**, **NOT VERIFIED**, **BLOCKED** or **TODO** as appropriate—not PASS.

## 10. Trigger and status mapping

- Existing **T-85 — Publishing Website Trigger Instruction Reconciliation** is limited to reconciling Publishing Website instructions and conflicts. It is **not** the complete GitHub + Blog + Vercel visual-design trigger.
- This document does not invent a new T-number or WU ID. A canonical Programme Trigger / Child Work Unit assignment must be reconciled against the authoritative current ledger before work is counted.
- Current status of this document: **BLUEPRINT DRAFTED / OWNER REVIEW REQUIRED**.
- GitHub read-back of this document and PR checks must be recorded after it is added to the review branch.
- No target surface is claimed redesigned, tested, deployed, published or live by this blueprint.

## 11. Risks and explicit non-goals

- **Privacy leakage:** mitigated by public-visibility checks and complete private-repository exclusion; the existing public profile README has a private-labelled-link consistency issue requiring Owner review.
- **Brand flattening:** mitigated by shared tokens plus repository-specific identity and layouts.
- **Ownership drift:** mitigated by explicit responsibility map and repository-local implementation.
- **False integration claims:** mitigated by requiring interface/runtime evidence for every claimed connection.
- **Vercel readiness:** current project live flag is false and recent production deployments are ERROR; resolve and verify before presenting it as live.
- **Live-site disruption:** mitigated by preview-first review and separate Owner approval for production changes.
- **Scope inflation:** no migration, code copy, new SaaS feature, paid service, deployment, DNS, account-setting change or content publication is included.

## 12. Owner decision record

**Decision required:** approve, revise or reject the proposed coordinated design direction and phase order.

**Owner:** Abu Taher
**Decision:** WAITING FOR OWNER
**Date:** NOT RECORDED
**Approved implementation scope:** NONE — separate authorization required

---

## References

- [TheRules — canonical governance](https://github.com/TRTT-VOYAGE/TheRules)
- [Owner Memory & GitHub Rules](OWNER-MEMORY-AND-GITHUB-RULES.md)
- [Owner Directive — 1,000,000 Integrated Triggers](OWNER-DIRECTIVE-500000-INTEGRATED-PROGRAM-2026-12-13.md)
- [Design System Master](design-system/MASTER.md)
- [104-Repository Six-Hub GitOps Blueprint](104-REPOSITORY-SIX-HUB-GITOPS-BLUEPRINT.md)
- [104-Repository Spider Web Execution Contract](104-REPOSITORY-SPIDER-WEB-EXECUTION-CONTRACT.md)
- [Cosmic GitOps Crown Brand Adoption Blueprint](TRTT-VOYAGE-COSMIC-GITOPS-CROWN-104-REPOSITORY-BRAND-ADOPTION-BLUEPRINT.md)
- [Cosmic Falcon Diamond — One Engine / 104 Page Experience Blueprint](COSMIC-FALCON-DIAMOND-104-PAGES-ENGINE-BLUEPRINT-2026-12-14.md)
- [Cosmic Falcon Diamond master SVG](../assets/brand/cosmic-falcon-diamond-engine.svg)

**TRUTH BEFORE HYPE · OWNER REVIEWS AND MERGES.**


## 13. Owner amendment — three-surface delivery and Vercel design placement (2026-12-15)

The Owner clarified that the Trigger programme coordinates **one governed programme across three presentation surfaces**. These are not three separate Trigger counters and do not multiply the Child Work Unit count.

### Canonical surface boundaries

1. **GitHub:** governance, source repositories, public project identity, evidence and Owner-reviewed PR workflow.
2. **Blog/Blogger:** the Blogger Theme Design Center owns Blogger XML, widgets, layout and Blogger-specific validation. The current Diamond Horizon theme candidate remains frozen for the Owner's first live installation; no new theme, widget change, live page/layout change or theme installation is included in this design update.
3. **Vercel VoyageHub App:** a separate application surface with its own routes, runtime, release lifecycle and operational gates. It is not the Blogger theme and is not the main Blog + Docs + Proof website.

The 2026-12-14 Owner decision remains authoritative: the main TRTT Voyage Website is **Blog + Docs + Proof**; Vercel VoyageHub is a separate app. The Owner's 2026-12-15 direction authorizes the Vercel design source artifact to be stored in `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`. Repository placement is for design-source custody and review only; it does not merge product/runtime ownership.

### Vercel baseline refresh

The connected Vercel project `trttvoyage` is linked to the Publishing Website repository and reports `live=false` on the Hobby plan. The latest observed production deployment failed with `exceeded_serverless_functions_per_deployment`. The build itself completed; the Vercel patch-build stage rejected the deployment because the repository contains 13 API entrypoint files while the returned Hobby limit is 12. This is an operational architecture/plan-limit blocker, not a design failure.

No paid upgrade is proposed. No Vercel setting, environment variable, domain, DNS, production route, deployment or traffic configuration is changed. Any future function consolidation requires a separate route-by-route compatibility/security/test plan and Owner authorization.

### Design deliverable boundary

- The Vercel design preview is a **static, reviewable source artifact** stored in the Publishing Website repository.
- It must use the approved TRTT palette, be mobile-first, accessible, and label all nonfunctional controls as preview-only.
- It must not imply live flight search, prices, bookings, CRM access, authentication, or data integrations without runtime evidence.
- The main website's Blog + Docs + Proof navigation remains separate from the VoyageHub App's product navigation.
- The Blogger theme remains unchanged; its existing Diamond Horizon source and current-theme freeze are preserved.
- A GitHub PR or static preview is not a Vercel deployment or production acceptance.

### T-1 evidence mapping

The refreshed GitHub, Blogger and Vercel observations are recorded in [the T-1 baseline audit](T1-SIX-REPOSITORY-BASELINE-AUDIT-2026-12-14.md). The design source artifact must be reviewed in its own repository-scoped PR. All responsive browser QA, actual Blogger rendering, Vercel deployment recovery and production cutover remain **NOT TESTED / NOT AUTHORIZED**.



## 14. Owner-directed Vercel design artifact — delivery evidence (2026-12-15)

The Owner's narrow design-source authorization has been used:

- [Publishing Website PR #229](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/229)
- Source: `assets/design/vercel-voyagehub-experience.svg`
- Feature branch: `design/vercel-voyagehub-experience-2026-12-15`
- Head: `2300cd529a835fab61de21b56fd1a073fffd0bb6`
- Exactly one file changed; static SVG only.
- PR status: OPEN / UNMERGED; Netlify deploy-preview context PENDING; browser rendering and full XML validation NOT TESTED.

The SVG shows the separate VoyageHub App in desktop and mobile layouts, with a Live Diamond motif and reduced-motion handling. It labels the app as a design preview and does not claim that search, booking, data integrations or deployment are live.

This artifact is stored in the Publishing Website repository because the Owner explicitly requested that placement. The runtime/product boundary remains unchanged: main website = Blog + Docs + Proof; Vercel VoyageHub = separate app; Blogger XML = separate theme repository. No production code, Blogger theme, Vercel settings, DNS, domain, deployment or publication changed.
