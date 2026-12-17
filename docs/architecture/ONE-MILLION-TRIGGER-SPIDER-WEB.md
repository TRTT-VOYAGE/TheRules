<div align="center">

![One-Million Trigger Spider Web](../../assets/brand/one-million-trigger-spider-web.svg)

![One-Million Trigger master tree](../../assets/brand/trigger-explorer-master-tree.svg)

# ONE-MILLION TRIGGER SPIDER WEB

**ARCHITECTURE · ROUTING · GOVERNANCE · EXECUTION BOUNDARIES**

**Visual navigation:** [20-domain SVG gallery](ONE-MILLION-TRIGGER-DOMAIN-GALLERY.md) · [Interactive Trigger Explorer](../../trigger-explorer/index.html) · [Module guide](../../trigger-explorer/README.md).

> Model boundary: the 20-domain tree describes structural taxonomy; the Spider Web capacity profiles describe a separate routing model. Neither is evidence that one million automations are active.

</div>

## 1. Objective

Provide one deterministic control plane for up to 1,000,000 logical Trigger identities, operated through a configurable pool of 200–500 Master Triggers. The system must not require one million separately authored automation programs or one million duplicated configuration objects.

## 2. Capacity profiles

| Master Trigger count | Logical slots per master | Total logical slots |
|---:|---:|---:|
| 200 (default) | 5,000 | 1,000,000 |
| 250 | 4,000 | 1,000,000 |
| 500 | 2,000 | 1,000,000 |

These are deterministic routing capacities, not measured throughput, concurrent execution capacity, or a claim that one million workflows are implemented.

## 3. Spider Web layers

1. **Owner Control Plane** — approves definitions, permissions, activation, and release.
2. **Master Trigger Registry** — stores 200–500 reviewed controller definitions and their assigned ranges.
3. **Router / Orchestrator** — resolves an ID, checks policy, and selects exactly one controller.
4. **Logical Capability Catalog** — derives domain, branch, module, and slot metadata without materializing every slot as a record.
5. **Execution Plane (future gated component)** — queues approved work, enforces idempotency and concurrency, and invokes allow-listed handlers.
6. **Evidence Plane** — records request identity, selected controller, policy decision, result, timestamps, and recovery references.

## 4. Deterministic routing contract

For one-based logical sequence number `s), total capacity `N = 1,000,000`, and master count `M`:

```text
master_index = floor(((s - 1) × M) / N)
master_slot  = s - floor((master_index × N) / M)
```

The implementation uses equivalent integer arithmetic. The master ranges are contiguous, non-overlapping, and balanced. With 200 masters each range has 5,000 IDs; with 500 each has 2,000 IDs.

## 5. Request lifecycle

```text
REQUEST
  -> Validate Trigger ID
  -> Resolve Master Trigger
  -> Check owner-approved policy (future)
  -> Enqueue idempotent job (future)
  -> Execute allow-listed handler (future)
  -> Verify result (future)
  -> Append immutable evidence (future)
```

The current reference router stops after resolution and explicitly returns `ROUTED_NOT_EXECUTED`. It must never imply that downstream steps ran.

## 6. Reliability and safety requirements before production

- **Authorization:** tenant and role checks; least-privilege service identities; no secrets in repository files.
- **Approval:** AI-generated definitions remain DRAFT until Owner approval; activation requires implementation SHA and acceptance evidence.
- **Idempotency:** stable request key and deduplication window for every side-effecting operation.
- **Queue control:** bounded concurrency, backpressure, retry budgets, dead-letter handling, and per-tenant quotas.
- **Failure isolation:** circuit breakers, timeouts, cancellation, and dependency health checks.
- **Audit:** append-only decision and execution events; redact sensitive payloads.
- **Recovery:** replay only idempotent, authorized jobs; retain correlation IDs and recovery evidence.
- **Observability:** queue depth, latency percentiles, error rate, retry count, saturation, and per-controller health.
- **Security testing:** tenant-isolation, authorization bypass, injection, replay, and secret-scanning tests.
- **Scale testing:** staged load tests at 1k/10k/100k/1m logical lookups; report throughput and p50/p95/p99 latency rather than assuming capacity.

## 7. Data model

A Master Trigger definition should include: stable ID, name, owner, assigned inclusive range, allowed capability family, input schema reference, handler reference, required permission, lifecycle status, version, implementation commit, acceptance evidence, and audit policy.

A logical Trigger identity is derived from its ID and routing contract. It is not considered an active Trigger record unless the canonical Registry contains an approved record with required evidence.

## 8. Acceptance criteria

- [x] Deterministic routing reference implementation exists.
- [x] 200- and 500-controller profiles cover exactly one million IDs.
- [x] Invalid IDs and invalid controller counts fail closed.
- [x] Unit tests cover boundaries and full-range arithmetic.
- [ ] Registry-backed Owner-approved Master Trigger definitions.
- [ ] Authenticated API and tenant isolation.
- [ ] Durable queue, idempotency, retries, and dead-letter policy.
- [ ] Allow-listed execution handlers and explicit activation workflow.
- [ ] Append-only production audit and recovery evidence.
- [ ] Security and staged load tests with published results.

## 9. Truth boundary

**Implemented in this PR:** deterministic ID-to-master routing reference and unit tests.

**Not implemented:** production execution, live integrations, distributed queue, database persistence, tenant authorization, or one million active automations. No performance claim is made until load tests run and evidence is published.
