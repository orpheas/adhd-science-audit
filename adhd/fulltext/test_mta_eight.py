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
