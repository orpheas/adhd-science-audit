import unittest
from imaging_inputs import directions, load


class Inputs(unittest.TestCase):
    def test_blocks(self):
        rows=load('ale_inputs')
        self.assertEqual(len(rows),51)
        self.assertEqual(sum(int(r['foci']) for r in rows),246)
        exceptions=[int(r['excel_row']) for r in rows
                    if int(r['subjects'])!=min(int(r['cases']),int(r['controls']))]
        self.assertEqual(exceptions,[11,23,11])
        shared=[r for r in rows if 'Villemonteix' in r['block']]
        self.assertEqual([(r['file'],r['controls'],r['volume_subset']) for r in shared],
                         [('7','24','no')]*2)

    def test_peak(self):
        for file,expected in [('6',[0,29.732]),('7',[2.236,11.576])]:
            distances=sorted(float(r['distance_mm']) for r in load('ale_inputs') if r['file']==file)
            self.assertEqual(distances[:2],expected)

    def test_directions(self):
        rows=load('samea_s2')
        self.assertEqual(len(set(r['ref'] for r in rows)),96)
        self.assertEqual(directions(rows),(98,80,49))
        self.assertEqual(directions([r for r in rows if r['modality']!='VBM']),(74,57,43))
        self.assertEqual([r['controls'] for r in rows if r['ref']=='106'],['22'])
