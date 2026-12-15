import copy
import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.validate_programme_source_catalog import git_blob_sha1, validate_catalog


def fixture_catalog(root: Path) -> dict:
    source_path = root / "docs" / "source.md"
    source_path.parent.mkdir(parents=True, exist_ok=True)
    source_path.write_text("source evidence\n", encoding="utf-8")
    sha = git_blob_sha1(source_path.read_bytes())
    return {
        "repository": "TRTT-VOYAGE/TheRules",
        "programme_model": {
            "programme_trigger_target": 1_000_000,
            "owner_trigger_batch_size": 100,
            "child_work_units_per_owner_trigger": 100,
            "derived_owner_trigger_batches_if_every_slot_maps_to_one_distinct_programme_trigger": 10_000,
            "structural_hierarchy": {
                "domains": 20, "branches_per_domain": 10, "modules_per_branch": 10,
                "slots_per_module": 500, "calculated_structural_slots": 1_000_000,
            },
            "registry_layout": {
                "shard_count": 100, "max_records_per_shard": 10_000,
                "maximum_capacity": 1_000_000, "status": "DESIGN_ONLY",
            },
            "routing_reference": {
                "master_count_min": 200, "master_count_max": 500,
                "status": "ROUTING_REFERENCE_ONLY", "execution_status": "ROUTED_NOT_EXECUTED",
            },
        },
        "sources": [{
            "source_id": "SRC-001", "path": "docs/source.md",
            "url": "https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/source.md",
            "blob_sha": sha, "source_status": "FETCHED_FROM_GITHUB_MAIN",
            "preservation": "READ_ONLY_SOURCE",
        }],
    }


class ProgrammeSourceCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.catalog = fixture_catalog(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_catalog_and_exact_git_blob_hash_pass(self):
        self.assertEqual(validate_catalog(self.catalog, self.root), [])

    def test_duplicate_source_id_is_rejected(self):
        duplicate = copy.deepcopy(self.catalog["sources"][0])
        self.catalog["sources"].append(duplicate)
        errors = validate_catalog(self.catalog, self.root)
        self.assertTrue(any("duplicate source_id" in error for error in errors))

    def test_blob_hash_mismatch_is_rejected(self):
        self.catalog["sources"][0]["blob_sha"] = "0" * 40
        errors = validate_catalog(self.catalog, self.root)
        self.assertTrue(any("Git blob SHA mismatch" in error for error in errors))

    def test_path_traversal_is_rejected(self):
        self.catalog["sources"][0]["path"] = "../outside.md"
        errors = validate_catalog(self.catalog, self.root)
        self.assertTrue(any("safe and repository-relative" in error for error in errors))

    def test_structural_capacity_mismatch_is_rejected(self):
        self.catalog["programme_model"]["structural_hierarchy"]["slots_per_module"] = 499
        errors = validate_catalog(self.catalog, self.root)
        self.assertTrue(any("structural hierarchy" in error for error in errors))

    def test_registry_must_not_claim_runtime_status(self):
        self.catalog["programme_model"]["registry_layout"]["status"] = "ACTIVE"
        errors = validate_catalog(self.catalog, self.root)
        self.assertTrue(any("DESIGN_ONLY" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
