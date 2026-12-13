import unittest
from tools.synthetic_agreement import agreement,FIXTURES
from tools.synthetic_sampling import replicate,summarize,run


class AgreementTest(unittest.TestCase):
    def test_same_agreement_different_kappa(self):
        a,b=(agreement(FIXTURES[k]) for k in ('balanced','skewed'))
        self.assertEqual(a['exact'],b['exact'])
        self.assertGreater(a['kappa'],b['kappa'])

    def test_weighted_disagreement(self):
        a,b=(agreement(FIXTURES[k]) for k in ('balanced','severe'))
        self.assertEqual(a['exact'],b['exact'])
        self.assertEqual(a['severe'],0)
        self.assertGreater(b['severe'],0)
        self.assertGreater(a['quadratic_kappa'],b['quadratic_kappa'])

    def test_missing_not_zero(self):
        a=agreement(FIXTURES['missing'])
        self.assertEqual(a['paired'],100)
        self.assertEqual(a['total'],125)
        self.assertEqual(a['total'],sum(a[k] for k in ('paired','missing_a','missing_b','missing_both')))
        self.assertEqual(a['exact'],agreement(FIXTURES['balanced'])['exact'])

    def test_degenerate_and_empty(self):
        a=agreement(FIXTURES['constant'])
        self.assertEqual(a['exact'],1)
        self.assertIsNone(a['kappa'])
        self.assertIsNone(a['quadratic_kappa'])
        self.assertIsNone(agreement(FIXTURES['none_paired'])['exact'])

    def test_invalid_counts(self):
        for table in (((0,),),((True,0,0,0),)*4,((-1,0,0,0),)*4):
            with self.assertRaises(ValueError):
                agreement(table)

    def test_direction_preserved(self):
        a=agreement(((0,2,0,0),(1,2,0,0),(0,0,0,0),(0,0,0,0)))
        self.assertGreater(a['b_higher'],a['b_lower'])
        self.assertAlmostEqual(a['exact']+a['b_higher']+a['b_lower'],1)
        self.assertFalse(a['activate'])
        self.assertFalse(a['q_approved'])


class SamplingTest(unittest.TestCase):
    def test_repeat_and_denominator(self):
        args=((6,4,30),(.15,.10),(0.,0.),1)
        a=replicate(*args)
        self.assertEqual(a,replicate(*args))
        self.assertEqual(a['valid'],720)

    def test_invalid_design(self):
        for args in (((1,4,30),(.15,.10),(0.,0.),1),
                     ((6,4,30),(.4,.2),(0.,0.),1),
                     ((6,4,30),(0.,0.),(-.1,0.),1)):
            with self.assertRaises(ValueError):
                replicate(*args)

    def test_empty_school_retained_as_failed_run(self):
        r=replicate((2,1,1),(0.,0.),(.999999,.999999),1)
        self.assertIsNone(r)
        self.assertEqual(summarize([r],2)['usable'],0)

    def test_cells_and_flags(self):
        r=run(3)
        self.assertEqual(len(r['cells']),24)
        self.assertTrue(all(len(c['runs'])==3 for c in r['cells']))
        for c in r['cells']:
            self.assertFalse(c['summary']['activate'])
            self.assertFalse(c['summary']['q_approved'])

    def test_cluster_and_missingness_stress(self):
        args=((6,4,30),(.15,.10))
        a=summarize([replicate(*args,(0.,0.),i) for i in range(100)],720)
        b=summarize([replicate(*args,(.05,.35),i) for i in range(100)],720)
        self.assertGreater(a['empirical_sd'],1.5*a['mean_naive_se'])
        self.assertLess(b['mean_valid'],720)
        self.assertLess(b['mean_estimate'],a['mean_estimate']-.05)


if __name__ == '__main__':
    unittest.main()
