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
