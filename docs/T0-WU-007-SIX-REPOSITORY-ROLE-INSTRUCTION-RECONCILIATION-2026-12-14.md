

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-007 — Six-Repository Role & Instruction Reconciliation

**Observed at:** 2026-12-14T11:19:31.282Z
**Source:** Current default-branch `README.md` and `AGENTS.md` fetches where present.
**Master PR:** [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)

## Repository role evidence

| Repository | README blob SHA | AGENTS.md | Role supported by repository text | Evidence label |
|---|---|---|---|---|
| [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | `117cd32b0ce4d4d7e3cc028cdfbc806889e09a15` | Present: `047374e27425e4290399dc0e90a769825a109c11` | Primary website, editorial source workspace, digital tools and controlled headless-content handoff; explicitly not the parent governance control plane. | DOCUMENTED in README and AGENTS |
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | `75c184597b64424c1d740c536e549242343039de` | Present: `86308f5ac4e88115474d77868fc269ef4eaa6eb5` | Public founder profile and portfolio; AGENTS requires public-safe, factual, evidence-backed content and Owner attribution. | DOCUMENTED in README and AGENTS |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | `e3649dbde5c9fc7ac80e1862fab64d894b3343db` | Not found at root path (HTTP 404) | Standalone CRM/product workspace and sole source of truth for ClientFlow; README states it is a static front-end, not a production SaaS backend. | DOCUMENTED in README; root AGENTS NOT FOUND |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | `2a03063d397dcbccbb4fe4dd03c96e15ab64058a` | Present: `742ee9a2d993a468b936e3c2bfc3611b49845b3b` | Public constitution, governance handbook and project directory; only merge-authorized repository under current programme policy. | DOCUMENTED in README and AGENTS |
| [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | `df92e9d71ab0b14d4a670def26763195bad1ba76` | Present: `e32402d4c71b5859be650f7af04fa871e6d2f215` | Governed engineering factory and orchestration/control-plane layer; ClientFlow owns product runtime and customer data; publishing owns editorial production. | DOCUMENTED in README and AGENTS |
| [GitHub-SEO-Spider-Web-](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | `ed17a161386971940704388adb745bbfcb1dc685` | Not found at root path (HTTP 404) | Privacy-safe repository directory, discovery and relationship map; README also contains older “13 repos”/“Master Control Plane” wording requiring governance reconciliation. | DOCUMENTED in README; root AGENTS NOT FOUND |

## Cross-repository conclusions

- The six roles are distinct and substantially documented: Publishing, Founder Profile, CRM Product, Governance, Factory/Orchestration and Discovery/Registry.
- Four repositories have a root `AGENTS.md`; ClientFlow and GitHub-SEO-Spider-Web- returned HTTP 404 for that exact root path. This does not prove there are no nested instructions.
- README/AGENTS text is repository-authored documentation. It does not independently prove runtime integrations, production status, or that every stated architecture is implemented.
- Known wording conflicts and stale portfolio/trigger counts are recorded for the dedicated governance-drift unit WU-009; this unit makes no changes outside TheRules.

**WU-007 acceptance:** Each repository role is labelled DOCUMENTED, and missing root AGENTS files are explicit. Unsupported runtime edges are excluded. **IMPLEMENTED; independent review remains NOT TESTED.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
