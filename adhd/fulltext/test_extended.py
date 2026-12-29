import unittest
from pathlib import Path
from report import read
from extended_checks import calculations

class ExtendedEvidence(unittest.TestCase):
    def test_ids(self):
        evidence = read('extended_evidence')
        ranks = {row['rank']:row for row in read('impact')}
        self.assertEqual(len({x['pmid'] for x in evidence}), 31)
        self.assertEqual([int(x['rank']) for x in evidence if x['review_section']],
                         [110,144,155,160,175,212,215,230])
        for x in evidence:
            self.assertTrue(100 < int(x['rank']) <= 250)
            for key in ('pmid','title','citations'):
                self.assertEqual(x[key], ranks[x['rank']][key])
            self.assertRegex(x['sha256'], r'^[0-9a-f]{64}$')
            self.assertIn(x['full_text'].split('/')[-2], x['source_file'])

    def test_results(self):
        c = calculations()
        self.assertAlmostEqual(c['110 parent inattention >1.8 LR'], (66/137)/(29/127))
        self.assertEqual(c['160 corrected hits among reported regions'], 0)
        self.assertAlmostEqual(c['230 broad persistence'], 86/110)
        self.assertEqual(Path(__file__).with_name('extended_checks.txt').read_text(),
                         ''.join(f'{k}: {v:.6f}\n' for k,v in c.items()))
