import unittest
from tools.synthetic_missingness import (
    MECHANISMS, observed_table, zero_fill, experiment,
)
from tools.synthetic_sensitivity import TRUTHS


class MissingnessTest(unittest.TestCase):
    def test_normalized_and_expected_missingness(self):
        for mechanism in MECHANISMS.values():
            for row,p in zip(observed_table(mechanism),mechanism):
                self.assertAlmostEqual(sum(row),1)
                self.assertAlmostEqual(sum(row[16:]),p)

    def test_zero_fill_conserves_count_but_changes_category(self):
        original=(0,)*16+(1,2,3,4)
        encoded=zero_fill(original)
        self.assertEqual(sum(encoded),10)
        self.assertEqual(encoded[:4],(1,2,3,4))

    def test_bad_mask_rejected(self):
        with self.assertRaises(ValueError):
            observed_table((0,)*4)

    def test_mcar_marginalization_matches_oracle(self):
        r=experiment(MECHANISMS['random_30'],TRUTHS['zero'],4000,361)
        self.assertAlmostEqual(r['methods']['marginalize']['estimate_01'],
                               r['methods']['oracle']['estimate_01'])
        self.assertFalse(r['activate'])
        self.assertFalse(r['q_approved'])

    def test_informative_mask_oracle_not_same_as_ignored_mask(self):
        r=experiment(MECHANISMS['informative_base'],TRUTHS['alternative'],4000,361)
        self.assertAlmostEqual(r['methods']['oracle']['estimate_01'],.25,delta=.05)
        self.assertGreater(abs(r['methods']['oracle']['estimate_01']-
                               r['methods']['marginalize']['estimate_01']),.03)


if __name__ == '__main__':
    unittest.main()
