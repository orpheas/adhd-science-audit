import unittest
import numpy as np
from caudate import PEAK, continuous, studies, load
from caudate_focus import drop_focus, TARGETS


class Focus(unittest.TestCase):
    def test_single_removals(self):
        rows = load('caudate_focus')
        self.assertEqual(len(rows),4)
        for f,(name,xyz) in TARGETS.items():
            full = studies(f)
            reduced = drop_focus(f)
            for before,after in zip(full,reduced,strict=True):
                self.assertEqual(before[:2],after[:2])
                self.assertEqual(after[2],[p for p in before[2] if before[0]!=name or p!=xyz])
            for data,row in zip([full,reduced],[r for r in rows if int(r['file'])==f],strict=True):
                score = continuous(data,np.array([PEAK]))[0]
                self.assertAlmostEqual(float(row['score']),score,places=14)
                self.assertEqual(int(row['largest_local']),14 if data is full else 0)
                if data is reduced:
                    self.assertGreater(float(row['percent_drop']),98)
