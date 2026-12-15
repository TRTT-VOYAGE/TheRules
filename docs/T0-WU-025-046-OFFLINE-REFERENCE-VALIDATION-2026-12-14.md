

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-025 and WU-027–WU-046 — Offline Reference Validation

**Date:** 2026-12-14
**Repository:** `TRTT-VOYAGE/TheRules`
**Script:** [verify_t0_batch_prerequisites.py](../scripts/verify_t0_batch_prerequisites.py)
**Git blob SHA:** `c3db61710ae18e6edc31d078c3ab2dd7cd05e204`
**Runtime:** Python 3.13.5 · Python standard library only

## Execution result

The exact script bytes committed to the PR branch were reconstructed and run locally.

- **21/21 unittest cases passed.**
- The test set covers canonical paths, dependency cycles, exact 100-slot manifest reconciliation, deterministic import/export checksums, lifecycle/evidence gates, append-only event hashes, projection rebuild, idempotency key derivation, atomic event append, retention retrieval, queue admission/order, concurrent claims, lease expiry, checkpoint validation/resume, and concurrent sequence allocation.
- No third-party package, GitHub Actions workflow, paid service, database, external API or production runtime was added.

## Child-unit status supported by these tests

- **TESTED:** WU-025, WU-027–WU-036, and WU-038–WU-046.
- **NOT ACCEPTED / REMAINS PLANNED:** WU-037. Its current test proves that changed intent produces a different derived key, but it does not yet test rejection of two conflicting payloads submitted under the same explicitly reused key.
- WU-029, WU-032, WU-038, WU-040, WU-043 and WU-046—the previously recorded prerequisite gates for WU-061–WU-080—now have reference-model tests.

## Important limits

This is an offline reference model for governance contracts, not a production queue, distributed lock, database, durable event store, scheduler or worker. The concurrency checks are process-local Python thread simulations; they do not prove cross-process or distributed atomicity. The retention policy is deliberately append-only and does not implement a production archive/pruning service. The checkpoint test validates a saved record and next-step handoff, not a real interrupted deployment or external side effect.

No million-record performance run, long-duration soak, production backup/restore, live GitHub write-policy enforcement or real runtime integration is claimed. Those remain separate acceptance gates.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
