

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# Owner Decision — TRTT VoyageHub App and Main Website Boundary

**Owner:** Abu Taher
**Decision date:** 2026-12-14
**Status:** APPROVED DESIGN DIRECTION / IMPLEMENTATION NOT AUTHORIZED
**Related review:** [TheRules PR #185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Decision

1. **Vercel remains a separate TRTT VoyageHub App.** It is a distinct product surface with its own routes, runtime, release lifecycle and operational gates.
2. **The main TRTT Voyage Website remains separate** and is dedicated to **Blog + Docs + Proof**: editorial content, documentation, and verifiable evidence/provenance.
3. The two surfaces may share the TRTT Voyage brand system and verified navigation links. They must not be conflated into one runtime, website identity, repository responsibility or deployment.
4. Existing Blogger Blog/theme responsibilities remain separate from the Vercel VoyageHub App. Cross-links are navigation, not proof of API or data integration.

## Authorization boundary

This decision approves the architecture and design direction only. It does **not** authorize implementation or production changes.

- No merge.
- No deployment or production cutover.
- No publication.
- No Vercel project/configuration/domain/environment change.
- No Blogger theme installation or modification.
- No DNS change.
- No writes to the main Website, Blog, VoyageHub or other target repositories under this decision.

All implementation remains **WAITING FOR SEPARATE OWNER AUTHORIZATION**. Owner review and merge authority remain with Abu Taher.

## Design acceptance implications

- Main Website sitemap and page templates must cover Blog, Docs and Proof.
- VoyageHub sitemap and UI must be specified independently as an App.
- Shared branding must not erase the distinct product roles.
- Public GitHub navigation may link to both destinations only after each destination is verified.
- Existing Vercel deployment errors remain an operational blocker; this decision does not claim the App is live or production-ready.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


## Owner amendment — Vercel design source placement (2026-12-15)

The Owner's later instruction authorizes one narrowly scoped Vercel VoyageHub **design-only source artifact** to be stored in `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website` on a feature branch and delivered through a repository-scoped PR for Owner review.

This is a limited exception to the earlier no-target-write statement in this decision. It does not authorize:
- changing the main website runtime or merging the Vercel app into the Blog + Docs + Proof site;
- changing Vercel project settings, build configuration, environment variables, domains, DNS, billing, routing, production deployment or traffic;
- modifying or installing the live Blogger theme, publishing posts/pages, or changing Blogger settings;
- changing any other repository.

The existing Blogger Diamond Horizon theme freeze remains in force. Vercel VoyageHub remains a separate app/runtime surface. The design file's storage location does not change that ownership boundary.

**Scope:** static design source only · feature branch + PR · no production actions.
**Owner review:** required.
**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**



## Delivery evidence — scoped Vercel design PR (2026-12-15)

The authorized design-only exception was used to open [TRTT-Voyage-Publishing-Website PR #229](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/229), adding exactly one static file: `assets/design/vercel-voyagehub-experience.svg`.

The PR is OPEN and UNMERGED. Its only change is a responsive desktop/mobile design preview. No application runtime, Blogger theme, Vercel project configuration, deployment, DNS or production route was changed. The PR's deploy-preview status is PENDING and browser QA is NOT TESTED. The Owner retains review and merge authority.
