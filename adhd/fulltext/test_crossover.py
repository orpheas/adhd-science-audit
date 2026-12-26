import unittest

from caudate import load
from crossover import check


class CrossoverTests(unittest.TestCase):
    def test_recalculate(self):
        rows = load('crossover_tests')
        self.assertEqual(len(rows), 36)
        failures = []
        behavior = []
        for r in rows:
            ctrl = [r['control_mean'], r['control_sd']] if r['control_mean'] else None
            result = check(r['pmc'], r['table'], r['outcome'], r['contrast'],
                           int(r['n_per_condition']), [r[k] for k in
                           ('mean','sd','printed_t','printed_p')], ctrl)
            self.assertEqual({k:str(v) for k,v in result.items()}, r)
            if not result['t_compatible']:
                failures.append((r['drug'], r['outcome'], r['contrast']))
            if not ctrl:
                self.assertAlmostEqual(result['p_from_printed_t'], float(r['printed_p']), places=3)
                if r['unit'] in ('pp','ms'):
                    behavior.append((r['drug'], r['outcome']))
                    self.assertLess(result['ci_low'], 0)
                    self.assertGreater(result['ci_high'], 0)
        self.assertEqual(len(set(behavior)), 9)
        self.assertCountEqual(failures, [('atomoxetine','CH10','control minus pre')] +
                              [('atomoxetine', x, 'control minus '+y) for x in ('RT','no-go')
                               for y in ('post-drug','post-placebo')])
