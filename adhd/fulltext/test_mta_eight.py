import unittest
from mta_eight import ARMS, CLASSES, reconcile, medication


class MtaEightTests(unittest.TestCase):
    def test_denominators(self):
        for groups in [ARMS,CLASSES]:
            result=list(reconcile(groups))
            self.assertEqual(len(result),1)
            self.assertEqual(result[0][1],(434,131,38,11,82))

    def test_transitions(self):
        cells,loss,net,points=medication()
        self.assertEqual(cells,(99,158,33,116))
        self.assertEqual([round(x,1) for x in (loss,net,points)],[61.5,48.6,30.8])

    def test_contacts(self):
        from mta_contacts import ROWS, options, totals, effects
        # A known compatible total is recoverable and both rounding ties pass.
        self.assertIn((200,30,10),totals([(100,50),(200,50)],200))
        for r in [62,63]:
            self.assertIn((16,1,1),set(options((r,r),16)))
        for arms,classes,overall,control,printed in ROWS.values():
            for groups in [arms,classes]:
                pool=totals(groups,436)
                self.assertTrue(pool)
                self.assertTrue(set(options(overall,436)))
                self.assertFalse(pool.intersection(options(overall,436)))
                self.assertGreater(min(1000*(a+b)/n for n,a,b in pool),sum(overall)+1)
            self.assertFalse(totals(arms,579).intersection(options(overall,579)))
            self.assertNotIn(printed,[round(x,2) for x in effects(overall,control)])
