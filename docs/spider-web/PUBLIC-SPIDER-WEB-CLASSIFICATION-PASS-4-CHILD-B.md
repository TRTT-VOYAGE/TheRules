# Child B — Unclassified Exceptions, Privacy Conflicts & Mandatory Evidence

![Public Spider Web — exception and privacy review](../../assets/brand/104-repository-spider-web.svg)

**Parent:** [Public Spider Web Classification Pass 4](../PUBLIC-SPIDER-WEB-README-CLASSIFICATION-PASS-4-2026-12-22.md)  
**Observed:** 2026-12-22  
**Rule:** Do not infer a category from a repository name alone. Keep uncertain records `NOT_CLASSIFIED`.

## Remaining unclassified public nodes

| Repository | README commit SHA | Why it remains unclassified |
|---|---|---|
| [DR-DK-AGENT-REGISTRY](https://github.com/TRTT-VOYAGE/DR-DK-AGENT-REGISTRY/blob/main/README.md) | `01bc8fe52e5b3d6be65214d6537af89ba03ff2b7` | README is primarily a title and six-hub gallery; no sufficiently specific repository job statement was found. |
| [trtt-proofdesk](https://github.com/TRTT-VOYAGE/trtt-proofdesk/blob/main/README.md) | `ee4f766c8e01e2d313f2b4ed86fdc65138861a90` | README heading is `saddam`; a footer calls it an evidence/proof workspace, but the identity/purpose mismatch needs Owner clarification. |
| [TRTT-VOYAGE-BLOGGER-BACK-UP](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-BLOGGER-BACK-UP/blob/main/README.md) | `7e0dffa2c7ff10d077708194b7ddd811f0b7fc7e` | README labels the repository a placeholder/pending classification and states purpose is NOT VERIFIED; application code was not found in the inspected repository description. |
| [TRTT-VOYAGE-CODE-BACK-UP](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-CODE-BACK-UP/blob/main/README.md) | `82cfe73bd7483e22d0adf8622f6e9e3bbead6ca4` | A short “backup all code” statement is insufficient to establish canonical source, backup scope, integrity or restore role. |
| [TRTT-VOYAGE-CODE-CENTER](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-CODE-CENTER/blob/main/README.md) | `a16896284d44e8634a875197722bd3a736e63d8e` | README does not provide a clear repository-specific job statement in the inspected evidence. |
| [TRTT-VOYAGE-GIT-ALL-BACK-UP-FIVE](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-GIT-ALL-BACK-UP-FIVE/blob/main/README.md) | `a8419266d380f24563fa590e0b3683922dc3b63be1c5ab20f5d5439ed0104d28` | README contains generic collaboration/brand content; backup scope and source relationships are not established. |
| [TRTT-VOYAGE-GIT-ALL-BACK-UP-FOUR](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-GIT-ALL-BACK-UP-FOUR/blob/main/README.md) | `979308c3be6b578574f7e73505fbedfbf223809d01da0e1d43d0300c587c302b` | README contains generic collaboration/brand content; backup scope and source relationships are not established. |
| [TRTT-VOYAGE-GIT-ALL-BACK-UP-ONE](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-GIT-ALL-BACK-UP-ONE/blob/main/README.md) | `4fbb8e8b84cdd155639b6dd9d134d8a170720be8` | README contains generic collaboration/brand content; backup scope and source relationships are not established. |
| [TRTT-VOYAGE-GIT-ALL-BACK-UP-THREE](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-GIT-ALL-BACK-UP-THREE/blob/main/README.md) | `f19cc2bf63ea7a66c40c25bd9a7f96a09f3f9f6d` | README contains generic collaboration/brand content; backup scope and source relationships are not established. |
| [TRTT-VOYAGE-GIT-ALL-BACK-UP-TWO](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-GIT-ALL-BACK-UP-TWO/blob/main/README.md) | `39e59aea2794dac9840a543fea8d445d3359dc3d` | README contains generic collaboration/brand content; backup scope and source relationships are not established. |
| [TRTT-VOYAGE-VOLT-OS](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-VOLT-OS/blob/main/README.md) | `1c382b60cdd7d2b344dc18060c97c270297446ec` | README does not provide enough repository-specific purpose evidence to classify safely. |

All 11 records remain in the public graph with their existing stable IDs and metadata; their classification state is not promoted.

## Visibility-policy conflicts requiring Owner decision

Two currently public GitHub repositories have README language that says the repository should be private:

- `DK-IDEAS-GODOWN`: README describes the idea warehouse as private; current GitHub repository metadata reports `visibility=public`.
- `TRTT-VOYAGE-ALL-BACK-UP`: README says to keep the backup repository private; current GitHub metadata reports `visibility=public`.

This is a policy mismatch, not proof that confidential files are exposed. No content scan or secret scan was performed in this pass. No visibility change was attempted. Owner decision and a separate authorized privacy review are required.

## Mandatory six-repository read-only evidence

| Required identity | Result | Current evidence / boundary |
|---|---|---|
| Publishing Website | PASS | Public, non-archived, `main`; SHA `3671c881b8d7555242ee01a3eb0c320d8a335e75`, commit time 2026-12-22 08:45:36 UTC. |
| ABU-TAHER | PASS | Public, non-archived, `main`; SHA `32712c4244e9e5510bb565b1a0d5fb3a22bca154`, commit time 2026-12-22 08:40:10 UTC. |
| TRTT-CLIENTFLOW | INACCESSIBLE | Repository API did not return a repository object. `TRTT-LOOP-BOSS-CRM` exists, but a rename/identity mapping is not verified. |
| TheRules | PASS | Public, non-archived, `main`; SHA `8f8a026c35eee469f2fd0bded932fd7f182a7521`, commit time 2026-12-22 19:59:03 UTC. |
| DR-DK-SOVEREIGN-AI-OS | INACCESSIBLE | Repository API did not return a repository object. `TRTT-LOOP-BOSS-CORE` exists, but a rename/identity mapping is not verified. |
| TRTT-VOYAGE-DISCOVERY-HUB / repository ID `1491147427` | PASS | Stable ID `1491147427` resolves to `TRTT-LOOP-BOSS-DISCOVERY`, public, non-archived, `main`; SHA `54cabbd5cc8fc8860b9adbe373b6794df3b0367c`, commit time 2026-12-22 10:03:27 UTC. |

The old ClientFlow and DR-DK OS identities remain unresolved. The current CRM/Core repositories are recorded only as candidate names, not as verified replacements. No write operation was made to any of the five read-only repositories.

## What this child does not claim

- No private repository inventory or private identifiers were queried or published.
- No code, secret, licence, dependency, deployment or runtime audit was performed.
- No technical dependency edges were added.
- No repository visibility, branch protection, access permission or workflow setting was changed.
- No PR was opened in a repository outside TheRules.
