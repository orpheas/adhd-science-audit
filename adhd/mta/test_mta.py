import json
import unittest
from audit import check, results, HERE


class AuditTests(unittest.TestCase):
    def test_rounding(self):
        row = ["height", "ADHD", "Subgroup", "2", "577", "5.72"]
        self.assertTrue(check(row+["0.0035"])["compatible"])
        self.assertTrue(check(row+["<0.01"])["compatible"])
        self.assertFalse(check(row+["<0.001"])["compatible"])

    def test_snapshot(self):
        rows = json.loads((HERE / "table.json").read_text())
        self.assertEqual(len(rows), 30)
        report = results(rows)
        self.assertEqual(report["flagged"], 2)
        self.assertEqual(report["medication_gap_percentage_points"], [77, 26])
        self.assertAlmostEqual(report["height_cm_p_two_sided"][0], .013781, places=6)
        self.assertAlmostEqual(report["growth_table_2"][3]["p"] / 1e-11, 6.81876, places=5)
