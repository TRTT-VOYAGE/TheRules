

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-009 — Governance Drift Register & Owner-Controlled Remediation

**Observed at:** 2026-12-15T12:47:10.174Z
**Scope:** Public README/AGENTS wording reviewed in the six-repository baseline. No source outside TheRules was changed.
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Findings

| ID | Repository / source | Observed wording or condition | Classification | Owner-controlled remediation |
|---|---|---|---|---|
| GD-01 | [DR-DK-SOVEREIGN-AI-OS/AGENTS.md](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/blob/main/AGENTS.md) — blob `e32402d4c71b5859be650f7af04fa871e6d2f215` | Says the active coordinated programme is **100,000 meaningful triggers**, with each trigger containing 1–100 tasks. Current TheRules Owner protocol defines **1,000,000 distinct Programme Triggers** and a separate **100 Child Work Unit slots per Owner Trigger**. | CONFIRMED COUNT / MODEL DRIFT | Owner reviews and authorizes a dedicated OS-AI PR to align the document with the current programme counters and distinguish Programme Trigger, Owner Trigger and Child Work Unit. No OS-AI edit made. |
| GD-02 | [GitHub-SEO-Spider-Web-/README.md](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/blob/main/README.md) — blob `ed17a161386971940704388adb745bbfcb1dc685` | Legacy title and body describe a “Master Control Plane” for 13 repositories and state that all 13 are connected. The current six-hub documentation and TheRules authorization model assign this repository a privacy-safe discovery/registry role; TheRules alone is merge-authorized, and the Spider Web README itself says diagrams/links do not prove integration or automated cross-repository writes. | ROLE / CAPABILITY WORDING DRIFT | Owner decides whether to replace legacy “master control plane / connected” wording with discovery-only, evidence-backed wording in a separate Spider Web PR. No Spider Web edit made. |
| GD-03 | [TRTT-CLIENTFLOW/README.md](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW/blob/main/README.md) — blob `e3649dbde5c9fc7ac80e1862fab64d894b3343db` | The earlier note claimed this README said 104 private repositories were excluded from public crawling/indexes. Re-fetching the same blob during this review did not reproduce that wording (175 lines; no “104 private” statement found). | NOT REPRODUCED — HISTORICAL CLAIM RETIRED | Do not repeat the 104-private count as a ClientFlow README finding. Any future private-inventory count requires a separate privacy-safe source and must never expose private names or URLs. No ClientFlow edit made. |
| GD-04 | [TheRules/AGENTS.md](https://github.com/TRTT-VOYAGE/TheRules/blob/main/AGENTS.md) — blob `742ee9a2d993a468b936e3c2bfc3611b49845b3b` | Explicitly says the earlier T-0 through T-99 freeze is historical and superseded by the current 100-child Owner Trigger protocol. | ALREADY SUPERSEDED / NO ACTIVE CONFLICT IN THIS FILE | No remediation needed in this file. Keep the current protocol authoritative and do not revive the historical trigger-count wording. |
| GD-06 | [TRTT-Voyage-Publishing-Website/AGENTS.md](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/blob/main/AGENTS.md) — blob `047374e27425e4290399dc0e90a769825a109c11`, line 68 | States “Current trigger freeze: T-0 through T-99 only”, while TheRules current Owner protocol and TheRules AGENTS explicitly classify that earlier freeze as historical and superseded. | CONFIRMED GOVERNANCE INSTRUCTION DRIFT | Owner decides whether to authorize a separate Publishing Website PR to align AGENTS with the current Owner Trigger / Programme Trigger / Child Work Unit hierarchy. This T-0 write scope does not authorize edits there. |
| GD-05 | [ABU-TAHER/README.md](https://github.com/TRTT-VOYAGE/ABU-TAHER/blob/main/README.md) — blob `75c184597b64424c1d740c536e549242343039de` | Links the canonical rules repository using the legacy slug `TRTT-VOYAGE/The-Rules`. GitHub repository metadata for that slug resolves to the same repository identity as `TRTT-VOYAGE/TheRules` (repository ID `1487013965`). | ALIAS / NOT A CONFIRMED REPOSITORY MISMATCH | No correction is required unless the Owner wants canonical URL normalization in a future profile PR. No ABU-TAHER edit made. |

## T-0–T-99 reconciliation

The current TheRules AGENTS instructions explicitly classify the earlier T-0 through T-99 freeze as historical and superseded. The new Owner Trigger batch model is 100 Child Work Units per Owner Trigger, tracked separately from the 1,000,000 Programme Trigger target. This unit found no basis to count the old T-0..T-99 sequence as the current Programme Trigger target.

## Permission and remediation boundary

- This register records drift and proposed Owner decisions; it does not authorize edits in OS-AI, ClientFlow, ABU-TAHER or GitHub-SEO-Spider-Web-.
- Any external-repository correction requires the Owner's explicit authorization for that repository and a separate repository-scoped PR.
- Do not silently rewrite history, bulk-edit README/AGENTS files, expose private repository metadata, or claim a correction is live before its own PR is merged and verified.

**WU-009 acceptance:** The 100K/1M mismatch, Spider Web 13-repository/control-plane wording, Publishing Website obsolete trigger-freeze instruction, unverified historical ClientFlow count claim (NOT REPRODUCED), and alias case are classified with Owner-controlled remediation paths. **IMPLEMENTED; independent review remains NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
