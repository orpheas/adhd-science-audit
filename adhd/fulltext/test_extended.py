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
                         [102,110,115,126,135,144,149,153,155,156,157,159,160,164,170,174,175,181,184,198,201,203,211,212,213,214,215,230,232,245,246])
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

    def test_followup(self):
        from followup_checks import results
        from publisher_checks import results as publisher
        follow = dict(results())
        self.assertAlmostEqual(follow['201 procedure 5 ADHD-C accuracy (%)'], 7900/104)
        self.assertEqual(follow['246 retained ADHD']+follow['246 retained controls'],551)
        self.assertAlmostEqual(follow['170 attributable % using rounded OR, either'],32.2)
        for file, values, precision in [('followup_checks.txt', follow,7),
                                        ('publisher_checks.txt', dict(publisher()),8)]:
            self.assertEqual(Path(__file__).with_name(file).read_text(),
                             ''.join(f'{k} = {v:.{precision}g}\n' for k,v in values.items()))
