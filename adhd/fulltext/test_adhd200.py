import unittest
from adhd200 import counts, compatible, site_counts, DAI, CHENG


class Benchmark(unittest.TestCase):
    def test_dai(self):
        rows = {k:list(compatible(169,v)) for k,v in DAI.items()}
        self.assertEqual(rows.pop('ReHo'), [])
        self.assertEqual(counts(169,5680), [96])
        self.assertEqual(min(k for n in range(1,169) for k in counts(n,9030)),121)
        self.assertEqual(rows['MKL'], [(31,44,73,21)])
        for row in rows.values():
            self.assertEqual(len(row),1)
            self.assertEqual(sum(row[0][:2]),75)

    def test_cheng(self):
        rows = [list(compatible(239,v,98)) for v in CHENG.values()]
        self.assertEqual([len(r) for r in rows],[1]*6)
        self.assertEqual(rows[0],[(62,36,120,21)])

    def test_brown(self):
        self.assertEqual(counts(94,633,1000),[])
        self.assertEqual([counts(171,v,1000) for v in (550,690,655,637,591)],
                         [[94],[118],[112],[109],[101]])

    def test_bohland(self):
        self.assertEqual([r[2] for r in site_counts()],[31,9,15,28,25,4])
