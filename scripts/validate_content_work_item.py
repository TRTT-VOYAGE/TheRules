#!/usr/bin/env python3
"""Offline JSON Schema validator. Requires Python 3 and jsonschema 4.x."""
import copy, json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "schemas/content-work-item-v1.schema.json").read_text(encoding="utf-8"))
fixtures = json.loads((ROOT / "fixtures/content-work-item/fixtures.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema, format_checker=FormatChecker())
def materialize(case):
    if isinstance(case, dict) and "$case" in case:
        value = materialize(fixtures[case["$case"]])
        if "unapproved_extra" in case: value["unapproved_extra"] = case["unapproved_extra"]
        if "remove" in case:
            parts = case["remove"].split(".")
            target = value
            for part in parts[:-1]: target = target[int(part)] if part.isdigit() else target[part]
            target.pop(parts[-1])
        for key, item in case.get("set", {}).items(): value[key] = item
        return value
    return copy.deepcopy(case)
expected = {name: name.startswith("valid_") for name in fixtures}
for name, case in fixtures.items():
    errors = list(validator.iter_errors(materialize(case)))
    passed = (not errors) == expected[name]
    if not passed:
        print(f"FAIL {name}: expected {'VALID' if expected[name] else 'INVALID'}, got {'VALID' if not errors else 'INVALID'}")
        raise SystemExit(1)
    print(f"PASS {name}: {'VALID' if not errors else 'REJECTED'}")
print(f"PASS Draft 2020-12 schema; {len(fixtures)} cases; {sum(expected.values())} valid, {len(fixtures)-sum(expected.values())} invalid")
