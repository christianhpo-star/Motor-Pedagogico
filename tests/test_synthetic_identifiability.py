import unittest
from tools.synthetic_identifiability import (
    compatible_rates, independent_weights, block_distribution, distribution,
    tv, experiment,
)


class IdentifiabilityTest(unittest.TestCase):
    def test_preserved_moments(self):
        for p in (.4,.5,.6):
            low,high=compatible_rates(p)
            self.assertAlmostEqual((1-p)*low+p*high,.5)
            self.assertAlmostEqual(p*(1-p)*(high-low)**2,.09)

    def test_infeasible_moments_rejected(self):
        for p in (0,1,.01):
            with self.assertRaises(ValueError):
                compatible_rates(p)

    def test_distributions_normalized(self):
        for p in (.4,.5,.6):
            for k in (2,3):
                d=block_distribution(p,compatible_rates(p),k)
                self.assertAlmostEqual(sum(d),1)
                self.assertTrue(all(x>0 for x in d))

    def test_equivalence_despite_distinct_profiles(self):
        rows=experiment()['rows']
        self.assertEqual(len(rows),3)
        for r,p in zip(rows,(.36,.25,.16)):
            self.assertAlmostEqual(r['profile_01'],p)
            self.assertLess(r['four_item_tv'],1e-12)
            self.assertLess(r['v36_crosscheck_tv'],1e-12)

    def test_third_item_separates_examples(self):
        rows=experiment()['rows']
        self.assertGreater(rows[0]['six_item_tv'],.001)
        self.assertAlmostEqual(rows[1]['six_item_tv'],0)
        self.assertGreater(rows[2]['six_item_tv'],.001)

    def test_no_approval_or_activation(self):
        r=experiment()
        for record in [r]+r['rows']:
            self.assertFalse(record['q_approved'])
            self.assertFalse(record['activate'])


if __name__ == '__main__':
    unittest.main()
