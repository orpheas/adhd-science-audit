import json
from pathlib import Path
import unittest
from reproduce import effect, pool, discontinuation, MPH, LDX, COGHILL


class MedicationTests(unittest.TestCase):
    def test_published_results(self):
        for rows, smd, expected in [
            ([COGHILL], False, [-18.60, -20.98, -16.22, 0]),
            (MPH[:5], True, [-.40, -.50, -.29, .65]),
            (MPH[5:], True, [-.91, -1.28, -.53, 6.28]),
            (LDX, False, [-10.51, -12.71, -8.31, 1.32]),
        ]:
            with self.subTest(expected=expected):
                result = pool([effect(r, smd) for r in rows])
                self.assertEqual([round(x, 2) for x in result], expected)
        self.assertEqual([round(x, 2) for x in discontinuation()], [2.44, .43, 13.73, 2.20, .88])

    def test_links_and_primary_outcome(self):
        records = json.loads(Path(__file__).with_name("sources.json").read_text())["trials"]
        for key, pmid in [("NCT00556296", "17577466"), ("NCT00763971", "23332456"),
                          ("NCT00334880", "19012818"), ("NCT00246220", "18206857")]:
            self.assertIn(pmid, records[key]["results_pmids"])
        self.assertEqual(records["NCT00248092"]["protocol"], "NRP104.A03")
        self.assertEqual(records["NCT00556296"]["protocol"], "NRP104.301")
        primary = records["NCT00763971"]["primary"]
        values = {m["groupId"]: float(m["value"])
                  for m in primary["classes"][0]["categories"][0]["measurements"]}
        self.assertEqual([round(values[a]-values[b], 1)
                          for a,b in (m["groupIds"] for m in primary["analyses"])], [-18.6, -13.0])
