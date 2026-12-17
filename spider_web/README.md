<div align="center">

![Spider Web Runtime Architecture](../assets/brand/one-million-trigger-spider-web.svg)

# ONE-MILLION TRIGGER · SPIDER WEB RUNTIME

**200–500 MASTER CONTROLS · 1,000,000 LOGICAL ROUTES**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

</div>

## Purpose

Replace one-by-one manual Trigger handling with deterministic routing. A Master Trigger owns a contiguous range of logical Trigger IDs: 200 controllers × 5,000 slots by default, or 500 × 2,000 slots.

## Current implementation boundary

- The Python router resolves a logical ID to a Master Trigger and local slot.
- It computes ranges without creating one million duplicated records.
- It returns `ROUTED_NOT_EXECUTED`; execution is deliberately disabled.
- No external actions, credentials, background workers, customer data, or production integrations are invoked.

This is a working routing reference, **not** a production automation runtime and not proof that one million automations exist.

## Quick start

```bash
python -m unittest discover -s spider_web/tests -v
```

```python
from spider_web.router import resolve_trigger
print(resolve_trigger("T-000001", master_count=200))
```

## Contracts

- IDs remain globally unique and reserved: `T-000001` through `T-1000000`.
- Master count is configurable only from 200 through 500.
- Every logical ID maps to exactly one Master Trigger.
- Master ranges are contiguous, non-overlapping, and cover the full million-slot space.
- Routing is deterministic for a fixed master count.
- Routing is not approval, activation, or execution.
- AI may propose; the Owner approves activation.

## Further reading

- [Architecture and lifecycle](../docs/architecture/ONE-MILLION-TRIGGER-SPIDER-WEB.md)
- [Machine-readable contract](../schemas/spider-web-routing.schema.json)
- [Router implementation](router.py)
- [Automated tests](tests/test_router.py)
- [Structural Trigger Explorer](../trigger-explorer/index.html)
