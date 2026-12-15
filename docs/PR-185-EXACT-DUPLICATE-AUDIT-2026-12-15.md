

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# PR #185 — Exact Duplicate Audit

**Repository:** `TRTT-VOYAGE/TheRules`
**Pull request:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**Branch:** `trigger/t0-master-consolidation-2026-12-14`
**Audited head:** `c40cf590b3545a41b9ebd745348f423165d0a19c`
**Audit date:** 2026-12-15
**Method:** GitHub recursive Git tree blob-SHA comparison plus exact repeated-line analysis of the PR unified-diff patches.

## Executive result

- **PASS — Full repository tree enumerated:** 401 tree entries; GitHub reported `truncated=false`.
- **PASS — Exact duplicate blob groups identified:** 3 groups across the complete branch tree.
- **PASS — Newly introduced exact duplicate:** the two README copies below have the same Git blob SHA and identical full contents.
- **PASS — Existing image duplicates distinguished:** two other identical-image pairs were already present on the base branch and are not introduced by this PR.
- **PASS — Rebuilt SVG uniqueness:** no exact duplicate blob group among the 37 new `assets/brand/svg-rebuild/` files or the four `assets/brand/social-connect-rebuild/` files.
- **REVIEW — Repeated wording:** 49 unique added lines of at least 55 characters appeared in three or more changed-file patches. Most are shared governance references or intentionally repeated evidence-template text.
- **NOT TESTED — Semantic duplication:** this audit does not determine whether different wording conveys the same idea, whether every report is still useful, or whether the README copy should be retained in both locations.

## 1. Exact duplicate files — complete tree scan

Git blob SHA is content-addressed. Matching blob SHAs establish byte-identical file content.

| Files | Blob SHA | Base-branch status | Finding |
|---|---|---|---|
| `README-MAIN-BRANCH-COPY.md` and `docs/README-MAIN-BRANCH-COPY.md` | `ae0328c1a87e9c1cb811f86f03b928aa42506ef7` | Both absent from base | **NEW exact duplicate pair.** Both files are 421,378 characters and full-content comparison returned equal. |
| `Ashes king 2027 github target.jpg` and `site/assets/hero-rules.jpg` | `06d7a62dfca5362a09e6d28bef8fcafa4502f03e` | Both already present in base | Existing duplicate; not introduced by this PR. |
| `TheRules.webp` and `public/hero-rules.webp` | `38281ff9ec425e323b6d5967974e5116b08f6985` | Both already present in base | Existing duplicate; not introduced by this PR. |

**Owner decision:** retain both README copies for now. One is at repository root and one under `docs/`; they may serve different navigation/discovery purposes despite identical bytes. No file was removed or rewritten by this audit.

## 2. Repeated text in changed-file patches

- Changed-file list: 175 paths.
- GitHub returned unified-diff patches for 172 paths.
- Patch text was unavailable for three large files: `README-MAIN-BRANCH-COPY.md`, `docs/README-MAIN-BRANCH-COPY.md`, and `docs/T0-MASTER-TRIGGER-PROGRAMME-2026-12-14.md`. These files were not included in the repeated-line count.
- Counting rule: trim whitespace; consider added lines at least 55 characters; count a line once per file; report lines present in at least three changed-file patches.
- Result: 49 repeated long-line patterns.

### Examples and interpretation

1. The shared Master PR reference appears in 43 documents. This is intentional traceability.
2. Passport reports repeat standardized scope, source, limitations, and evidence statements. These are repeated templates; they are not automatically duplicate reports because their repository/batch records differ.
3. Schema fixture reports repeat the same validator and schema blob identifiers. This is expected shared test provenance.
4. The 37 rebuilt SVGs reuse a common visual framework, but their titles, descriptions, labels, and notes differ. Their Git blob SHAs are distinct.

The 49-line result is a pattern count under the stated threshold, not a count of redundant documents.

## 3. Disposition

| Item | Status | Action |
|---|---|---|
| Two README copies | REVIEW | Preserve both; Owner may choose one canonical copy later. |
| Two image duplicate pairs | EXISTING | No change; both pairs predate this PR. |
| Repeated Master PR references | INTENTIONAL | Keep for traceability. |
| Repeated passport/schema template language | INTENTIONAL TEMPLATE | Keep unless a content-owner review finds stale or misleading claims. |
| 37 rebuilt SVG assets | DISTINCT BLOBS | Keep all; no exact duplicate found. |
| Semantic or near-duplicate document review | NOT TESTED | Requires a separate content-level review. |

## 4. Safety and scope

- No files were deleted, renamed, or modified during this audit.
- No private repository or private content was accessed.
- No branch history was rewritten.
- This report is an evidence record, not an instruction to remove content.
- Browser rendering, accessibility, and runtime behavior of SVG assets remain **NOT TESTED** by this duplicate audit.

## 5. Final status

**Exact blob scan: PASS.**
**New exact duplicate found: 1 README pair.**
**Pre-existing exact duplicate pairs: 2 image pairs.**
**Repeated long-line patterns: 49.**
**Semantic duplicate review: NOT TESTED.**
**Automatic deletion: NONE.**
**PR #185: OPEN / UNMERGED — Owner review and merge remain required.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
