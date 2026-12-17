

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# 104-Repository Website Owner Presence & Contact Display Standard

**Status:** Governance standard proposed for Owner review in TheRules PR #185.
**Owner:** Abu Taher · TRTT Voyage
**Applies to:** Existing, verified-public, Owner-controlled websites in the TRTT Voyage portfolio.
**Does not claim:** That every repository has a website, that every website is live, or that this standard deploys changes.

## 1. Purpose

Provide one reusable, accessible and mobile-first pattern so visitors can identify the real project, understand the Owner/maintainer relationship, and reach the canonical Owner information/contact page without turning every project website into the same promotional template.

This standard complements:
- [Owner Builder Presence & Ethical Monetization Standard](OWNER-BUILDER-PUBLIC-PRESENCE-AND-ETHICAL-MONETIZATION-STANDARD-2026-12-15.md)
- [104-Public Repository Owner Presence & Website Rollout Plan](104-PUBLIC-PRESENCE-AND-README-ROLLOUT-PLAN-2026-12-15.md)
- [104-Repository Operational README Standard](104-REPOSITORY-OPERATIONAL-README-STANDARD.md)

## 2. Eligibility and portfolio boundary

Before any website change:
1. Recheck that the repository is currently public.
2. Confirm repository ownership/control, site ownership, source repository, deployment destination and applicable licence/provenance.
3. Confirm an existing website actually exists and is controlled by TRTT Voyage / the Owner.
4. Inspect the current design system, navigation, footer, language support, mobile behavior and existing contact routes.
5. Check open PRs and preserve existing work.

The 104-repository figure is a dated inventory snapshot, not a count of public websites. The 2026-12-14 snapshot recorded 89 public and 15 private repositories; revalidate before rollout. **All private repositories and private website destinations are excluded completely** from public lists, assets, screenshots, diagrams, metadata and rollout reporting.

A public repository with no existing website remains README-only unless a separately approved product decision justifies a website. Do not create GitHub Pages, hosting, domains or websites merely to meet an inventory number.

## 3. Canonical display pattern

Use the following hierarchy, adapting to each site's actual role and existing design. Do not force identical layouts or replace a product's own identity.

### 3.1 Header / navigation

- Keep the product or project name and primary user task first.
- Add a small **About the Builder** or **Owner** text link in the About/author area or secondary navigation when appropriate.
- Include a clearly labelled **Social Connect** entry in the desktop header navigation. It opens the complete approved public channel directory; keep the product's primary action ahead of social links.
- The same **Social Connect** entry and complete destination set must also appear inside the mobile/compact navigation menu. Do not hide channels on small screens or require hover.
- Keep expandable menus keyboard accessible, touch-friendly and usable on narrow mobile screens.

### 3.2 Hero / identity banner (optional)

- Use a banner only where it adds context and fits the page hierarchy.
- State the human relationship accurately, for example: **Built and maintained by Abu Taher · TRTT Voyage**, **Maintained by**, or **Contributed by**, according to verified provenance.
- The banner may link to the canonical Owner profile, but the banner image itself is decorative/identity media; do not rely on text embedded in an image as the only source of information.
- Supply meaningful alt text when informative; use empty alt text when the adjacent text already conveys the same information.
- Prefer optimized, responsive SVG or raster assets. Avoid external scripts, tracking pixels, embedded forms, or remote executable content inside SVG.
- Preserve the repository's existing Diamond artwork and its actual visual identity.

### 3.3 Diamond identity placement

- Where an approved Diamond emblem/artwork is already part of the site's identity area, place the **Social Connect** block directly underneath that Diamond artwork.
- The Diamond remains the visual identity anchor; Social Connect follows beneath it as the contact/navigation layer.
- Do not replace, redraw, obscure or claim ownership of protected or repository-specific Diamond/Falcon artwork. Adapt only with verified provenance and permission.
- Keep the Owner and AI assistant identities distinct: the Diamond King assistant-builder identity must not be presented as the human Owner Ashes King.

### 3.4 Footer

Where suitable, include a compact footer containing:
- The current product/project name and its canonical source repository.
- Accurate Owner/maintainer attribution.
- **Owner Info / Contact** link to the canonical profile: https://github.com/TRTT-VOYAGE/ABU-TAHER
- TheRules governance link: https://github.com/TRTT-VOYAGE/TheRules
- A **Social Connect** footer group containing the same approved public channel destinations used in the desktop and mobile menus.
- A language selector only for languages actually available and reviewed.
- Relevant privacy, terms, accessibility or support links where they exist.

Keep the footer visually quiet. The footer Social Connect group is a useful repeated access point, not a replacement for the header/mobile menu or Diamond-underlay placement.

## 4. Contact buttons and link behavior

Use ordinary semantic links (HTML anchors) with descriptive labels. A link styled as a button must still be a real link, work with keyboard and touch, and have a visible focus state.

Recommended canonical actions:
- **Owner Info** → https://github.com/TRTT-VOYAGE/ABU-TAHER
- **Contact** → the contact section/page on the canonical Owner profile, using a verified in-page or page URL.
- **TRTT Voyage** → https://trttvoyage.com
- **TheRules** → https://github.com/TRTT-VOYAGE/TheRules

Approved public channel destinations for the Social Connect directory:
- **LinkedIn** → https://www.linkedin.com/in/trttvoyage787950/
- **Facebook** → https://www.facebook.com/profile.php?id=61595319351601
- **Pinterest** → https://pin.it/6HmlpBGuS
- **Telegram** → https://t.me/TRTTVoyage
- **Telegram News** → https://t.me/trttnews24bd
- **WhatsApp Channel** → https://whatsapp.com/channel/0029Vb8co9VDeONEz0B5e51M
- **Email** → mailto:engrtaher2017@gmail.com

Use the same approved destination set in desktop header, mobile navigation, the block directly beneath the Diamond artwork, and footer menus, subject to the site's actual audience and relevance. Do not silently omit a destination from one surface while claiming a complete, consistent directory. Do not copy personal phone numbers, wallet/payment identifiers, private addresses or raw contact details into every repository or website. Do not invent direct payment URLs or expose credentials, OTPs, PINs or account secrets.

Behavior requirements:
- Links open the intended destination and have clear labels; do not use ambiguous labels such as "Click here".
- External links may open a new tab only with an appropriate indication and safe rel attributes.
- Email links use a verified mailto destination; messaging links use verified canonical destinations.
- If a contact destination is unavailable, broken or approval is withdrawn, omit it or route to the canonical profile rather than showing a dead button.
- Do not use JavaScript-only click handlers where a normal anchor can perform the action.
- Do not promise that a button sends a message, submits a form or processes payment unless that exact flow is implemented and tested.

## 5. Languages

The public-facing baseline is English, Bangla and Italian, subject to the actual site's audience and reviewed translations.

- Display language choices as **English · বাংলা · Italiano** only when corresponding pages exist.
- Preserve the user's selected language across navigation where technically supported.
- Do not show a language switcher that points to missing, machine-only or unreviewed pages.
- Keep code, API identifiers and canonical technical source documentation in clear English.
- Legal, billing, privacy and contractual translations require competent review before publication.

## 6. Accessibility, mobile and performance

- Use semantic landmarks and headings in logical order.
- Ensure all navigation and contact actions work by keyboard and touch.
- Provide visible focus indicators, descriptive link text, accessible names and sufficient contrast.
- Ensure button/link targets are comfortably tappable on mobile.
- Test at narrow phone widths; prevent horizontal overflow and clipped menus.
- Respect reduced-motion preferences; do not make contact information depend on hover.
- Optimize banner dimensions and formats; lazy-load non-critical imagery where appropriate.
- Avoid adding frameworks, trackers, fonts, analytics or third-party scripts solely for Owner presence.
- Do not claim WCAG conformance or a performance score without a named, executed audit.

## 7. Repository-specific rollout contract

The TheRules standard is a shared blueprint; it does not edit or deploy all portfolio websites.

For each eligible repository:
1. Create a repository-specific inspection record with visibility, ownership, provenance, licence, existing website URL and current branch/PR state.
2. Decide whether the appropriate target is an existing website, README only, or no change.
3. Prepare a repository-specific preview and explain the placement of Owner Info/Contact links.
4. Make changes only in the repository that owns the website source.
5. Use one focused feature branch and one repository-specific PR; do not combine multiple repositories into one PR.
6. Run the available build, link, accessibility, responsive and project-specific checks; record exactly what ran.
7. Read back the changed files and inspect the rendered preview where available.
8. Wait for Owner review and merge.
9. Verify live behavior only after a separately authorized deployment and successful live read-back.

Skip empty, archived, third-party, forked without permission, reference-only, provenance-unclear or non-Owner-controlled sites. Preserve upstream attribution and licence obligations.

## 8. Explicit authorization boundaries

This standard defines presentation requirements only. It does not itself authorize or perform:
- Changes to private repositories or private websites.
- GitHub Pages activation, hosting/provider changes, DNS/domain/routing changes.
- Deployment, production publication or release.
- Licence, visibility, repository-name, permission or branch-protection changes.
- Payment, billing, donations, ads, analytics or paid third-party services.
- Cross-repository automation, external account changes or customer-data processing.
- Automatic merge or release.

Any such action requires separate, explicit Owner authorization for the relevant repository and action. The Owner reviews and merges every repository-specific PR.

## 9. Acceptance evidence

For each website rollout PR, record:
- Repository URL, current visibility and source/default branch.
- Website URL and evidence that it is Owner-controlled.
- Provenance/attribution decision and target page/component.
- Exact changed files, branch, commit and PR.
- Contact destinations verified and omitted links explained.
- Languages actually available and translation review status.
- Accessibility, responsive, link, build and rendering checks actually run.
- Checks not run, known limitations and remaining blockers.
- Owner review/merge status.
- Live URL verification only when deployment was separately authorized.

Use the evidence vocabulary: **PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / TODO / WAITING FOR OWNER**.

A standard is not an implementation. A PR is not a merge. A merge is not a deployment. A deployment is not proof of correct links or a usable website until the live journey is tested.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 10. Human Owner and AI assistant identity boundary

The public identity of this project must always distinguish the human Owner from the AI assistant persona. These names are complementary, not interchangeable:

- **ABU TAHER — ASHES KING:** the human Founder/Owner of TRTT Voyage; retains ownership, authority, judgment and final approval. The Owner reviews and merges pull requests.
- **DIAMOND KING:** the name/persona assigned to the AI assistant-builder. It may be used as an assistant identity or creative visual motif, but it is not a human identity, repository owner, founder, legal representative or independent approver.
- The Diamond King diamond/emblem represents the assistant-builder identity. It does not replace, take, borrow or claim the Owner's Ashes King identity, crown or ownership.
- Keep attribution explicit in relevant previews and public-facing materials: **Human Owner: Abu Taher · Ashes King**; **AI assistant-builder: Diamond King**.
- Preserve each repository's own product identity and existing Diamond/Falcon artwork. Do not impose this identity treatment on third-party or forked projects without verified permission and provenance.
- Never imply that the AI owns, controls, merges, deploys or independently approves the Owner's repositories. Use the operating principle: **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

This identity rule is a governance/display requirement. It does not authorize changes to any other repository, website, account, deployment or external service. Each eligible public repository still requires its own inspection and repository-specific PR, followed by Owner review and merge.
