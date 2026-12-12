import unittest
from tools.synthetic_sensitivity import (
    PROFILES, PATTERNS, TRUTHS, designs, emission_table, joint,
    mixture, sample, fit, experiment, summarize, paired_loss,
)


class SensitivityTest(unittest.TestCase):
    def test_joint_preserves_marginals(self):
        for rho in (0,.3,.6,1):
            self.assertAlmostEqual(sum(joint(a,b,.2,.8,rho) for a,b in [(0,0),(0,1),(1,0),(1,1)]),1)
            self.assertAlmostEqual(sum(joint(1,b,.2,.8,rho) for b in (0,1)),.2)
            self.assertAlmostEqual(sum(joint(a,1,.2,.8,rho) for a in (0,1)),.8)

    def test_all_tables_normalized(self):
        for pair in designs().values():
            for table in pair:
                for row in table:
                    self.assertAlmostEqual(sum(row),1)
                    self.assertTrue(all(p>=0 for p in row))

    def test_invalid_design(self):
        for kwargs in ({'q':((2,),)*4},{'rates':((.9,.1),)*4},{'dependence':(0,1.1)}):
            with self.assertRaises(ValueError):
                emission_table(**kwargs)

    def test_sample_reproducible(self):
        p = mixture(emission_table(),TRUTHS['zero'])
        self.assertEqual(sum(sample(p,250,7)),250)
        self.assertEqual(sample(p,250,7),sample(p,250,7))

    def test_invalid_counts(self):
        for counts in ((0,)*16,(-1,)+(2,)*15,(1,)*15,(True,)*16):
            with self.assertRaises(ValueError):
                fit(counts,emission_table(),(0,1,2,3))

    def test_restricted_profile_is_zero(self):
        counts = sample(mixture(emission_table(),TRUTHS['alternative']),1000,9)
        weights,_,_ = fit(counts,emission_table(),(0,2,3))
        self.assertEqual(weights[1],0)
        self.assertAlmostEqual(sum(weights),1)

    def test_nonconvergence_reported(self):
        counts = sample(mixture(emission_table(),TRUTHS['alternative']),1000,9)
        _,converged,steps = fit(counts,emission_table(),(0,1,2,3),cap=1)
        self.assertFalse(converged)
        self.assertEqual(steps,1)

    def test_loss_and_uncertainty(self):
        p = mixture(emission_table(),TRUTHS['zero'])
        result = paired_loss(sample(p,100,11),p,p)
        self.assertAlmostEqual(result[2],0)
        self.assertAlmostEqual(result[3],0)

    def test_matched_alternative_fixture(self):
        r = experiment(designs()['matched'],TRUTHS['alternative'],4000,361)
        self.assertAlmostEqual(r['estimate_01'],.25,delta=.05)
        self.assertGreater(r['delta'],.10)
        self.assertFalse(r['activate'])
        self.assertFalse(r['q_approved'])

    def test_summary_separates_failed_fits(self):
        r = experiment(designs()['matched'],TRUTHS['alternative'],1000,361)
        failed = dict(r, free_converged=False, estimate_01=.99)
        s = summarize([r,failed])
        self.assertEqual(s['runs'],2)
        self.assertEqual(s['converged'],1)
        self.assertEqual(s['estimate_01']['median'],r['estimate_01'])
        self.assertIsNone(summarize([failed])['delta'])


if __name__ == '__main__':
    unittest.main()
