# One-Million Trigger — Source-of-Truth Map

**Status:** SOURCE RECONCILIATION FOUNDATION · OWNER REVIEW REQUIRED  
**Canonical repository:** `TRTT-VOYAGE/TheRules`  
**Source snapshot:** `main` at `94ae7931e70fbe8998db7937c08f062a21e229f7` · 2026-12-16

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## Purpose

This document reconciles the existing one-million Trigger programme data already preserved in TheRules. It does not invent a new allocation, replace the Archive, or claim that one million Trigger records or automations exist.

The source catalogue is `registry/programme-source-catalog.json`. Every entry points to an existing GitHub file and records the blob SHA observed from GitHub. The validator checks source paths and exact Git blob identities in a local checkout.

## Programme visual map

![One-Million Trigger programme mission map](../assets/brand/1m-mission-map.svg)

## Canonical programme model

| Concept | Canonical meaning | Evidence source |
|---|---|---|
| Programme Trigger | One distinct, independently verifiable work outcome | Owner directive and Owner memory |
| Owner Trigger | One Owner-issued batch envelope | T-0 batch protocol |
| Child Work Unit | One bounded outcome slot inside an Owner Trigger | T-0 Child Work Unit register |
| Structural slot | A reserved coordinate in the hierarchy, not an existing Trigger record | `trigger-explorer/master-tree.json` |
| Registry record | The authoritative record that makes a logical Trigger exist | `registry/triggers-registry-index.json` |
| Routing result | A deterministic controller lookup, not execution | `spider_web/` routing reference |

### Keep the counters separate

- Programme target: **1,000,000 meaningful Programme Triggers**.
- Owner batch: **100 Child Work Unit slots per Owner Trigger**.
- Theoretical batch arithmetic: **10,000 Owner Trigger batches** only if every slot maps to one distinct Programme Trigger. This is not a schedule, allocation or completion count.

### Keep the architecture dimensions separate

| Existing design | Arithmetic / capacity | What it means |
|---|---:|---|
| Trigger Explorer hierarchy | 20 × 10 × 10 × 500 = 1,000,000 | Reserved structural coordinates |
| Registry index | 100 × 10,000 = 1,000,000 max | Proposed ID-range shard capacity |
| Spider Web router | 200–500 controllers | Routing reference capacity |
| Owner Trigger protocol | 100 Child Work Unit slots/batch | Human-issued work-batch structure |

These are different layers. Do not combine their numbers into a single “active trigger” count.

## Authority and conflict resolution

1. Follow the latest explicit Owner directive and current Owner memory.
2. Follow the current T-0 Owner Trigger batch protocol and its canonical Child Work Unit register.
3. Use the registry and execution-boundary documents for their stated contracts.
4. Treat the hierarchy and router as structural/routing references only.
5. Preserve older README and Archive material as historical evidence. A historical instruction does not override a later Owner directive.

The old 100-trigger freeze is explicitly superseded. Earlier T-numbered ledgers and T-16–T-50 records remain useful for provenance, but must not be used to reset counters, inflate completion or override the current batch protocol. The large T-0 master ledger contains dated snapshots; where its summary counts differ, use the canonical Child Work Unit register and its latest linked reconciliation evidence rather than copying stale totals.

## Archive-first source map

The catalogue deliberately references existing sources rather than copying their contents:

- **Current policy:** README, Owner Memory, 1M Owner Directive.
- **Batch execution:** T-0 Owner Trigger protocol and Child Work Unit register.
- **Administrative history:** T-0 master ledger and dated Owner Directive history.
- **Programme constraints:** 104-Repository Spider Web execution contract.
- **Registry design:** Trigger registry index.
- **Structural hierarchy:** Trigger Explorer master tree.
- **Routing reference:** Spider Web runtime guide.
- **Preserved Archive:** original long README, pre-portal Archive, archive index, T-3/T-4/T-6/T-7 records and T-16–T-50 blueprint.

T-3/T-4/T-6/T-7 are preservation and extraction aids. Their section and atomic-block counts describe the Archive audit, not the number of Programme Triggers.

## Hard truth boundaries

- A reserved ID or structural slot is not a Trigger record.
- A registry design is not a deployed registry service.
- A route is not a dispatched job.
- `ROUTED_NOT_EXECUTED` is not successful execution.
- A planned, implemented or tested Child Work Unit is not MERGED or VERIFIED unless its own evidence proves that state.
- The 104-repository scope is not proof that 104 repositories have been freshly audited. The execution contract keeps TheRules as the only currently authorized write/merge repository; the other repositories remain read-only until the Owner changes that rule.
- No source file in the Archive is moved, rewritten or deleted by this change.

## Validation

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python scripts/validate_programme_source_catalog.py
```

The validator checks catalogue structure, unique source IDs/paths, safe relative paths, the separate capacity arithmetic, source-file existence and exact Git blob SHA-1 values. It does not validate production runtime, execute Triggers, or prove that the programme target is complete.

## Next implementation gate

After Owner review, the next bounded stage is to reconcile the canonical Trigger registry design against the existing Child Work Unit evidence without manufacturing placeholder records. Any registry implementation must preserve stable IDs, fail closed on missing/duplicate records, and require Owner approval plus implementation and acceptance evidence before activation.

---

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
