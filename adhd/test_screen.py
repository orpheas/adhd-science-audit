import unittest
from screen import scan


class ScreenTest(unittest.TestCase):
    def setUp(self):
        self.xml = """<article><front><article-meta>
        <article-id pub-id-type="pmcid-ver">PMC1.1</article-id>
        </article-meta></front><body>
        <p><italic>t</italic>(20) = −1.99, p = .03</p>
        <table-wrap><p>z = 1, p = .04</p></table-wrap>
        <p>F(1,30) = 0.88,</p><p>p = .035</p>
        </body></article>"""

    def test_paragraph_boundaries_and_tail(self):
        hit, = scan(self.xml, "PMC1")
        self.assertTrue(hit["consistent_one_tailed"])
        self.assertTrue(hit["decision_error_at_05"])
        self.assertAlmostEqual(hit["computed_p_two_tailed"], .060437)

    def test_wrong_paper(self):
        with self.assertRaises(ValueError):
            scan(self.xml, "PMC2")

    def test_no_coverage(self):
        self.assertEqual(scan(self.xml.replace("italic>t", "italic>x"), "PMC1"), [])
