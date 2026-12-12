import copy
import json
import unittest
from tools.synthetic_projection import FIELDS, EXCLUDED, fixture, simulated_approvals, project, sha


class ProjectionTest(unittest.TestCase):
    def setUp(self):
        self.tables = fixture()
        self.grants = simulated_approvals(self.tables)

    def test_manifest_and_positive_fields(self):
        result = project(self.tables, self.grants)
        self.assertEqual(result['manifest']['scope'], 'synthetic')
        self.assertEqual(result['manifest']['state'], 'draft')
        self.assertEqual(len(result['files']), 8)
        self.assertEqual(sum(f['rows'] for f in result['manifest']['files']), 9)
        for f in result['manifest']['files']:
            data = result['files'][f['path']]
            self.assertEqual(sha(data), f['sha256'])
            rows = [json.loads(line) for line in data.splitlines()]
            self.assertEqual(len(rows), f['rows'])
            self.assertTrue(all(set(row) == set(FIELDS[f['entity']]) for row in rows))
            self.assertNotIn(b'DO-NOT-EXPORT', data)
        self.assertFalse(result['publication_authorized'])
        self.assertFalse(result['activate'])
        self.assertFalse(set(result['audit']) & EXCLUDED)

    def test_deterministic_and_immutable(self):
        before = copy.deepcopy(self.tables)
        first = project(self.tables, self.grants)
        self.assertEqual(self.tables, before)
        reversed_tables = {k: list(reversed(v)) for k, v in reversed(list(self.tables.items()))}
        self.assertEqual(first, project(reversed_tables, self.grants))

    def test_missing_grants_withhold_dependents(self):
        del self.grants['descriptors', 'SYN-D2']
        del self.grants['references', 'SYN-B1']
        result = project(self.tables, self.grants)
        self.assertEqual(result['audit']['descriptors']['no_grant'], 1)
        self.assertEqual(result['audit']['prerequisites']['dependency_withheld'], 1)
        self.assertEqual(result['audit']['affinities']['dependency_withheld'], 1)
        self.assertEqual(result['audit']['evidence']['dependency_withheld'], 1)
        self.assertEqual(sum(f['rows'] for f in result['manifest']['files']), 4)
        for counts in result['audit'].values():
            self.assertEqual(counts['input'], counts['included'] + counts['no_grant'] + counts['dependency_withheld'])

    def test_transitive_withholding(self):
        del self.grants['descriptors', 'SYN-D1']
        result = project(self.tables, self.grants)
        self.assertEqual(result['audit']['interventions']['dependency_withheld'], 1)
        self.assertEqual(result['audit']['reviews']['dependency_withheld'], 1)
        self.assertEqual(sum(f['rows'] for f in result['manifest']['files']), 2)

    def test_no_grants_no_rows(self):
        result = project(self.tables, {})
        self.assertTrue(all(not data for data in result['files'].values()))
        self.assertEqual(sum(f['rows'] for f in result['manifest']['files']), 0)

    def test_unknown_entity_or_field(self):
        self.tables['surprise'] = []
        with self.assertRaises(ValueError):
            project(self.tables, self.grants)
        del self.tables['surprise']
        self.tables['descriptors'][0]['unexpected'] = 'SYN-test'
        with self.assertRaises(ValueError):
            project(self.tables, self.grants)

    def test_stale_or_incomplete_grant(self):
        self.tables['descriptors'][0]['source'] = 'changed'
        with self.assertRaises(ValueError):
            project(self.tables, self.grants)
        grants = simulated_approvals(self.tables)
        key = ('descriptors', 'SYN-D1')
        grants[key] = (grants[key][0], ('descriptor_id',))
        with self.assertRaises(ValueError):
            project(self.tables, grants)

    def test_duplicate_identity(self):
        self.tables['descriptors'].append(self.tables['descriptors'][0])
        with self.assertRaises(ValueError):
            project(self.tables, self.grants)

    def test_orphan_source_link(self):
        self.tables['descriptors'].pop()
        with self.assertRaises(ValueError):
            project(self.tables, simulated_approvals(self.tables))

    def test_inconsistent_review(self):
        self.tables['reviews'][0]['descriptor_id'] = 'SYN-D2'
        with self.assertRaises(ValueError):
            project(self.tables, simulated_approvals(self.tables))

    def test_active_and_nonboolean_blocked(self):
        for v in (True, 0, 'false', None):
            self.tables['interventions'][0]['active'] = v
            with self.assertRaises(ValueError):
                project(self.tables, simulated_approvals(self.tables))

    def test_unsafe_locator(self):
        for v in ('https://drive.google.com/file/d/SYN-B1', 'https://example.invalid/SYN-B1?token=private', 'https://user@example.invalid/SYN-B1'):
            self.tables['references'][0]['doi_or_url'] = v
            with self.assertRaises(ValueError):
                project(self.tables, simulated_approvals(self.tables))

    def test_nonfixture_value_blocked(self):
        self.tables['descriptors'][0]['edition'] = 2026
        with self.assertRaises(ValueError):
            project(self.tables, simulated_approvals(self.tables))

    def test_unknown_grant(self):
        self.grants['evidence', 'SYN-other'] = ('a', ())
        with self.assertRaises(ValueError):
            project(self.tables, self.grants)

    def test_nullable_version_and_inactive_flags(self):
        result = project(self.tables, self.grants)
        self.assertIsNone(json.loads(result['files']['curriculum_links.jsonl'])['curriculum_version'])
        for e in ('interventions', 'reviews', 'prerequisites'):
            self.assertIs(json.loads(result['files'][e + '.jsonl'])['active'], False)


if __name__ == '__main__':
    unittest.main()
