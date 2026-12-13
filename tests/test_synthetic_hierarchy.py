import unittest

from tools.synthetic_hierarchy import (
    PATTERNS, PROFILES, SCENARIOS, emissions, experiment, fit_weights,
    synthetic_counts,
)


class SyntheticHierarchyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = {name: experiment(*args) for name, args in SCENARIOS.items()}

    def test_emissions_are_normalized(self):
        for p in PROFILES:
            self.assertAlmostEqual(sum(emissions(p, r) for r in PATTERNS), 1)

    def test_counts_reproducible(self):
        a = synthetic_counts((.3, 0, .3, .4), 100, 1)
        self.assertEqual(sum(a.values()), 100)
        self.assertEqual(a, synthetic_counts((.3, 0, .3, .4), 100, 1))

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            fit_weights({}, PROFILES)

    def test_restriction_hurts_alternative_fixture(self):
        r = self.results["alternative_profile"]
        self.assertGreater(r["loss_restricted"], r["loss_unrestricted"])
        self.assertAlmostEqual(r["estimated_profile_01"], .25, delta=.04)

    def test_hierarchy_fixture_has_small_predictive_difference(self):
        r = self.results["hierarchy_generated"]
        self.assertAlmostEqual(r["loss_restricted"], r["loss_unrestricted"], delta=.01)

    def test_shared_support_exposes_model_misfit(self):
        r = self.results["shared_support"]
        self.assertGreater(r["agreement_gap_base"], .20)
        self.assertGreater(r["agreement_gap_target"], .20)

    def test_no_activation(self):
        for result in self.results.values():
            self.assertFalse(result["activate"])
            self.assertFalse(result["q_approved"])
            self.assertTrue(result["converged"])


if __name__ == "__main__":
    unittest.main()
