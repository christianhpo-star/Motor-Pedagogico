"""Rehearse v0.47 projection on invented rows only; no real-data or publishing API."""
import hashlib
import json
import re

# The proposed columns match the normalized v0.11 entities. Internal fields
# are recognized solely to discard them, never projected by subtraction.
FIELDS = {
    'descriptors': 'descriptor_id edition code component description_kind stages_original',
    'interventions': 'activity_id descriptor_id status active',
    'reviews': 'review_id activity_id descriptor_id stage_original status active',
    'prerequisites': 'relation_id base_id target_id component_original base_component target_component interdisciplinary kind version status active',
    'curriculum_links': 'link_id descriptor_id component stage_original curriculum_code_original curriculum_version',
    'affinities': 'affinity_id a_id b_id curriculum_code component_original kind',
    'references': 'reference_id title authors_year doi_or_url reading_state',
    'evidence': 'evidence_id descriptor_id reference_id kind status',
}
FIELDS = {k: tuple(v.split()) for k, v in FIELDS.items()}
DISCARD = {
    'descriptors': 'description source latest_source',
    'interventions': 'title materials intervention transfer criterion adaptation duration source',
    'reviews': 'source', 'prerequisites': 'justification source',
    'curriculum_links': '', 'affinities': 'source',
    'references': 'method limits source', 'evidence': 'source',
}
EXCLUDED = frozenset(('instruments', 'items', 'item_positions',
    'curriculum_occurrences', 'library_curriculum_occurrences', 'applicability',
    'expansion_queue', 'source_rows', 'source_files'))
DEPENDENCIES = {
    'interventions': {'descriptor_id': 'descriptors'},
    'reviews': {'descriptor_id': 'descriptors', 'activity_id': 'interventions'},
    'prerequisites': {'base_id': 'descriptors', 'target_id': 'descriptors'},
    'curriculum_links': {'descriptor_id': 'descriptors'},
    'affinities': {'a_id': 'descriptors', 'b_id': 'descriptors'},
    'evidence': {'descriptor_id': 'descriptors', 'reference_id': 'references'},
}


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode('utf-8')


def sha(value):
    return hashlib.sha256(value).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def synthetic_value(field, value):
    """Fixture domain, not a privacy filter or proof of synthetic origin."""
    if field == 'edition':
        return type(value) is int and value == 2099
    if field == 'active':
        return value is False
    if field == 'interdisciplinary':
        return type(value) is bool
    if field == 'curriculum_version' and value is None:
        return True
    if field == 'doi_or_url':
        return isinstance(value, str) and bool(re.fullmatch(r'https://example\.invalid/SYN-[A-Za-z0-9-]+', value))
    return isinstance(value, str) and bool(re.fullmatch(r'SYN-[A-Za-z0-9-]+', value))


def fixture():
    """Two descriptors, seven other rows and deliberately discarded fields."""
    tables = {k: [] for k in FIELDS}
    for key in EXCLUDED:
        tables[key] = [{'synthetic_restricted': 'DO-NOT-EXPORT'}]
    def add(entity, **values):
        row = {f: 'SYN-' + f.replace('_', '-') for f in FIELDS[entity]}
        row.update(values)
        row.update({f: 'DO-NOT-EXPORT' for f in DISCARD[entity].split()})
        tables[entity].append(row)
    for ident in ('SYN-D1', 'SYN-D2'):
        add('descriptors', descriptor_id=ident, edition=2099, code=ident)
    add('interventions', activity_id='SYN-A1', descriptor_id='SYN-D1', active=False)
    add('reviews', review_id='SYN-R1', activity_id='SYN-A1', descriptor_id='SYN-D1', active=False)
    add('prerequisites', relation_id='SYN-P1', base_id='SYN-D1', target_id='SYN-D2', interdisciplinary=False, active=False)
    add('curriculum_links', link_id='SYN-L1', descriptor_id='SYN-D1', curriculum_version=None)
    add('affinities', affinity_id='SYN-F1', a_id='SYN-D1', b_id='SYN-D2')
    add('references', reference_id='SYN-B1', doi_or_url='https://example.invalid/SYN-B1')
    add('evidence', evidence_id='SYN-E1', descriptor_id='SYN-D1', reference_id='SYN-B1')
    return tables


def simulated_approvals(tables):
    """Test-only grants tied to the exact full row and proposed field set."""
    return {(entity, row[FIELDS[entity][0]]): (sha(encode(row)), FIELDS[entity])
            for entity in FIELDS for row in tables[entity]}


def project(tables, approvals):
    """Return draft synthetic bytes and internal counts, not a publication grant.

    No inputs are loaded from disk or network by this module. Unknown schema,
    invalid values, stale grants and inconsistent source links fail closed.
    Missing grants and their dependent rows are withheld with separate counts.
    """
    require(set(FIELDS) <= set(tables) <= set(FIELDS) | EXCLUDED, 'unknown/missing entity')
    indexed = {}
    for entity, fields in FIELDS.items():
        indexed[entity] = {}
        for row in tables[entity]:
            require(isinstance(row, dict), 'invalid row')
            require(set(fields) <= set(row) <= set(fields) | set(DISCARD[entity].split()), 'unknown/missing field')
            require(all(synthetic_value(f, row[f]) for f in fields), 'not a valid synthetic candidate')
            key = row[fields[0]]
            require(key not in indexed[entity], 'duplicate identity')
            indexed[entity][key] = row
    known = {(entity, key) for entity, rows in indexed.items() for key in rows}
    require(set(approvals) <= known, 'unknown grant')
    for (entity, key), grant in approvals.items():
        require(grant == (sha(encode(indexed[entity][key])), FIELDS[entity]), 'stale or incomplete simulated grant')
    for entity, rows in indexed.items():
        for row in rows.values():
            for field, target in DEPENDENCIES.get(entity, {}).items():
                require(row[field] in indexed[target], 'orphan source link')
            if entity == 'reviews':
                require(indexed['interventions'][row['activity_id']]['descriptor_id'] == row['descriptor_id'], 'inconsistent review')
            if entity in ('prerequisites', 'affinities'):
                fields = ('base_id', 'target_id') if entity == 'prerequisites' else ('a_id', 'b_id')
                require(row[fields[0]] != row[fields[1]], 'self relation')
    retained = {e: set() for e in FIELDS}
    counts = {}
    # Parents precede dependents in FIELDS (including references before evidence).
    for entity, fields in FIELDS.items():
        counts[entity] = {'input': len(indexed[entity]), 'included': 0,
                          'no_grant': 0, 'dependency_withheld': 0}
        for key, row in indexed[entity].items():
            if (entity, key) not in approvals:
                counts[entity]['no_grant'] += 1
            elif any(row[f] not in retained[t] for f, t in DEPENDENCIES.get(entity, {}).items()):
                counts[entity]['dependency_withheld'] += 1
            else:
                retained[entity].add(key)
                counts[entity]['included'] += 1
    manifest = {'schema_version': '0.1-draft', 'bundle_version': 'v48-synthetic-draft',
                'scope': 'synthetic', 'state': 'draft', 'files': []}
    files = {}
    for entity, fields in sorted(FIELDS.items()):
        rows = [{f: indexed[entity][key][f] for f in fields} for key in retained[entity]]
        data = b''.join(r + b'\n' for r in sorted(map(encode, rows)))
        path = entity + '.jsonl'
        files[path] = data
        manifest['files'].append({'path': path, 'rows': len(rows), 'sha256': sha(data), 'entity': entity})
    return {'files': files, 'manifest': manifest, 'audit': counts,
            'publication_authorized': False, 'activate': False}


if __name__ == '__main__':
    tables = fixture()
    grants = simulated_approvals(tables)
    del grants['descriptors', 'SYN-D2']
    del grants['references', 'SYN-B1']
    result = project(tables, grants)
    print(json.dumps({k: v for k, v in result.items() if k != 'files'}, indent=2))
