#!/usr/bin/env python3
"""Validate the archive-derived one-million Trigger source catalogue."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


EXPECTED_REPOSITORY = "TRTT-VOYAGE/TheRules"
EXPECTED_CAPACITY = 1_000_000
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")


def git_blob_sha1(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + bytes([0])
    return hashlib.sha1(header + data).hexdigest()


def validate_catalog(catalog: dict, repo_root: Path) -> list[str]:
    errors: list[str] = []
    if catalog.get("repository") != EXPECTED_REPOSITORY:
        errors.append("repository must identify TRTT-VOYAGE/TheRules")

    model = catalog.get("programme_model", {})
    if model.get("programme_trigger_target") != EXPECTED_CAPACITY:
        errors.append("programme_trigger_target must remain 1,000,000")
    if model.get("owner_trigger_batch_size") != 100:
        errors.append("owner_trigger_batch_size must remain 100")
    if model.get("child_work_units_per_owner_trigger") != 100:
        errors.append("child_work_units_per_owner_trigger must remain 100")
    if model.get("derived_owner_trigger_batches_if_every_slot_maps_to_one_distinct_programme_trigger") != 10_000:
        errors.append("derived batch arithmetic must be 10,000 and explicitly conditional")

    hierarchy = model.get("structural_hierarchy", {})
    structural_total = (
        hierarchy.get("domains", 0)
        * hierarchy.get("branches_per_domain", 0)
        * hierarchy.get("modules_per_branch", 0)
        * hierarchy.get("slots_per_module", 0)
    )
    if structural_total != EXPECTED_CAPACITY or hierarchy.get("calculated_structural_slots") != structural_total:
        errors.append("structural hierarchy must reconcile to exactly 1,000,000 reserved slots")

    registry = model.get("registry_layout", {})
    if registry.get("shard_count", 0) * registry.get("max_records_per_shard", 0) != EXPECTED_CAPACITY:
        errors.append("registry shard capacity must reconcile to 1,000,000")
    if registry.get("maximum_capacity") != EXPECTED_CAPACITY:
        errors.append("registry maximum_capacity must remain 1,000,000")
    if registry.get("status") != "DESIGN_ONLY":
        errors.append("registry layout must remain DESIGN_ONLY")

    routing = model.get("routing_reference", {})
    if not (200 <= routing.get("master_count_min", 0) <= routing.get("master_count_max", 0) <= 500):
        errors.append("routing reference must stay within the documented 200–500 controller range")
    if routing.get("execution_status") != "ROUTED_NOT_EXECUTED":
        errors.append("routing reference must not imply execution")

    sources = catalog.get("sources")
    if not isinstance(sources, list) or not sources:
        return errors + ["sources must be a non-empty array"]

    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    root = repo_root.resolve()
    for index, source in enumerate(sources):
        label = f"sources[{index}]"
        source_id = source.get("source_id")
        relative_path = source.get("path")
        expected_sha = source.get("blob_sha")

        if not isinstance(source_id, str) or not re.fullmatch(r"SRC-[0-9]{3}", source_id):
            errors.append(f"{label}: invalid source_id")
        elif source_id in seen_ids:
            errors.append(f"{label}: duplicate source_id {source_id}")
        else:
            seen_ids.add(source_id)

        if not isinstance(relative_path, str) or not relative_path:
            errors.append(f"{label}: path is required")
            continue
        path_obj = Path(relative_path)
        if path_obj.is_absolute() or ".." in path_obj.parts:
            errors.append(f"{label}: path must be safe and repository-relative")
            continue
        if relative_path in seen_paths:
            errors.append(f"{label}: duplicate source path {relative_path}")
        seen_paths.add(relative_path)

        candidate = (root / path_obj).resolve()
        if root not in candidate.parents:
            errors.append(f"{label}: path escapes repository root")
            continue
        if not candidate.is_file():
            errors.append(f"{label}: source file is missing: {relative_path}")
            continue
        if not isinstance(expected_sha, str) or not SHA1_RE.fullmatch(expected_sha):
            errors.append(f"{label}: blob_sha must be a 40-character lowercase SHA-1")
            continue
        actual_sha = git_blob_sha1(candidate.read_bytes())
        if actual_sha != expected_sha:
            errors.append(f"{label}: Git blob SHA mismatch for {relative_path}")

        expected_url = f"https://github.com/{EXPECTED_REPOSITORY}/blob/main/{relative_path}"
        if source.get("url") != expected_url:
            errors.append(f"{label}: URL must point to the canonical main-branch source")
        if source.get("source_status") != "FETCHED_FROM_GITHUB_MAIN":
            errors.append(f"{label}: source_status must preserve its read-back provenance")
        if source.get("preservation") != "READ_ONLY_SOURCE":
            errors.append(f"{label}: source must remain read-only")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository checkout root")
    parser.add_argument("--catalog", type=Path, default=Path("registry/programme-source-catalog.json"))
    args = parser.parse_args(argv)
    catalog_path = args.catalog if args.catalog.is_absolute() else args.root / args.catalog

    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read catalogue: {exc}", file=sys.stderr)
        return 1

    errors = validate_catalog(catalog, args.root)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {len(catalog['sources'])} source files and programme arithmetic validated.")
    print("LIMIT: this validates source identity and design arithmetic, not runtime execution.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
