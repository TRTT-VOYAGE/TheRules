"""Deterministic routing from logical Trigger IDs to a compact Master Trigger set.

This module routes identities only. It does not execute automations, call tools,
or mark logical slots as implemented/active.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import re

TOTAL_LOGICAL_TRIGGERS = 1_000_000
MIN_MASTER_TRIGGERS = 200
MAX_MASTER_TRIGGERS = 500
TRIGGER_ID_PATTERN = re.compile(r"^T-(?:[0-9]{6}|1000000)$")


@dataclass(frozen=True)
class MasterTrigger:
    master_trigger_id: str
    ordinal: int
    first_sequence: int
    last_sequence: int
    capacity: int


@dataclass(frozen=True)
class Route:
    logical_trigger_id: str
    master_trigger_id: str
    master_slot: int
    master_capacity: int
    status: str = "ROUTED_NOT_EXECUTED"
    execution_enabled: bool = False


def validate_master_count(master_count: int) -> None:
    if isinstance(master_count, bool) or not isinstance(master_count, int):
        raise TypeError("master_count must be an integer")
    if not MIN_MASTER_TRIGGERS <= master_count <= MAX_MASTER_TRIGGERS:
        raise ValueError(
            f"master_count must be between {MIN_MASTER_TRIGGERS} and {MAX_MASTER_TRIGGERS}"
        )


def parse_trigger_id(trigger_id: str) -> int:
    if not isinstance(trigger_id, str) or not TRIGGER_ID_PATTERN.fullmatch(trigger_id):
        raise ValueError("Trigger ID must be T-000001 through T-1000000")
    sequence = int(trigger_id[2:])
    if not 1 <= sequence <= TOTAL_LOGICAL_TRIGGERS:
        raise ValueError("Trigger ID is outside the supported logical range")
    return sequence


def build_master_catalog(master_count: int = 200) -> tuple[MasterTrigger, ...]:
    """Build compact, contiguous ranges; never materialize one million records."""
    validate_master_count(master_count)
    catalog = []
    for index in range(master_count):
        first = (index * TOTAL_LOGICAL_TRIGGERS) // master_count + 1
        last = ((index + 1) * TOTAL_LOGICAL_TRIGGERS) // master_count
        catalog.append(
            MasterTrigger(
                master_trigger_id=f"MT-{index + 1:03d}",
                ordinal=index + 1,
                first_sequence=first,
                last_sequence=last,
                capacity=last - first + 1,
            )
        )
    return tuple(catalog)


def resolve_trigger(trigger_id: str, master_count: int = 200) -> Route:
    """Resolve a logical ID to one Master Trigger using deterministic range math."""
    sequence = parse_trigger_id(trigger_id)
    validate_master_count(master_count)
    master_index = ((sequence - 1) * master_count) // TOTAL_LOGICAL_TRIGGERS
    master = build_master_catalog(master_count)[master_index]
    return Route(
        logical_trigger_id=trigger_id,
        master_trigger_id=master.master_trigger_id,
        master_slot=sequence - master.first_sequence + 1,
        master_capacity=master.capacity,
    )


def catalog_as_dicts(master_count: int = 200) -> list[dict[str, int | str]]:
    """Serializable compact catalog for inspection and tests."""
    return [asdict(master) for master in build_master_catalog(master_count)]
