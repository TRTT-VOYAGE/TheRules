# T-0/WU-054 — Secret and Sensitive-Data Exclusion Rules

![T-0 Spider Web fleet authorization flow](assets/t0-fleet-authorization-flow.svg)

**Status:** IMPLEMENTED — exclusion contract documented; live secret scanning and runtime enforcement are NOT TESTED.
**Owner batch:** `T-0`
**Child Work Unit:** `WU-054`
**Dependencies:** WU-021 (canonical record serialization); WU-051 (least-privilege repository access).
**Repository:** `TRTT-VOYAGE/TheRules`
**Date:** 2026-12-16

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Purpose and scope

Prevent credentials, secrets and private customer information from entering public Trigger schemas, sample fixtures, queue payloads, logs, PR descriptions, audit records, error messages or evidence attachments. This is a data-minimization and exclusion contract. It does not claim that a production scanner, DLP service or runtime enforcement mechanism exists.

The policy applies to all Child Triggers, all repository deliveries, and every Spider Web evaluation of an approved repository inventory. Evaluation does not grant permission to read or write private data.

## 2. Prohibited data

The following MUST NOT be committed to public repositories, synthetic fixtures, Trigger records, logs, PR bodies, issue comments, audit events or public evidence:

- Passwords, passphrases, PINs, recovery codes, one-time codes and authentication answers.
- Personal access tokens, OAuth access/refresh tokens, API keys, service-account keys, signing keys, private keys, certificates containing private key material, session cookies, bearer credentials and authorization headers.
- Database connection strings, cloud credentials, webhook signing secrets, encryption keys, backup keys and other values that grant access or authority.
- Private customer or user data not strictly required for the approved task, including personal email/phone, home address, precise location, date of birth, government identifiers, financial/payment details, health information and private correspondence.
- Unredacted exports, dumps, screenshots, support tickets or logs that may contain any of the above.

A value remains sensitive even if renamed, encoded, URL-escaped, base64-encoded, split across fields or placed in a URL/query string. Encoding is not redaction.

## 3. Allowed public metadata

Only the minimum non-sensitive metadata needed to explain and reproduce a decision may be recorded, for example:

- Stable opaque identifiers that do not encode personal information.
- Repository names, paths, branch names, commit SHAs, schema versions and policy versions.
- Timestamps with the minimum precision needed for audit.
- Decision outcomes, status labels, counts, error categories and non-sensitive evidence URLs.
- Secret-manager reference IDs or access-controlled evidence references, never the referenced secret value.

Do not place credentials in filenames, commit messages, branch names, URLs, query parameters, test names or screenshots. Opaque references must not be reversible identifiers or contain embedded secrets.

## 4. Schema and fixture contract

- Schemas MUST use explicit allowlisted properties and reject unknown properties where practical (`additionalProperties: false`).
- No schema may define fields for passwords, tokens, API keys, private keys, cookies, credentials, recovery codes, customer contact details, government IDs or payment data.
- A reference field such as `content_ref`, `approver_ref`, `authorization_ref`, `event_refs` or `error_refs` stores only a non-secret opaque identifier or safe URI. It MUST NOT carry a credential or private payload.
- Fixtures MUST be synthetic and must not be copied from production, customer tickets, real account exports or personal messages.
- Use unmistakable placeholders such as `SYNTHETIC_PLACEHOLDER_ONLY`; never use a real credential as a test input.
- Negative fixtures may represent a forbidden field name or secret-like shape, but must use synthetic placeholder values and must never print the matched value.
- Schema changes that add a new property require review of its data classification, necessity, retention and public exposure before acceptance.

## 5. Handling and failure behaviour

1. Minimize data at collection time. Do not fetch or copy a secret merely to detect or redact it.
2. Inspect proposed content before it is written to a public file, PR, log or evidence record.
3. If a secret or private-data exposure is suspected, stop the affected write, suppress the affected output, and mark the delivery `BLOCKED_SENSITIVE_DATA`.
4. Do not echo, quote, attach, hash for public display, or reproduce the suspected value in an error message or audit record.
5. Record only the detector/category, affected file or field path, timestamp, action blocked and opaque incident reference.
6. Quarantine the source in an appropriately access-controlled system. Restrict access to the minimum authorized responders.
7. If a real credential may have been exposed, notify the Owner through a trusted channel and recommend prompt revocation/rotation with the credential provider. Do not attempt rotation using an unapproved action.
8. Resume only after the Owner-approved remediation is complete and the cleaned content has been re-inspected. Preserve the incident history without preserving the exposed value.

A suspected exposure is a fail-closed event. A successful redaction does not retroactively authorize publication of the original source.

## 6. Logging, audit and evidence

Audit records may contain: opaque incident ID, repository/path, Child Trigger ID, detection category, detector version, timestamp, blocked action, disposition and safe evidence reference.

Audit records MUST NOT contain the secret, a reversible encoding of it, unnecessary personal data, raw request/response bodies, authorization headers, cookies, environment dumps or full customer records. Avoid logging entire objects when a small allowlisted summary is sufficient.

Retention and access must follow the repository's approved privacy/security policy. Public evidence must prove that a control fired without revealing the protected value.

## 7. Relationship to WU-051 and WU-052

- WU-051 remains the authority for repository/action/path permissions. This document grants no new access.
- WU-052 remains the authority for exact-scope Owner approval. A Trigger is not consent to disclose or process private data.
- Secret detection, redaction, incident handling or credential rotation must not broaden repository permissions or bypass Owner approval.
- The five known read-only repositories remain read-only; TheRules remains the only repository authorized for this scoped documentation work.
- No GitHub Actions, production DLP service, secret scanner integration, background worker or deployment is introduced by this WU.

## 8. Inspection evidence and acceptance

The following current PR-branch files were fetched from GitHub and inspected:

| File | Inspection result |
|---|---|
| `schemas/content-work-item-v1.schema.json` | Explicit object allowlists; no credential or private-customer property definitions observed. |
| `schemas/spider-web-routing.schema.json` | Routing metadata only; no credential or private-customer property definitions observed. |
| `schemas/trtt-programme-trigger-registry-v1.schema.json` | Trigger identity, scope, status and evidence metadata only; no credential or private-customer property definitions observed. |
| `fixtures/content-work-item/fixtures.json` | Synthetic sample content and synthetic references; no private customer data or credential values observed. |

- **PASS — policy definition:** prohibited data classes, allowlisted metadata, fail-closed handling and evidence rules are defined.
- **PASS — schema/fixture manual inspection:** the four listed current-branch files were fetched and visually inspected against the exclusion rules.
- **NOT TESTED:** automated scanning of the exact fetched bytes, repository-wide history scan, secret-scanner integration, runtime payload/log enforcement, and production DLP.
- **NOT VERIFIED:** absence of secrets across every repository, historical commit, issue, artifact or the full 104-repository inventory.
- **BLOCKED:** processing or publishing private customer data without a separately approved lawful purpose, minimum scope and access boundary.

This WU is a documentation and scoped inspection deliverable. It is not a guarantee that the repository or its history is secret-free.

## 9. Change boundary

This deliverable changes only TheRules documentation on the existing T-0 feature branch. It does not alter the canonical Blueprint, modify the inspected schemas or fixtures, scan or rewrite Git history, grant cross-repository permissions, rotate credentials, add GitHub Actions, merge a PR or deploy software.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
