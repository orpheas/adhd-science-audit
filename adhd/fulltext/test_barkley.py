from decimal import Decimal
import unittest
from barkley import allocations, bounds, changes


class BarkleyChecks(unittest.TestCase):
    def test_rounding_and_scope(self):
        self.assertEqual(list(allocations()), [(19,2,9,7,6,4,2,6)])
        self.assertEqual(bounds(),(11,25))

    def test_training_contrasts(self):
        self.assertEqual([x[-1] for x in changes()],
                         list(map(Decimal,['.91','.36','.75','-.31'])))
