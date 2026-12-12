import unittest
from dataclasses import replace
from tools.synthetic_collection import STATES, audit, fixture, forms, split, summarize, run


class CollectionTest(unittest.TestCase):
    def setUp(self):
        self.sessions, self.records = fixture()

    def test_form_dimensions(self):
        self.assertEqual(len(forms()), 24)
        self.assertEqual(sum(len(tasks) for _, tasks in forms().values()), 324)

    def test_fixture_reproducible(self):
        self.assertEqual(fixture(), (self.sessions, self.records))

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            audit(self.sessions, self.records + [self.records[0]])

    def test_orphan_rejected(self):
        with self.assertRaises(ValueError):
            audit(self.sessions, [replace(self.records[0], session="SYN-ORPHAN")])

    def test_occurrence_mismatch_rejected(self):
        r = self.records[0]
        for bad in (replace(r, task="SYN-WRONG"), replace(r, position=0),
                    replace(r, version="SYN-V2")):
            with self.assertRaises(ValueError):
                audit(self.sessions, [bad])

    def test_session_mismatch_rejected(self):
        s = self.sessions[0]
        for bad in (replace(s, year=99), replace(s, person="external"),
                    replace(s, form="SYN-UNKNOWN"), replace(s, phase="unknown")):
            with self.assertRaises(ValueError):
                audit([bad], [])

    def test_unknown_state_rejected(self):
        with self.assertRaises(ValueError):
            audit(self.sessions, [replace(self.records[0], state="wrong_state")])

    def test_missing_is_not_zero(self):
        r = self.records[0]
        for state in STATES[1:]:
            with self.assertRaises(ValueError):
                audit(self.sessions, [replace(r, state=state, score=0)])
        for score in (None, True, 2):
            with self.assertRaises(ValueError):
                audit(self.sessions, [replace(r, state="valid", score=score)])

    def test_split_preserves_schools_and_participants(self):
        sides = split(self.sessions)
        for field in ("school", "person"):
            keys = {getattr(s, field) for s in self.sessions}
            for key in keys:
                self.assertEqual(len({sides[s.ref] for s in self.sessions if getattr(s, field)==key}), 1)
        self.assertEqual(set(sides.values()), {"fit", "holdout"})

    def test_split_rejects_empty_holdout(self):
        for schools in ((), ("SYN-S1", "SYN-S2", "SYN-S3"), ("SYN-OTHER",)):
            with self.assertRaises(ValueError):
                split(self.sessions, schools)

    def test_summary_reconciles_all_positions(self):
        report = summarize(self.sessions, self.records)
        self.assertEqual(sum(r["planned"] for r in report["rows"]), 1944)
        self.assertEqual(sum(r["missing_record"] for r in report["rows"]), 1944-len(self.records))
        for row in report["rows"]:
            self.assertEqual(row["planned"], sum(row[s] for s in STATES)+row["missing_record"])
            self.assertEqual(row["valid"], row["correct"]+row["incorrect"])

    def test_empty_observations_not_zero_accuracy(self):
        rows = summarize(self.sessions, [])["rows"]
        self.assertTrue(all(r["valid_accuracy"] is None for r in rows))
        self.assertTrue(all(r["planned"] == r["missing_record"] for r in rows))

    def test_report_has_no_personal_or_activation_fields(self):
        result = run()
        self.assertTrue(all(not result[k] for k in ("activate", "apply", "q_approved")))
        self.assertTrue(all(not {"person", "school", "session"} & row.keys() for row in result["rows"]))


if __name__ == "__main__":
    unittest.main()
