"""Offline checks for the observed-label sensitivity analysis."""
import csv
from pathlib import Path
import unittest
import numpy as np
from observed_labels import evaluate

def rows(name):
    with Path(__file__).with_name(name+'.csv').open() as stream:
        return list(csv.DictReader(stream))

class ObservedTests(unittest.TestCase):
    def test_synthetic_pairs(self):
        features=np.random.default_rng(42).normal(size=(30,80))
        people=np.tile(np.arange(30),2)
        runs=np.repeat(['1','2'],30)
        for offset in (0,1):
            fold=(people+(runs=='2')*offset)%5
            out=list(evaluate('test',people,runs,fold,np.vstack([features,features]),people%3,'full'))
            self.assertEqual(out[0]['repeat_nearest'],30*offset)
            if offset:self.assertEqual(out[0]['correct'],30)
            else:self.assertEqual(out[0]['correct'],out[2]['correct'])
            self.assertEqual(out[1]['gained'],0)

    def test_reconcile(self):
        controls=rows('leakage_control')
        results=rows('observed_labels')
        self.assertEqual(len(results),40)
        for r in results:
            train='other_folds' if r['grid']=='full' else 'center_other_folds'
            ref=next(c for c in controls if c['table']==r['table'] and c['training']==train)
            self.assertEqual(ref['tests'],r['tests'])
            self.assertEqual(ref['same_person_nearest'],r['repeat_nearest'])
            base=next(c for c in results if c['table']==r['table'] and c['grid']==r['grid'] and c['training']=='other_folds')
            self.assertEqual(int(r['correct']),int(base['correct'])-int(r['lost'])+int(r['gained']))
        for r in rows('matched_removal'):
            ref=next(c for c in controls if c['table']==r['table'])
            self.assertEqual(r['removed'],ref['potential_pairs'])
            self.assertEqual(r['tests'],ref['tests'])
