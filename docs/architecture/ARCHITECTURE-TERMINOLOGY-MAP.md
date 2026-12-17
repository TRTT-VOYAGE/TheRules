# Architecture Terminology Map — External Concepts vs TRTT Voyage

- **Document ID:** `TRTT-THE-RULES-ARCH-TERMS-001`
- **Owner / System Builder:** ABU TAHER — TRTT-VOYAGE
- **AI Engineering Partner:** DIAMOND KING
- **Status:** PROPOSED — WAITING FOR OWNER REVIEW AND MERGE
- **Applies to:** GUP, Spider Web, GPU Style, NPU, GitHub Actions and repository automation

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

![Master Spider Web + GUP architecture](../../assets/architecture/master-spider-web-gup-blueprint.svg)

## 1. Purpose

This document gives DIAMOND KING and future contributors one stable interpretation of the Owner's architecture vocabulary. It compares familiar industry terms with TRTT Voyage concepts without claiming that two different technologies are identical.

**Rule:** use the TRTT Voyage term for the TRTT Voyage concept, explain the nearest industry analogy, and state what is implemented, proposed, tested or not verified. An analogy is not an implementation claim.

## 2. Quick comparison

| Familiar industry term | TRTT Voyage term | Correct relationship |
|---|---|---|
| GitHub Actions Matrix | **GUP** | Related only at the coordination/scheduling level. Matrix is a GitHub Actions job strategy; GUP is the proposed higher-level logical scheduler / Master Controller coordination layer. |
| Monorepo + Turborepo | **Spider Web** | Both organize work relationships, but differently. A monorepo stores multiple projects/packages in one repository; Turborepo orchestrates tasks in that workspace. Spider Web is a graph/registry connecting independently maintained repositories and logical Trigger records. |
| CI/CD parallel build | **GPU Style** | A useful analogy for coordinated parallel work, batching and resource-aware scheduling. It does not mean physical GPU hardware is present or used. |
| Copilot / AI Agent | **NPU** | Not equivalent. An AI agent can assist with authorized engineering tasks. NPU is the named fast triage / pattern-check reasoning role: it reviews evidence signals and may recommend; it does not approve or merge. |

## 3. Definitions and operating boundaries

### 3.1 GUP — scheduler / Master Controller coordination

GUP is the proposed logical scheduler and coordination layer. It is intended to assign and coordinate logical Trigger IDs across controller partitions or shards.

- **Nearest analogy:** a higher-level dispatcher coordinating work, potentially using execution mechanisms such as GitHub Actions.
- **Not the same as:** a GitHub Actions Matrix. Matrix expands a workflow job across declared combinations; it does not, by itself, provide the full GUP control plane, Trigger registry, Owner authorization model or cross-repository governance.
- **Integration boundary:** a future GUP-to-GitHub-Actions dispatch adapter would need its own design, permissions, implementation and tests.
- **Truth status:** a defined architecture concept is not proof of a running scheduler, controller fleet, throughput or capacity.

### 3.2 Spider Web — multi-repository registry graph

Spider Web represents repositories and logical work records as graph nodes, with explicit edges for verified relationships, routing or dependencies.

- **Nearest analogy:** a repository portfolio graph or distributed project/dependency map.
- **Not the same as:** a monorepo. Repositories remain independent unless the Owner explicitly authorizes consolidation.
- **Not implied:** shared runtime, shared database, API integration, deployment coupling, automatic cross-repository writes or a single build workspace.
- **Truth status:** a registry entry or public link proves only the relationship its evidence supports. A navigation link is not a runtime dependency.

### 3.3 GPU Style — parallel coordination principle

GPU Style describes the desired engineering pattern: split independent work safely, coordinate execution, batch suitable tasks, manage resource limits and collect results.

- **Nearest analogy:** parallel CI/CD jobs or GPU-inspired parallel scheduling.
- **Not a hardware claim:** do not state that a GPU is installed, connected, accelerating builds or providing measured throughput without environment evidence.
- **Required proof for performance claims:** named workload, hardware/runtime environment, baseline, measurement method, repeatable results and failure/resource limits.

### 3.4 NPU — fast triage / pattern-check role

NPU is the architecture's conceptual fast reasoning pass for evidence triage and pattern checks.

It may:
- distinguish evidence-backed results from demos, plans or unsupported claims;
- flag repeated patterns, likely regressions and known issue recurrence;
- identify missing proof or contradictions;
- recommend the next check or route.

It may not:
- impersonate the Owner or make final product/governance decisions;
- self-approve, approve a PR, merge, deploy or override permissions;
- claim dedicated NPU hardware or a separate NPU runtime is connected unless independently verified.

**Difference from Copilot / an AI agent:** a coding agent may draft, implement and test within explicit authorization. NPU names a narrower triage/reasoning responsibility. They may be performed by the same AI system in a workflow, but their responsibilities and permission boundaries remain distinct.

## 4. How the concepts fit together

1. **ABU TAHER (Owner)** defines the goal, scope, priority and authorization.
2. **GUP** is the proposed coordination layer for assigning logical work to controller partitions.
3. **Spider Web** supplies the repository/Trigger registry graph and relationship model.
4. **GPU Style** describes how eligible independent work may be coordinated in parallel.
5. **NPU** performs fast evidence and pattern triage and returns recommendations.
6. **AI engineering agents** perform only the tasks explicitly authorized for them.
7. **GitHub Actions / CI** executes configured workflows and records actual job/check evidence.
8. **GitHub PR review and merge** remain under the Owner's authority.

These are architectural responsibilities, not proof that every layer is currently deployed or connected. A workflow may use GitHub Actions Matrix without GUP; Spider Web may describe repositories without changing them; NPU triage may be performed as a reasoning step without dedicated hardware.

## 5. Status and evidence rules

Use the repository's standard evidence vocabulary:

- **SPECIFIED:** the architecture or contract defines the responsibility.
- **IMPLEMENTED:** corresponding code/configuration exists and has been read back.
- **TESTED:** a named test ran and passed; cite its result.
- **MEASURED:** performance/capacity was measured in a stated environment.
- **LIVE VERIFIED:** the real service or destination was checked.
- **NOT TESTED / NOT VERIFIED / BLOCKED:** use when the corresponding evidence is absent or insufficient.

Never convert SPECIFIED into IMPLEMENTED, a workflow file into a successful run, a successful CI job into live deployment proof, or a conceptual analogy into hardware evidence.

## 6. Required wording in future plans and PRs

Prefer:
- “GUP is the proposed scheduler / Master Controller coordination layer.”
- “Spider Web is the multi-repository registry graph.”
- “GPU Style is a parallel-coordination design principle; physical GPU use is not asserted.”
- “NPU is the conceptual fast triage / pattern-check role.”
- “GitHub Actions Matrix may be an execution mechanism; it is not GUP itself.”

Avoid:
- “GUP is GitHub Actions Matrix.”
- “Spider Web is a monorepo/Turborepo.”
- “GPU Style means GPU acceleration is active.”
- “NPU is Copilot” or “NPU hardware is connected.”
- Any claim of fleet-wide automation, live runtime, throughput or deployment without corresponding evidence.

## 7. Canonical references

- [Master Spider Web + GUP GitOps Blueprint](MASTER-SPIDER-WEB-GUP-GITOPS-BLUEPRINT.md)
- [Master Trigger Contract — GUP, NPU and Spider Web semantics](MASTER-TRIGGER-CONTRACT.md)
- [One-Million Trigger Spider Web architecture](ONE-MILLION-TRIGGER-SPIDER-WEB.md)
- [Owner-Governed GitOps Pipeline](../governance/OWNER-GOVERNED-GITOPS-PIPELINE.md)
- [Repository Operational README Standard](../../104-REPOSITORY-OPERATIONAL-README-STANDARD.md)

---

**Owner authority remains with ABU TAHER.** DIAMOND KING uses this terminology as a working contract and must preserve its distinctions in future architecture explanations, plans, code comments and PR descriptions.
