import unittest
import numpy as np
from leakage_control import control

class TestLeakageControl(unittest.TestCase):
    def test_duplicates_and_separation(self):
        x=np.random.default_rng(42).normal(size=(30,80))
        person=np.tile(np.arange(30),2)
        runs=np.repeat(['1','2'],30)
        for offset in (0,1):
            fold=(person+(runs=='2')*offset)%5
            rows=list(control('synthetic',person,runs,fold,np.vstack([x,x])))
            expected=[100 if offset else 50,50,50]
            self.assertEqual([r['expected_pct'] for r in rows],expected)

    def test_published_aggregate_counts(self):
        import csv
        from pathlib import Path
        root=Path(__file__).parent
        with (root/'public_folds.csv').open() as f:
            folds=list(csv.DictReader(f))
        with (root/'leakage_control.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),24)
        for r in rows:
            same=[f for f in folds if f['table']==r['table']]
            self.assertEqual(int(r['tests']),sum(int(f['retained']) for f in same))
            self.assertEqual(int(r['potential_pairs']),sum(int(f['other_run_in_training_folds']) for f in same))
            self.assertLessEqual(int(r['same_person_nearest']),int(r['potential_pairs']))
            self.assertAlmostEqual(float(r['expected_pct']),50+50*int(r['same_person_nearest'])/int(r['tests']),delta=.001)
