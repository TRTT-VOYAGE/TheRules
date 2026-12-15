# English Technical Canonical Standard & Public Localization Policy

**Status:** Canonical language policy  
**Owner:** Abu Taher  
**Applies to:** TheRules governance, engineering documentation and public-facing TRTT Voyage surfaces.

## 1. Canonical technical language

English is the canonical language for TheRules and maintained engineering/governance material. Use clear, professional, internationally understandable English for:

- Governance, policies, architecture, technical specifications and operating procedures.
- Agent instructions, prompts, contracts, API documentation and source comments.
- Issues, pull requests, review comments, commit messages and engineering records.
- Canonical product requirements, security/privacy controls and evidence reports.

A single English technical source of truth reduces ambiguity in engineering, security, legal review and cross-repository maintenance.

## 2. Required public-facing languages

The Owner-approved public language baseline is:

1. English (en) — international and canonical reference.
2. Bangla (bn) — Bengali-language audience and community.
3. Italian (it) — local and professional audience in Italy.

This policy supersedes any interpretation of the earlier English-only rule that would prohibit localized public-facing pages. It does not require translating every source file, test fixture, commit, code comment or historical record.

## 3. Where localization is expected

According to audience and product readiness, provide reviewed English, Bangla and Italian versions for:

- Owner profile and public contact/support instructions.
- Main website navigation and important landing pages.
- ClientFlow product overview, onboarding and customer help.
- Service descriptions, pricing/plan explanations and commercial disclosures.
- High-value blog articles, guides and major product announcements.
- Privacy, refund, cancellation and other customer-facing legal text after competent review.

Do not mechanically translate all repositories or all historical content before core customer journeys are usable.

## 4. Translation quality and consistency

- Preserve technical meaning, ethical principles, product limitations, legal meaning, attribution and historical context.
- Machine translation may create a draft but is not evidence of human review.
- Record localization status as DRAFT, MACHINE-TRANSLATED, REVIEWED or NOT AVAILABLE.
- Obtain competent review for legal, financial, safety, privacy and contractual text before publication.
- Do not silently omit warnings, pricing details, eligibility limits, affiliate disclosures or commercial terms in any language.
- Keep prices, billing intervals, product status, support promises and cancellation terms consistent across language versions.
- Use correct language metadata (lang="en", lang="bn", lang="it") and appropriate canonical/hreflang relationships for separate localized URLs.
- Use a visible text language selector (English / বাংলা / Italiano); do not rely on flags alone.
- Preserve Unicode, Bengali typography, Italian accents, keyboard access and mobile readability.

## 5. Optional additional languages

Spanish, French, Arabic or other languages may be added when audience demand, competent review capacity and ongoing maintenance are available. Additional languages are optional and must not delay the required English, Bangla and Italian baseline.

## 6. Permitted technical exceptions

This policy does not require translating:

- Product names, personal names, organization names, trademarks, URLs, file paths, identifiers, API names or source-code symbols.
- Third-party content that must remain verbatim under its licence, attribution requirements or legal obligations. Identify such content clearly.
- Test fixtures whose purpose explicitly requires multilingual or Unicode input.
- Historical records outside the approved migration scope. Preserve provenance and do not silently rewrite history.

## 7. Contribution and publication checks

Before publishing a language-related change:

1. Keep the canonical technical text in English.
2. Verify localized public copy against the current English source.
3. Check terminology, meaning, accessibility, Unicode rendering and mobile layout.
4. Verify that commercial, privacy and safety disclosures remain present in each language.
5. Mark translation review status honestly.
6. Read back changed files and inspect the complete diff.
7. Do not claim a repository-wide localization audit unless every applicable surface has been inspected.

## 8. Scope and evidence boundary

This policy defines the language target; it does not certify that any site, article or product is already translated. Report each language and page independently as PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED or TODO.

**ENGLISH TECHNICAL SOURCE OF TRUTH · ENGLISH + BANGLA + ITALIAN PUBLIC EXPERIENCE**

**TRTT Voyage — Abu Taher**
