"""Differential test against the actual v53 Python contract, not copied answers.
Run from repository root: python -m unittest discover -s tests -p 'test_google_query_parity.py' -v
Requires existing openpyxl and Node; no network or Google account.
"""
import itertools
import json
from pathlib import Path
import subprocess
import unittest
from collections import Counter

from tools.consumer_contract import CONTRACT, RELEASE, simulate

ROOT = Path(__file__).resolve().parents[1]
A, B = 'SYN-DGE-PRA', 'SYN-CONSELHO'
BASE = {'contrato': CONTRACT, 'edicao': 2026, 'componente': 'SYN-LP', 'etapa': 'SYN-6'}


def vectors():
    result = []
    def add(op, request, session):
        result.append({'op': op, 'request': request, 'session': session})
    # Exhaustive finite fixture coverage across common/forbidden contexts.
    for session, component, stage in itertools.product(
            (A, B, None, 'SYN-EXPIRED', 'SYN-OTHER'),
            ('SYN-LP', 'SYN-MAT', 'SYN-UNKNOWN'), ('SYN-6', 'SYN-8', 'SYN-9')):
        base = dict(BASE, componente=component, etapa=stage)
        for page, rev in itertools.product((1, 2, 3, 1000), (None, RELEASE, 'SYN-OLD')):
            add('catalogo', dict(base, pagina=page, revisao_biblioteca=rev), session)
        for code in [f'SYN-D{i:02d}' for i in range(30)] + ['SYN-D99']:
            add('detalhe', dict(base, descritor=code, revisao_biblioteca=RELEASE), session)
    # Extra and missing keys, invalid types, lexical bounds, and precedence.
    for op, req in [('catalogo', dict(BASE, pagina=1, revisao_biblioteca=None)),
                    ('detalhe', dict(BASE, descritor='SYN-D00', revisao_biblioteca=RELEASE))]:
        for session in (A, B, 'SYN-EXPIRED', {}, [], 7, True):
            for invalid in (None, [], {}, 1, True, 'SYN-INPUT'):
                add(op, invalid, session)
            for k in req:
                add(op, {x:v for x,v in req.items() if x != k}, session)
            for k in ('sessao','papel','escola','aluno','nota','ativar','__proto__'):
                add(op, dict(req, **{k: 'SYN-INPUT'}), session)
        for k in req:
            for v in (None, False, True, [], {}, 0, -1, 2027, 0.5, '', 'SYN-',
                      'SYN-X\n', 'SYN-\u00e9', 'SYN-X_Y', 'SYN-' + 'A'*196, 'SYN-' + 'A'*197):
                add(op, dict(req, **{k:v}), A)
    for op in ('gravar', 'constructor', '__proto__', None, [], 2):
        add(op, BASE, A)
    return result


class GoogleQueryParity(unittest.TestCase):
    def test_reference_and_exact_apps_script_sources(self):
        cases = vectors()
        expected = [simulate(c['op'], c['request'], simulated_session=c['session']) for c in cases]
        run = subprocess.run(['node', 'tests/google_query_parity.cjs'], cwd=ROOT,
                             input=json.dumps(cases), capture_output=True, text=True, check=True, timeout=30)
        report = json.loads(run.stdout)
        self.assertEqual(len(report['results']), len(expected))
        for i, (a, b) in enumerate(zip(expected, report['results'])):
            self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True), f'vector {i}')
        self.assertTrue(report['self']['passed'])
        print(json.dumps({'parity':len(cases),'guarded':report['guarded'],
                          'self_checks':len(report['self']['checks']), 'extra_checks':report['extra_checks'],
                          'states':dict(Counter(r['estado'] for r in expected))}, sort_keys=True))

if __name__ == '__main__':
    unittest.main()
