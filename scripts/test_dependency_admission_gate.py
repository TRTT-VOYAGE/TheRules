#!/usr/bin/env python3
"""Offline, fail-closed dependency admission gate; no network or package installation."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ALLOWED_LICENSES = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "0BSD"}
REQUIRED_FIELDS = {
    "name", "version", "source_url", "source_commit", "license",
    "maintained_at", "provenance_verified", "vulnerability_scan",
    "paid_service_required", "owner_approval",
}

def review_dependency(item: dict) -> str:
    if not isinstance(item, dict) or not REQUIRED_FIELDS.issubset(item):
        return "BLOCKED_INCOMPLETE_EVIDENCE"
    if item["paid_service_required"] is not False:
        return "BLOCKED_NONZERO_COST_OR_UNKNOWN"
    if item["license"] not in ALLOWED_LICENSES:
        return "BLOCKED_LICENSE_REVIEW"
    if not item["source_url"] or not item["source_commit"]:
        return "BLOCKED_PROVENANCE"
    if item["provenance_verified"] is not True:
        return "BLOCKED_PROVENANCE"
    if item["maintained_at"] in (None, "", "unknown"):
        return "BLOCKED_MAINTENANCE"
    if item["vulnerability_scan"] != "PASS_ZERO_KNOWN":
        return "BLOCKED_VULNERABILITY_REVIEW"
    if item["owner_approval"] is not True:
        return "BLOCKED_OWNER_APPROVAL"
    return "ELIGIBLE_FOR_SCOPED_REVIEW"

def main() -> int:
    path = Path(__file__).resolve().parents[1] / "fixtures" / "dependency-gate" / "fixtures.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    failures = 0
    for case in cases:
        actual = review_dependency(case["dependency"])
        if actual == case["expected"]:
            print(f"PASS {case['id']}")
        else:
            failures += 1
            print(f"FAIL {case['id']}")
    print(f"RESULT: {len(cases) - failures}/{len(cases)} synthetic dependency cases passed")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
