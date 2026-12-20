import unittest
from counts import summarize


class DenominatorTests(unittest.TestCase):
    def test_two_times_three(self):
        result = summarize([1],[(1,'A'),(1,'B')],[(1,'X'),(1,'Y'),(1,'Z')])
        self.assertEqual((result['reports'],result['product_rows'],result['reaction_rows']),(1,2,3))

    def test_multiple_rows_per_product(self):
        result = summarize([1,2,3],[(1,'A'),(1,'A'),(2,'A')],[(1,'X'),(2,'Y')],[1,3])
        self.assertEqual(result['reports'],2)
        self.assertEqual(result['by_product']['A'],{'reports':1,'rows':2})
        self.assertEqual(result['by_reaction'],{'X':1})

    def test_empty_selection(self):
        self.assertEqual(summarize([1],[(1,'A')],[],[])['reports'],0)

    def test_fail_on_bad_keys(self):
        for args in [([1,1],[],[]),([1],[(2,'A')],[]),([1],[],[(2,'Y')]),([1],[],[],[2])]:
            with self.assertRaises(ValueError):
                summarize(*args)
