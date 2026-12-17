

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# 104-Public Repository Owner Presence & Website Rollout Plan

**Owner:** Abu Taher · TRTT Voyage
**Prepared:** 2026-12-15
**Governance PR:** [TheRules PR #185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Related merged policy:** [Owner Builder Presence & Ethical Monetization Standard](OWNER-BUILDER-PUBLIC-PRESENCE-AND-ETHICAL-MONETIZATION-STANDARD-2026-12-15.md)
**Related language policy:** [English Technical Source & Multilingual Public Policy](INTERNATIONAL-ENGLISH-ONLY-STANDARD.md)

## 1. Purpose

Create a consistent, polished and truthful way for visitors to recognize Abu Taher as the TRTT Voyage Builder, discover the relevant project, and reach the canonical Owner profile/contact destination.

This plan governs presentation. It does not claim that every repository has a website, that every repository is public, or that any page has already been updated or deployed.

## 2. Scope and privacy

The historical portfolio inventory is 104 non-fork repositories: 89 public and 15 private in the 2026-12-14 snapshot. This is a dated baseline, not a live count.

- Re-inventory repository visibility and status immediately before any rollout.
- Only repositories verified as public at rollout time may be included in public-facing work.
- Private repositories are excluded completely: no names, URLs, source, metadata, diagrams, links, screenshots, dependency edges or status records in public artifacts.
- Do not turn a private repository public as part of this plan.
- A public repository does not automatically need a GitHub Pages website. Use its README as the default project landing surface unless a dedicated website has a clear purpose.
- A repository that is a fork, upstream mirror, third-party snapshot or reference archive must preserve accurate provenance. Never use an Owner-authored claim unless verified.

## 3. Default presentation pattern

Use a compact, consistent identity system without making every repository look like the same product.

### 3.1 GitHub README

**Default placement: a small Owner / project footer at the bottom of the README.** This keeps technical identity and setup instructions first while making the Builder and contact path easy to find.

Suggested pattern (adapt labels to the actual repository role):

> **Built and maintained by Abu Taher · TRTT Voyage**
> [Owner Profile & Contact](https://github.com/TRTT-VOYAGE/ABU-TAHER) · [TRTT Voyage](https://trttvoyage.com) · [TheRules](https://github.com/TRTT-VOYAGE/TheRules)

Use the wording that matches provenance:
- **Created by** only when original authorship is verified.
- **Built and maintained by** only when both claims are accurate.
- **Maintained by** for a project the Owner maintains but did not originate.
- **Contributed by** for a contribution rather than project ownership.
- **Fork of / Upstream** for forks and upstream projects, with the original source clearly identified.
- **Reference only / Archived** where that is the actual status.

Do not insert a promotional footer into third-party forks or repositories where the Owner has no right to change the content. Use a neutral attribution/maintainer note only where permitted by licence and repository policy.

### 3.2 GitHub Pages and product websites

For an existing, verified, Owner-controlled project website:
- Use a compact Builder identity link in the About/author area or top navigation only if it fits the design.
- Include a consistent footer with project identity, source repository, Owner Profile & Contact, language selector where localized, and relevant privacy/legal links.
- Product sites should lead with the product and customer value. Do not let a portfolio banner obscure the product.
- Keep the Owner contact destination canonical; do not copy wallet identifiers into every site.
- Do not create a new Pages site solely to satisfy a portfolio count.
- Apply the detailed [104-Repository Website Owner Presence & Contact Display Standard](104-REPOSITORY-WEBSITE-OWNER-PRESENCE-STANDARD.md) for header/About placement, optional banner, footer structure, semantic contact links, language states, accessibility, mobile behavior and acceptance evidence.

Do not change Pages settings, domains, DNS, hosting, production routing or deployment configuration under this documentation plan. Those require separate explicit authorization.

## 4. Canonical Owner profile destination

Use the Owner-controlled profile repository as the central contact and identity hub:

https://github.com/TRTT-VOYAGE/ABU-TAHER

The profile page should contain only current, Owner-approved public details and should be checked before rollout. Its contact area may link to verified LinkedIn, Facebook, Pinterest, CodePen, email, personal WhatsApp, personal Telegram and Buy Me a Coffee destinations.

- Use the profile as the single source for current contact details.
- README and website footers link to the profile rather than copying phone numbers or payment identifiers.
- bKash/Nagad details, if still explicitly approved for public display, belong only on the canonical Owner-controlled support/contact page.
- Label each channel clearly (professional enquiry, personal messaging, sponsorship/support, or payment).
- Never ask for PINs, OTPs, passwords or payment credentials.
- Do not invent direct payment URLs or imply a charitable/tax-deductible status without verified legal basis.
- If a link is broken, ownership is uncertain or the Owner withdraws publication approval, omit it until corrected.

## 5. Multilingual presentation

Public-facing pages use the approved baseline:
- English (en) — canonical technical reference and international presentation.
- Bangla (bn) — Bengali audience.
- Italian (it) — Italy/local audience.

Apply localization first to the canonical Owner profile, primary product landing pages, main website navigation, contact/support instructions and high-value articles. A language switcher uses text labels: **English · বাংলা · Italiano**.

Do not translate every README, source file, code comment, API name or historical record mechanically. Repository README language should follow its audience and purpose; technical terms and canonical code documentation remain clear and consistent. Mark translation as draft or reviewed honestly. Legal, billing, privacy and contractual copy needs competent review before publication.

Optional languages may be added when audience demand and review capacity support ongoing maintenance.

## 6. Design and quality requirements

- Follow TheRules' existing TRTT Voyage design tokens and approved Diamond artwork. Do not introduce a competing palette or replace protected Diamond assets.
- Preserve each repository's own name, purpose, architecture, provenance and visual identity.
- Use semantic HTML, accessible contrast, keyboard focus, descriptive link text, meaningful image alt text and responsive mobile layouts.
- Keep the footer compact and low-distraction. Do not add fake badges, counters, customer logos, testimonials, revenue figures or unverified “live” claims.
- Verify every link and image target before calling the presentation ready.
- Respect reduced-motion settings and low-bandwidth/mobile use.
- Avoid adding frameworks, analytics trackers, dependencies or build systems just for a footer.

## 7. Repository-specific rollout workflow

1. Revalidate the public repository inventory and filter private repositories before generating a target list.
2. Inspect each candidate repository's README, licence, fork/upstream status, authorship, current website/Pages configuration and existing open PRs.
3. Classify it as Product/Service, Active Engineering Project, Learning/Experiment, Archive/Reference or Private/Restricted.
4. Decide whether the correct surface is README only, an existing website, or no change.
5. Prepare a repository-specific preview/diff and provenance wording.
6. Group only tightly related changes within that one repository's PR.
7. Run Markdown/link/image and relevant project checks; read back the changed files.
8. Open a PR in that repository and wait for Owner review/merge.
9. Verify the merged file and, only where a deployment was separately authorized, verify the live URL and key user journey.

One repository's PR cannot change another repository. TheRules PR #185 defines the shared standard; it does not itself edit 89 READMEs or deploy 89 websites.

## 8. Rollout waves

### Wave A — Canonical destination
Prepare and verify the ABU-TAHER profile as the canonical Owner identity/contact page. Check all public links, content, mobile rendering and language states. No wallet/payment details are copied elsewhere.

### Wave B — Six core hubs
Prepare the six designated hubs according to their actual responsibilities:
1. DR-DK-SOVEREIGN-AI-OS — Factory / governed engineering.
2. TRTT-CLIENTFLOW — CRM SaaS product.
3. TRTT-Voyage-Publishing-Website — Publishing and canonical website.
4. Blogger Theme Design Center — presentation/theme.
5. GitHub-SEO-Spider-Web- — public discovery.
6. TheRules — governance.

The hub list is a responsibility map, not blanket write permission. Each repository retains its own PR and Owner review.

### Wave C — Remaining verified public repositories
Apply only the appropriate README footer or existing-site footer to each verified public repository, in small reviewable repository-specific PRs. Skip empty repositories, archived/reference projects where promotional presentation is misleading, third-party forks without permission, and repositories whose provenance or rights are unclear.

### Wave D — Blog and language expansion
Apply the same identity/contact architecture to the canonical TRTT Voyage website/blog, then localize high-value customer-facing pages into English, Bangla and Italian. Preserve editorial approval and attribution.

## 9. Evidence and reporting

Track each repository separately with:
- Repository URL, visibility and default branch SHA at inspection time.
- Presentation tier and provenance classification.
- Target surface and exact path.
- Owner attribution wording and canonical profile link.
- PR URL, branch, commit and read-back result.
- Markdown/link/image/accessibility checks actually run.
- Language state and review status.
- Existing website URL and live verification only if authorized and tested.
- Risks, skipped checks and next Owner decision.

Use: PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / TODO / WAITING FOR OWNER.

Do not report “104 pages live” unless 104 separate live destinations were verified. Report the actual counts for inventory, public eligible repositories, PRs opened, PRs merged, pages deployed and live URLs verified as separate measures.

## 10. Owner authorization and explicit boundaries

The Owner's 2026-12-15 instruction authorizes a **presentation-only rollout** across repositories that are reverified as public immediately before work. The permitted change class is limited to a compact, provenance-accurate Owner/project identity footer in the README and, where an existing Owner-controlled website already exists, a compact identity/contact footer or About link. Each repository still receives its own inspected feature branch and PR; this is not one cross-repository PR.

This authorization does not permit:
- Any write to private repositories or disclosure of private repository information.
- New GitHub Pages activation, hosting changes, DNS/domain changes, deployment or production publication.
- Changes to licences, forks, upstream code, repository names or visibility.
- Copying contact or payment identifiers into every repository.
- Paid hosting, analytics, APIs, ads or third-party services.
- Automatic merging, release or production rollout.

Skip empty, archived, third-party, provenance-unclear or otherwise unsuitable repositories. Reconcile existing open PRs and preserve existing work before any write. The Owner reviews and merges each repository's PR. Production and live publication require separate authorization.

**TRTT VOYAGE · ABU TAHER · DIAMOND KING**
**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
