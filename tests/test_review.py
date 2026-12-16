import json
import sys
import unittest
from pathlib import Path
from subprocess import check_output

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from review import DEFAULT, audit, index, load, plan, reconcile
from audit_utm import audit_utm, TEMPLATE


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.snap = load(ROOT / "templates/demo.json")
        self.policy = load(DEFAULT)
        self.fields = {"adset.automatic_placements", "ad.website_optimization", "ad.url_tags"}

    def changes(self):
        return plan(index(self.snap), self.policy, self.fields)

    def test_three_levels(self):
        items = list(audit(index(self.snap), self.policy))
        self.assertIn(["campaign", "C", "objective", "matched"], items)
        self.assertIn(["adset", "S", "click_days", "matched"], items)
        self.assertIn(["ad", "A", "website_optimization", "mismatch"], items)
        self.assertIn(["ad", "A", "related_media_count", "unknown"], items)
        self.assertEqual(len(self.changes()), 3)

    def test_parent(self):
        self.snap["campaign"][0]["status"] = "PAUSED"
        self.assertEqual(self.changes(), [])

    def test_schedule(self):
        self.snap["adset"][0]["in_schedule"] = False
        self.assertEqual(self.changes(), [])

    def test_wrong_objective(self):
        self.snap["campaign"][0]["objective"] = "OUTCOME_TRAFFIC"
        self.assertEqual(self.changes(), [])

    def test_review_only(self):
        self.snap["campaign"][0]["bid_strategy"] = "COST_CAP"
        self.fields = {"campaign.bid_strategy"}
        self.assertEqual(self.changes(), [])

    def test_utm(self):
        for value, status in [(None, "unknown"), ("", "missing"), ("Example text", "invalid_format"),
                              (TEMPLATE, "matched"), (TEMPLATE+"&utm_medium=x", "mismatch")]:
            self.assertEqual(audit_utm(dict(has_website=True, url_tags=value))["status"], status)
        self.assertEqual(audit_utm(dict(has_website=False))["status"], "not_applicable")

    def test_conflicting_link(self):
        self.snap["ad"][0]["landing_urls"] = ["https://example.org/?utm_term=a"]
        self.assertEqual(len(self.changes()), 2)

    def test_concurrent_edit(self):
        self.fields = {"ad.url_tags"}
        changes = self.changes()
        self.assertEqual(changes[0]["after"], TEMPLATE+"&ref=demo")
        def result(undo):
            return list(reconcile(index(self.snap), changes, undo))[0]["result"]
        self.assertEqual(result(False), "unchanged")
        c = self.snap["ad"][0]["creative"]
        c["url_tags"] = changes[0]["after"]
        self.assertEqual(result(False), "verified")
        self.assertEqual(result(True), "restore_candidate")
        c["url_tags"] = "ref=concurrent"
        self.assertEqual(result(True), "conflict")

    def test_compare_identical(self):
        file = str(ROOT / "templates/demo.json")
        self.assertEqual(json.loads(check_output([sys.executable, str(ROOT / "scripts/review.py"),
                                                  "compare", file, "--other", file])), [])

    def test_alias_collision(self):
        self.snap["ad"] *= 2
        with self.assertRaises(ValueError):
            index(self.snap)

    def test_legacy(self):
        out = check_output([sys.executable, str(ROOT / "scripts/audit.py")], input=b'[{}]')
        self.assertEqual(json.loads(out)[0]["utm"]["status"], "unknown")


if __name__ == "__main__":
    unittest.main()
