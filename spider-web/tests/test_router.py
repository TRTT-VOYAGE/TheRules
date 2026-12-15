import unittest

from spider_web.router import (
    MAX_MASTER_TRIGGERS,
    MIN_MASTER_TRIGGERS,
    TOTAL_LOGICAL_TRIGGERS,
    build_master_catalog,
    resolve_trigger,
)


class SpiderWebRouterTests(unittest.TestCase):
    def test_default_200_masters_cover_exactly_one_million_slots(self):
        catalog = build_master_catalog()
        self.assertEqual(len(catalog), 200)
        self.assertEqual(sum(item.capacity for item in catalog), TOTAL_LOGICAL_TRIGGERS)
        self.assertEqual(catalog[0].first_sequence, 1)
        self.assertEqual(catalog[-1].last_sequence, TOTAL_LOGICAL_TRIGGERS)
        self.assertTrue(all(item.capacity == 5000 for item in catalog))

    def test_500_masters_cover_exactly_one_million_slots(self):
        catalog = build_master_catalog(500)
        self.assertEqual(len(catalog), 500)
        self.assertEqual(sum(item.capacity for item in catalog), TOTAL_LOGICAL_TRIGGERS)
        self.assertTrue(all(item.capacity == 2000 for item in catalog))

    def test_first_and_last_ids_resolve(self):
        first = resolve_trigger("T-000001")
        last = resolve_trigger("T-1000000")
        self.assertEqual((first.master_trigger_id, first.master_slot), ("MT-001", 1))
        self.assertEqual((last.master_trigger_id, last.master_slot), ("MT-200", 5000))
        self.assertFalse(first.execution_enabled)
        self.assertEqual(first.status, "ROUTED_NOT_EXECUTED")

    def test_boundary_routes_are_contiguous(self):
        self.assertEqual(resolve_trigger("T-005000").master_trigger_id, "MT-001")
        self.assertEqual(resolve_trigger("T-005001").master_trigger_id, "MT-002")
        self.assertEqual(resolve_trigger("T-010000").master_trigger_id, "MT-002")
        self.assertEqual(resolve_trigger("T-010001").master_trigger_id, "MT-003")

    def test_500_master_mode_boundary(self):
        self.assertEqual(resolve_trigger("T-002000", 500).master_trigger_id, "MT-001")
        self.assertEqual(resolve_trigger("T-002001", 500).master_trigger_id, "MT-002")

    def test_invalid_ids_are_rejected(self):
        for value in ("T-000000", "T-1000001", "T-12345", "1000000", "", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    resolve_trigger(value)

    def test_master_count_is_bounded(self):
        for count in (MIN_MASTER_TRIGGERS - 1, MAX_MASTER_TRIGGERS + 1, 0):
            with self.subTest(count=count):
                with self.assertRaises(ValueError):
                    build_master_catalog(count)


if __name__ == "__main__":
    unittest.main()
