#!/usr/bin/env python3
"""Regression-test all published JSON Schema contracts and their fixtures."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def content_fixture(name: str, fixtures: dict):
    value = copy.deepcopy(fixtures[name])
    if "$case" in value:
        value = copy.deepcopy(fixtures[value["$case"]])
    if "remove" in value:
        parent = value["remove"].split(".")
        target = value
        # Resolve against the copied base fixture, not the mutation descriptor.
        value = copy.deepcopy(fixtures["valid_review"])
        for part in parent[:-1]:
            target = value[int(part)] if isinstance(value, list) else value[part]
        if isinstance(target, list):
            target.pop(int(parent[-1]))
        else:
            target.pop(parent[-1])
    if "set" in value:
        mutation = value.pop("set")
        for key, item in mutation.items():
            value[key] = item
    value.pop("$case", None)
    value.pop("remove", None)
    return value


class SchemaRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry_schema = load_json(SCHEMAS / "trtt-programme-trigger-registry-v1.schema.json")
        cls.routing_schema = load_json(SCHEMAS / "spider-web-routing.schema.json")
        cls.content_schema = load_json(SCHEMAS / "content-work-item-v1.schema.json")
        cls.checker = FormatChecker()

    def validator(self, schema):
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema, format_checker=self.checker)

    def test_all_three_schemas_are_valid_draft_2020_12(self):
        for schema in (self.registry_schema, self.routing_schema, self.content_schema):
            with self.subTest(schema=schema.get("title")):
                Draft202012Validator.check_schema(schema)

    def test_registry_record_accepts_valid_extreme_boundaries(self):
        validator = self.validator(self.registry_schema)
        for batch, slot in (("00001", "001"), ("10000", "100")):
            record = {
                "schema_version": "1.0", "programme_id": "TRTT-P0000000001",
                "owner_batch_id": f"TRTT-O{batch}", "child_unit_id": f"TRTT-O{batch}-WU{slot}",
                "sequence": 1, "owner": "TRTT-VOYAGE", "repository": "TRTT-VOYAGE/TheRules",
                "title": "Synthetic schema fixture", "objective": "Validate boundary constraints.",
                "status": "planned", "risk_tier": "low", "read_scope": [], "write_scope": [],
                "dependencies": [], "acceptance_criteria": ["Schema accepts valid boundary record."],
                "evidence": [], "idempotency_key": "trtt:programme:fixture-0001",
                "approval_required": False, "approval_status": "not_required",
                "created_at": "2026-12-16T00:00:00Z", "updated_at": "2026-12-16T00:00:00Z",
            }
            validator.validate(record)

    def test_registry_rejects_out_of_range_batch_and_slot(self):
        validator = self.validator(self.registry_schema)
        base = {
            "schema_version": "1.0", "programme_id": "TRTT-P0000000001",
            "owner_batch_id": "TRTT-O00001", "child_unit_id": "TRTT-O00001-WU001",
            "sequence": 1, "owner": "TRTT-VOYAGE", "repository": "TRTT-VOYAGE/TheRules",
            "title": "Synthetic schema fixture", "objective": "Validate rejected boundaries.",
            "status": "planned", "risk_tier": "low", "read_scope": [], "write_scope": [],
            "dependencies": [], "acceptance_criteria": ["Reject invalid bounds."], "evidence": [],
            "idempotency_key": "trtt:programme:fixture-0002", "approval_required": False,
            "approval_status": "not_required", "created_at": "2026-12-16T00:00:00Z",
            "updated_at": "2026-12-16T00:00:00Z",
        }
        for field, invalid in (("owner_batch_id", "TRTT-O00000"),
                               ("owner_batch_id", "TRTT-O10001"),
                               ("child_unit_id", "TRTT-O00001-WU000"),
                               ("child_unit_id", "TRTT-O00001-WU101")):
            record = copy.deepcopy(base)
            record[field] = invalid
            with self.subTest(field=field, invalid=invalid):
                self.assertFalse(validator.is_valid(record))

    def test_spider_web_routing_contract_accepts_canonical_safe_profile(self):
        instance = {
            "schema_version": "1.0.0", "logical_capacity": 1000000,
            "master_count_min": 200, "master_count_max": 500, "default_master_count": 200,
            "id_pattern": "^T-(?:[0-9]{6}|1000000)$",
            "routing_status": "ROUTED_NOT_EXECUTED", "execution_enabled": False,
            "profiles": [{"master_count": 200, "slots_per_master": 5000, "total_slots": 1000000}],
        }
        self.validator(self.routing_schema).validate(instance)

    def test_spider_web_routing_rejects_execution_enabled(self):
        instance = {
            "schema_version": "1.0.0", "logical_capacity": 1000000,
            "master_count_min": 200, "master_count_max": 500, "default_master_count": 200,
            "id_pattern": "^T-(?:[0-9]{6}|1000000)$",
            "routing_status": "ROUTED_NOT_EXECUTED", "execution_enabled": True,
        }
        self.assertFalse(self.validator(self.routing_schema).is_valid(instance))

    def test_content_work_item_valid_and_invalid_fixtures(self):
        schema = self.validator(self.content_schema)
        fixtures = load_json(ROOT / "fixtures/content-work-item/fixtures.json")
        for name in ("valid_review", "valid_approved_not_published"):
            with self.subTest(fixture=name):
                self.assertTrue(schema.is_valid(fixtures[name]), list(schema.iter_errors(fixtures[name])))
        invalid_cases = {
            "invalid_unknown_property": lambda x: x.update({"unapproved_extra": "no"}),
            "invalid_missing_provenance": lambda x: x["sources"][0].pop("canonical_url"),
            "invalid_workflow_state": lambda x: x.update({"editorial_state": "PUBLISHED"}),
            "invalid_publication_without_authorization": lambda x: x.update({
                "publication_authorization": {"authorized": True, "authorization_ref": None, "authorized_revision": None}
            }),
            "invalid_empty_sources": lambda x: x.update({"sources": []}),
        }
        for name, mutate in invalid_cases.items():
            candidate = copy.deepcopy(fixtures["valid_review"])
            mutate(candidate)
            with self.subTest(fixture=name):
                self.assertFalse(schema.is_valid(candidate))

    def test_approved_content_requires_approval_metadata(self):
        schema = self.validator(self.content_schema)
        candidate = copy.deepcopy(load_json(ROOT / "fixtures/content-work-item/fixtures.json")["valid_approved_not_published"])
        candidate["approval"]["approved_revision"] = None
        self.assertFalse(schema.is_valid(candidate))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SchemaRegressionTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)
