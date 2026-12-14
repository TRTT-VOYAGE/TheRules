#!/usr/bin/env python3
"""Validate the canonical Trigger Registry index and its shard routing map.

This validates the index only. Physical shard record files are intentionally
not populated by the blueprint PR and are not represented as present.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unittest
from pathlib import Path


ID_PATTERN = re.compile(r"^T-(?:[0-9]{6}|1000000)$")
SHARD_COUNT = 100
RANGE_SIZE = 10_000
MIN_ID = 1
MAX_ID = 1_000_000


def numeric_id(value: str) -> int:
    if not isinstance(value, str) or not ID_PATTERN.fullmatch(value):
        raise ValueError(f"invalid Trigger ID format: {value!r}")
    number = int(value[2:])
    if not MIN_ID <= number <= MAX_ID:
        raise ValueError(f"Trigger ID outside allowed range: {value!r}")
    return number


def validate_index(index: dict) -> None:
    if not isinstance(index, dict):
        raise ValueError("registry index must be a JSON object")

    policy = index.get("id_policy")
    if not isinstance(policy, dict):
        raise ValueError("id_policy is required")
    if policy.get("pattern") != ID_PATTERN.pattern:
        raise ValueError("id_policy.pattern does not match the canonical ID boundary")
    if policy.get("first_id") != "T-000001" or policy.get("last_id") != "T-1000000":
        raise ValueError("id_policy first_id/last_id do not match the canonical bounds")
    if policy.get("numeric_min") != MIN_ID or policy.get("numeric_max") != MAX_ID:
        raise ValueError("id_policy numeric bounds are missing or incorrect")
    for sample in ("T-000001", "T-999999", "T-1000000"):
        numeric_id(sample)
    for invalid in ("T-000000", "T-1000001", "T-0000010", "T-ABCDEF"):
        try:
            numeric_id(invalid)
        except ValueError:
            pass
        else:
            raise ValueError(f"invalid boundary fixture was accepted: {invalid}")

    shards = index.get("shards")
    if not isinstance(shards, list) or len(shards) != SHARD_COUNT:
        raise ValueError(f"expected exactly {SHARD_COUNT} shard descriptors")

    seen_paths: set[str] = set()
    expected_start = MIN_ID
    for position, shard in enumerate(shards, start=1):
        if not isinstance(shard, dict):
            raise ValueError(f"shard descriptor {position} must be an object")
        shard_id = shard.get("shard_id")
        id_range = shard.get("id_range")
        if not isinstance(id_range, dict):
            raise ValueError(f"shard {position} is missing id_range")

        start = numeric_id(id_range.get("from"))
        end = numeric_id(id_range.get("to"))
        if start != expected_start:
            raise ValueError(f"gap or overlap before shard {position}: expected {expected_start}, got {start}")
        if end - start + 1 != RANGE_SIZE:
            raise ValueError(f"shard {position} must cover exactly {RANGE_SIZE} IDs")

        expected_shard_id = f"SHARD-{start:06d}-{end:06d}"
        expected_path = f"registry/shards/triggers-shard-{start:06d}-{end:06d}.json"
        if shard_id != expected_shard_id:
            raise ValueError(f"unexpected shard_id at position {position}: {shard_id!r}")
        if shard.get("path") != expected_path:
            raise ValueError(f"unexpected shard path at position {position}")
        if shard.get("record_count_limit") != RANGE_SIZE:
            raise ValueError(f"invalid record_count_limit at position {position}")
        if expected_path in seen_paths:
            raise ValueError(f"duplicate shard path: {expected_path}")
        seen_paths.add(expected_path)
        expected_start = end + 1

    if expected_start != MAX_ID + 1:
        raise ValueError("shard map does not end at the canonical maximum ID")


class RegistryIndexTests(unittest.TestCase):
    def valid_index(self) -> dict:
        shards = []
        for start in range(1, MAX_ID + 1, RANGE_SIZE):
            end = start + RANGE_SIZE - 1
            shards.append({
                "shard_id": f"SHARD-{start:06d}-{end:06d}",
                "id_range": {"from": f"T-{start:06d}", "to": f"T-{end:06d}"},
                "path": f"registry/shards/triggers-shard-{start:06d}-{end:06d}.json",
                "record_count_limit": RANGE_SIZE,
            })
        return {
            "id_policy": {
                "pattern": ID_PATTERN.pattern,
                "first_id": "T-000001",
                "last_id": "T-1000000",
                "numeric_min": MIN_ID,
                "numeric_max": MAX_ID,
            },
            "shards": shards,
        }

    def test_valid_complete_shard_map(self):
        validate_index(self.valid_index())

    def test_seven_digit_final_id_is_valid(self):
        self.assertEqual(numeric_id("T-1000000"), MAX_ID)

    def test_out_of_range_ids_are_rejected(self):
        for value in ("T-000000", "T-1000001", "T-0000010"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                numeric_id(value)

    def test_wrong_pattern_is_rejected(self):
        index = self.valid_index()
        index["id_policy"]["pattern"] = "^T-[0-9]{6}$"
        with self.assertRaises(ValueError):
            validate_index(index)

    def test_missing_shard_is_rejected(self):
        index = self.valid_index()
        index["shards"].pop()
        with self.assertRaises(ValueError):
            validate_index(index)

    def test_gap_or_overlap_is_rejected(self):
        index = self.valid_index()
        index["shards"][1]["id_range"]["from"] = "T-010003"
        with self.assertRaises(ValueError):
            validate_index(index)

    def test_wrong_shard_path_is_rejected(self):
        index = self.valid_index()
        index["shards"][0]["path"] = "registry/shards/wrong.json"
        with self.assertRaises(ValueError):
            validate_index(index)

    def test_wrong_numeric_bounds_are_rejected(self):
        index = self.valid_index()
        index["id_policy"]["numeric_max"] = 999999
        with self.assertRaises(ValueError):
            validate_index(index)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", type=Path, help="path to the canonical registry index JSON")
    parser.add_argument("--test", action="store_true", help="run validator unit tests")
    args = parser.parse_args()

    if args.test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(RegistryIndexTests)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        if not result.wasSuccessful():
            return 1

    if args.index:
        try:
            with args.index.open(encoding="utf-8") as handle:
                index = json.load(handle)
            validate_index(index)
        except (OSError, json.JSONDecodeError, ValueError) as error:
            print(f"FAIL: {error}", file=sys.stderr)
            return 1
        print(f"PASS: {args.index} — {SHARD_COUNT} contiguous descriptors, ID range {MIN_ID}–{MAX_ID}.")
        print("NOTE: this validates the index map only; physical shard files are not asserted to exist.")
    elif not args.test:
        parser.error("provide --index and/or --test")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
