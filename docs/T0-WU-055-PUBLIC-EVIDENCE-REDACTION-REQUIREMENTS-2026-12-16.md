# T-0/WU-055 — Public Evidence Redaction Requirements and Offline Fixtures

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

**Status:** TESTED — 8/8 synthetic offline fixtures PASS on GitHub-fetched file bytes.
**Dependency:** WU-054 — Secret and Sensitive-Data Exclusion Rules.
**Repository:** `TRTT-VOYAGE/TheRules`
**Date:** 2026-12-16

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Objective

Define the minimum redaction and publication requirements for public evidence, then verify representative synthetic cases. Public evidence must demonstrate a decision or test result without exposing credentials, private keys, personal contact data or protected payloads.

## 2. Public evidence requirements

Before any evidence is placed in a public repository, PR, issue, log excerpt, report or attachment:

1. Minimize the source to the smallest relevant excerpt. Prefer status, counts, timestamps, file paths, commit SHAs and safe evidence references over raw request/response bodies.
2. Remove credential values, authorization headers, private-key blocks, personal email addresses, phone numbers and other sensitive values.
3. Preserve safe evidence references (for example, a public commit or PR URL) exactly when they contain no sensitive query parameters or embedded credentials.
4. Redact sensitive URL query parameters and fragments before publication. A URL containing credentials is not a safe evidence reference.
5. Replace values with neutral markers such as `[REDACTED]`, `[REDACTED_EMAIL]` or `[REDACTED_PRIVATE_KEY_BLOCK]`; do not replace them with hashes, reversible encodings or partial secret fragments.
6. Never include the original source alongside the redacted version in a public artifact.
7. Record only the redaction category, affected field/path, disposition and an opaque incident reference. Do not copy matched values into test output or audit logs.
8. Require a human review of the final rendered evidence before publication. Automated redaction is a helper, not authorization to publish.

If redaction cannot be performed confidently, suppress the entire affected excerpt and mark it `BLOCKED_SENSITIVE_DATA`. Do not guess, partially mask or publish the uncertain content.

## 3. Safe evidence references

A safe evidence reference may include a public repository URL, commit SHA, PR URL, workflow URL, schema version or opaque evidence ID. Preserve it only after checking that it does not contain:

- URL user-info credentials;
- token, key, password, secret or session query parameters;
- private path segments or identifiers that reveal personal data;
- private or access-controlled document links that the public audience must not receive.

A reference being syntactically a URL does not make it public-safe. Never publish signed URLs, private connector URLs or URLs containing bearer credentials.

## 4. Synthetic redaction reference implementation

- `scripts/test_public_evidence_redaction.py` is a standard-library-only offline reference helper.
- `fixtures/public-evidence-redaction/fixtures.json` contains eight fully synthetic positive/negative examples.
- Covered patterns: Authorization/Bearer token, API key, password, private-key block, email, phone, preservation of a safe public commit URL, and mixed safe PR URL plus secret-like value.
- Test output prints only fixture IDs and PASS/FAIL; failed output values are suppressed.
- The script is a narrow pattern-based reference test, **not** a comprehensive secret scanner, DLP system, production middleware or guarantee of redaction. It can miss novel/encoded/obfuscated secrets and may flag benign text. Human review and fail-closed handling remain mandatory.

## 5. Verification evidence

The script and fixture files were fetched back from the PR branch. Their reconstructed Git blob SHA-1 values matched GitHub's reported blob SHAs exactly:

| File | GitHub blob SHA | Local byte-match |
|---|---|---|
| `scripts/test_public_evidence_redaction.py` | `815b7d1e7475f3ed9d973f4dd2aeadac73088b08` | PASS |
| `fixtures/public-evidence-redaction/fixtures.json` | `284848e8a4bf93e5fceb21fcde17790c4f4783e3` | PASS |

Command executed against the reconstructed, hash-matched files:

```bash
python scripts/test_public_evidence_redaction.py
```

**Result: PASS — 8/8 synthetic cases passed; exit code 0.**

- **PASS:** credential-like values are replaced in the covered fixtures without echoing their values.
- **PASS:** safe public commit/PR references are preserved exactly in the covered fixtures.
- **NOT TESTED:** arbitrary secret formats, encoded/obfuscated values, signed URL variants, repository-wide scanning, historical Git objects, runtime logs, live PR/issue publishing and production DLP.
- **NOT VERIFIED:** all public evidence across all repositories is free of sensitive data.

## 6. Governance boundary

WU-055 does not grant repository access, approve disclosure, or authorize publication. WU-051 least-privilege grants and WU-052 exact-scope Owner approval remain in force. TheRules is the only currently authorized write/merge-preparation repository; the other known repositories remain read-only.

No GitHub Actions workflow, production scanner, runtime service, external publication, credential rotation, history rewrite, merge or deployment was introduced. The synthetic values are test-only and are not real credentials or personal data.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
