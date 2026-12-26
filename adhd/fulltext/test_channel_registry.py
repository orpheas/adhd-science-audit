from datetime import date
import unittest
from caudate import load
from channel_registry import TRIALS


class ChannelRegistryTests(unittest.TestCase):
    def test_records(self):
        rows = load('channel_registry')
        self.assertEqual(len(rows),5)
        self.assertEqual({r['pmc']:r['trial'] for r in rows}, TRIALS)
        self.assertEqual(sum(r['total_hb']=='True' for r in rows),3)
        for r in rows:
            start = date.fromisoformat(r['start'])
            public = date.fromisoformat(r['who_registration'])
            self.assertEqual((public-start).days,int(r['days_after_start']))
            self.assertEqual(r['who_prospective']=='Yes',public<start)
            self.assertEqual(r['channel10']=='True',r['pmc']=='10790846')
            self.assertEqual(r['frontal'],'True')
            if r['trial'].startswith('UMIN'):
                self.assertTrue(start < date.fromisoformat(r['umin_registered']) <= public)
