import unittest
from imaging_counts import records, shared, totals


class ImagingCounts(unittest.TestCase):
    def group(self, name):
        return [r for r in records() if r['review']==name]

    def test_tables(self):
        self.assertEqual(totals(self.group('Cortese')),(58,55,825,896))
        self.assertEqual(totals(self.group('Ellison-Wright')),(7,6,114,143))
        self.assertEqual(totals(self.group('McGrath')),(24,22,898,763))

    def test_shared_controls(self):
        groups=[r for r in self.group('McGrath') if r['pmid']=='25934396']
        self.assertEqual(totals(groups),(2,1,53,48))
        self.assertEqual([r['controls'] for r in groups],['24','24'])

    def test_contrasts(self):
        rows=self.group('Rubia')
        self.assertEqual(totals(rows)[:3],(14,10,212))
        self.assertEqual(len(set(r['label'] for r in rows)),14)
        self.assertEqual(totals(list({r['ref']:r for r in rows}.values()))[2],153)

    def test_overlap(self):
        reports=shared(records())
        self.assertEqual(set(reports),{'11722157','16129560','17291727','18093031'})
        self.assertEqual(sum(sum(pair) for pair in reports.values()),173)
