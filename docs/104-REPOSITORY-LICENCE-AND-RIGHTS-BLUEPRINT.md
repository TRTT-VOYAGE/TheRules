# 104-Repository Licence & Rights Blueprint

**Status:** PROPOSED POLICY BLUEPRINT — OWNER REVIEW REQUIRED  
**Owner:** Abu Taher  
**Governance source:** TheRules README and GitHub Usage Policy  
**Portfolio planning baseline:** 104 repositories; the latest Owner-stated planning figure is 19 Private repositories. A prior GitHub metadata snapshot recorded 104 repositories marked `fork:false`, with 89 Public and 15 Private. These are different-time snapshots and must not be presented as one reconciled live count.  
**Core-code constraint:** no more than six designated core-code repositories, subject to live inventory and Owner confirmation.  
**Prepared:** 2026-12-13

## 1. Purpose

This blueprint defines how licence and intellectual-property status will be recorded across the 104-repository portfolio without creating unnecessary licensing work.

The goal is to preserve valid existing licences, respect upstream creators, protect original TRTT Voyage product code where the Owner chooses to do so, and avoid bulk licence changes. This is a planning and governance document—not a legal opinion, a live audit of all 104 repositories, or permission to change repository files or visibility.

## 2. Owner's current direction

1. Keep a valid existing licence in place. Do not replace it merely for consistency.
2. Do not spend time adding a new licence to every repository.
3. Treat the six-or-fewer designated core-code repositories as a gradual, separately reviewed rights-protection workstream.
4. Keep the 19 Owner-reported Private repositories private; do not expose their names, URLs, source, business details or dependencies in this public blueprint.
5. Preserve every upstream licence, copyright notice, attribution and required source disclosure in Fork repositories.
6. No bulk licence insertion, replacement, relicensing, repository visibility change or code migration is authorized by this blueprint.

## 3. Portfolio classification

Each repository receives exactly one primary licence-status classification after its actual repository metadata and files are inspected.

| Classification | Meaning | Required action |
|---|---|---|
| EXISTING-LICENSE-VERIFIED | A valid, identifiable repository licence is present and its scope is understood | Keep it unchanged; record SPDX identifier, file path and upstream obligations |
| UPSTREAM-LICENSE-PRESERVED | Repository is a Fork or contains third-party source under an existing licence | Preserve original licence and notices; record upstream and modifications |
| NO-LICENSE-FILE | No repository licence file or clear licence grant was found | Do not add one automatically; record rights as NOT VERIFIED and avoid assuming reuse permission |
| MIXED-LICENCE | Multiple components, assets or dependencies carry different terms | Record component-level obligations; do not imply one root licence covers everything |
| PRIVATE-RIGHTS-REVIEW | Private repository with unclear ownership, contributor terms or third-party material | Keep private; review access, authorship and rights before external sharing |
| OWNER-CODE-RIGHTS-REVIEW | Original TRTT Voyage code selected for the core-code protection workstream | Identify authorship and third-party boundaries; prepare a separate Owner decision on terms |
| BLOCKED | Provenance, licence compatibility, ownership or permission is unclear | No copying, redistribution, commercial reuse or relicensing until resolved |

A repository's Public or Private visibility does not itself establish a software licence. A repository being a Fork does not transfer upstream copyright to TRTT Voyage.

## 4. Rules for existing licensed repositories

- Preserve the original `LICENSE` or `COPYING` file and all required notices.
- Do not replace MIT, Apache-2.0, GPL, BSD or another upstream licence with a TRTT Voyage proprietary licence.
- Keep upstream attribution and source links in the README where required by the project's governance policy or upstream terms.
- Record modifications made by TRTT Voyage separately from upstream work.
- Check whether bundled assets, fonts, templates, datasets, documentation and dependencies have separate terms.
- Do not assume that a root-level licence automatically changes the licence of separately licensed third-party components.

## 5. Rules when no licence file exists

- Record **NO LICENSE FILE — RIGHTS NOT VERIFIED**.
- Do not label the repository Open Source solely because it is public or visible on GitHub.
- Do not copy, fork for redistribution, sell, sublicense or migrate the code into another product on the assumption that it is free to use.
- Do not add a licence automatically as a cleanup task.
- If the Owner later wants to grant reuse rights, first verify ownership of all included material and then prepare a focused, reviewed licence change.

No licence file is not the same as a permissive open-source licence. It generally means no broad reuse permission has been granted by a licence; repository visibility and platform terms are separate matters.

## 6. Six-or-fewer core-code repositories: gradual protection plan

The Owner's stated target is to keep core code in no more than six designated repositories. The six-hub architecture is a responsibility map; it is not proof that all six currently contain original code or are eligible for relicensing.

For each confirmed core-code repository:

1. Verify the canonical repository, visibility, default branch and current licence file.
2. Separate Owner-authored code from Forked code, third-party packages, generated assets and external contributions.
3. Verify contributor and contractor rights where applicable.
4. Create a component-level provenance and dependency record.
5. Decide whether the repository should remain under its existing Open Source licence, remain without a new grant, or use a suitable proprietary/custom licence for Owner-controlled material.
6. Check compatibility with all included third-party material; never use a new root licence to override upstream terms.
7. Prepare one focused PR for the specific repository only after the Owner approves the exact terms and scope.
8. Keep the PR open for Owner review and merge; do not self-merge.

**No new licence file is being added by this portfolio blueprint.** Licence selection for original core code is a later, repository-by-repository Owner decision. Where exclusive commercial control is intended, do not casually choose MIT or Apache-2.0; obtain appropriate legal review of the proposed proprietary/custom terms and contributor chain first.

## 7. Private repository handling

The Owner currently reports 19 Private repositories. This figure is a planning input and has not been reconciled here against live metadata.

- Keep private repository names, URLs, source code, plans, credentials, customer information and dependencies out of public README content.
- Private visibility is an access-control measure, not a substitute for clear ownership, contributor agreements or third-party licence compliance.
- Do not publish private code or move it into a public repository without explicit Owner approval and a complete provenance/licence review.
- Use access-controlled inventory records for private repository details.

## 8. Required licence inventory record

Maintain one record per repository in a restricted working inventory. Public summaries must omit private identifiers and confidential details.

| Field | Required value |
|---|---|
| Repository ID and canonical name | Verified GitHub metadata |
| Visibility and Fork status | Current metadata; timestamp of inspection |
| Core-code designation | Yes / No / Pending Owner confirmation |
| Licence status | One classification from Section 3 |
| Licence identifier and file | Exact SPDX identifier if confidently identified; otherwise UNKNOWN |
| Licence holder / upstream | Original author or organisation and source URL |
| Copyright and attribution | Notices that must remain |
| Third-party components | Packages, assets, fonts, templates, datasets and their terms |
| Contributor ownership | Owner-authored, employee/contractor, external contributor, or UNKNOWN |
| Commercial-use compatibility | PASS / FAIL / NOT VERIFIED with reason |
| Proposed action | KEEP / REVIEW / BLOCKED / OWNER DECISION |
| Evidence | Commit SHA, inspected files and date |
| Owner decision | Exact approval reference, if any |

Never infer a licence from repository name, README badge, file extension, visibility, Fork status or a dependency's licence.

## 9. Lightweight daily workflow

This is intended to fit the Owner's morning or evening review routine. Process one small item at a time; do not create an arbitrary daily quota.

1. Select one repository from the approved inventory.
2. Read its current licence file, README, Fork/upstream metadata and relevant third-party notices.
3. Record the evidence and classification.
4. If the licence is valid, preserve it and close the review item.
5. If no licence or unclear rights are found, mark NOT VERIFIED or BLOCKED; do not rush to add a licence.
6. If it is one of the core-code repositories, prepare a separate recommendation for Owner review.
7. Make a change only through a focused feature branch and PR after explicit authorization.

## 10. Decision and evidence vocabulary

- **PASS:** licence and relevant obligations were inspected and understood for the stated scope.
- **FAIL:** an identified licence or rights conflict exists.
- **NOT TESTED:** no technical or automated licence check was run.
- **NOT VERIFIED:** evidence is missing or insufficient.
- **BLOCKED:** provenance, permission, compatibility or ownership prevents safe reuse.
- **TODO:** review remains.
- **WAITING FOR OWNER:** a licensing or publication decision is required.

A scanner result is an aid, not a legal conclusion. A README statement is not proof of ownership. A PR is not a merge, and a merge is not proof that all distributed dependencies comply.

## 11. Scope exclusions

This blueprint does not:
- add, remove or replace any repository licence file;
- change any repository from Private to Public or Public to Private;
- change Fork status, transfer or rename repositories;
- migrate or copy code between repositories;
- approve commercial reuse of third-party code;
- certify legal ownership or licence compliance;
- authorize deployment, release, publishing or paid legal services.

## 12. Completion criteria

The portfolio licence blueprint is operationally established only when:
- the 104-repository planning inventory is reconciled with current GitHub metadata;
- the Owner-reported 19 Private repositories are confirmed in restricted records without public disclosure;
- no more than six core-code repositories are explicitly designated by the Owner;
- each in-scope repository has a current evidence-backed licence classification;
- upstream notices and mixed-component obligations are recorded;
- repositories with missing or unclear licences are not treated as freely reusable;
- any proposed core-code licence changes have separate Owner approval and focused PRs.

Until those checks are completed, portfolio-wide licence status remains **NOT VERIFIED / IN PROGRESS**. Existing valid licences remain in place; no bulk relicensing is planned.

---

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**  
**TRUTH BEFORE HYPE · RESPECT ORIGINAL CREATORS · OWNER APPROVES.**
