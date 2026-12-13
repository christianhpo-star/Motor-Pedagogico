"""Synthetic fixtures only. Run from the repository root: python -m unittest discover -s tests."""
import copy
import json
import tempfile
import subprocess
import sys
import unittest
from pathlib import Path

from openpyxl import Workbook, load_workbook
from tools import migrate as m


def fixture(root):
    rows = {key: [] for key in m.CONTRACT}
    def add(version, sheet, **fields):
        rows[version, sheet].append(fields)
    a, b = 'FICT_A', 'FICT_B'
    for code, comp in [(a, 'Ciências'), (b, 'Física')]:
        add('v02', 'Catálogo ampliado', **{'Código': code, 'Componente': comp, 'Descrição': 'Fictício: ' + code, 'Etapas': 'FICT_ETAPA', 'Natureza da descrição': 'Fictícia'})
        add('v09', 'Catálogo 2026', **{'Código': code, 'Componente': comp, 'ID atividade': 'FICT_INT' if code == a else None})
        add('v09', 'Índice científico', **{'Código': code, 'Componente': comp, 'Fontes candidatas': 'FICT_E1 | MG: FICT_E2'})
    add('v09', 'Natureza — atividades', **{'ID': 'FICT_INT', 'Código': a, 'Componente': 'Ciências', 'Título': 'Atividade fictícia', 'Status': 'Pendente — não ativar'})
    add('v09', 'Fila de expansão', **{'Código': b, 'Componente': 'Física'})
    add('v09', 'Revisão por etapa', **{'ID atividade': 'FICT_INT', 'Código': a, 'Componente': 'Ciências', 'Etapa registrada': 'FICT_ETAPA', 'Status': 'Pendente', 'Ativar sugestão?': 'Não'})
    add('v02', 'Grafo v0.2', **{'Origem candidata': a, 'Alvo candidato': b, 'Componente': 'Ciências', 'Ativar alerta?': 'Não', 'Tipo': 'Fictícia'})
    add('v03', 'Relações', **{'Base': a, 'Alvo': b, 'Ativar?': 'Não'})
    add('v03', 'Aplicabilidade', **{'Base': a, 'Alvo': b, 'Caderno': 'FICT_BOOK', 'Componente': 'Ciências', 'Ativar?': 'Não', 'Itens base distintos': 1, 'Itens alvo distintos': 1})
    for pos, code, comp in [(1, a, 'Ciências'), (2, b, 'Física')]:
        add('v02', 'Itens diagnóstica 2026', **{'Ano': 2026, 'Avaliação': 'FICT_AV', 'Instrumento': 'FICT_BOOK', 'Componente': comp, 'Etapa original': 'FICT_ETAPA', 'Posição': pos, 'Código item': 'FICT_ITEM_' + str(pos), 'Descritor': code})
    link = {'Descritor': a, 'Componente': 'Física', 'Etapa': 'FICT_ETAPA', 'Código CRMG original': 'FICT_CRMG', 'Página': 1}
    add('v02', 'Vínculo oficial CRMG', **link)
    add('v02', 'Vínculo oficial CRMG', **dict(link, Página=2))
    add('v09', 'CRMG — vínculos do lote', **link)
    add('v02', 'Afinidades CRMG', **{'Descritor A': a, 'Descritor B': b, 'Código CRMG': 'FICT_CRMG', 'Componente': 'Ciências'})
    for rid in ('FICT_E1', 'FICT_E2'):
        add('v09', 'Referências científicas', **{'ID': rid, 'Título': 'Referência fictícia', 'DOI ou URL persistente': 'https://example.invalid/' + rid})
    for version, filename in m.FILES.items():
        w = Workbook(); w.remove(w.active)
        for (v, name), fields in m.CONTRACT.items():
            if v != version: continue
            s = w.create_sheet(name); headers = fields.split('|'); s.append(headers)
            for row in rows[v, name]:
                s.append([row.get(h) for h in headers])
        s = w.create_sheet('Resumo fictício'); s.append(['Fórmula']); s.append(['=1+1'])
        w.save(root / filename)


class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
        fixture(self.root)
        self.tables, self.snapshots, self.sources = m.read_sources(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_preservation(self):
        t = m.normalize(self.tables)
        self.assertEqual(len(t['descriptors']), 2)
        self.assertEqual(len(t['curriculum_links']), 1)
        self.assertEqual(len(t['curriculum_occurrences']), 2)
        self.assertEqual(len(t['library_curriculum_occurrences']), 1)
        self.assertEqual(len(t['instruments'][0]['components']), 2)
        self.assertTrue(t['prerequisites'][0]['interdisciplinary'])
        self.assertFalse(t['prerequisites'][0]['active'])
        self.assertEqual({e['kind'] for e in t['evidence']}, {'index', 'context'})
        self.assertEqual(sum(isinstance(v, dict) for r in self.snapshots for v in r['values']), 4)
        for s in self.sources:
            self.assertEqual(s['sha256'], m.digest((self.root / s['filename']).read_bytes()))

    def test_reproducible_manifest(self):
        t = m.normalize(self.tables)
        out1, out2 = self.root / 'a', self.root / 'b'
        a = m.write_package(out1, t, self.snapshots, self.sources)
        b = m.write_package(out2, t, self.snapshots, self.sources)
        self.assertEqual(a, b); self.assertEqual(a['scope'], 'internal')
        for f in a['files']:
            self.assertEqual(m.digest((out1 / f['path']).read_bytes()), f['sha256'])
            self.assertEqual((out1 / f['path']).read_bytes(), (out2 / f['path']).read_bytes())
            if f['path'].endswith('.jsonl'):
                self.assertEqual(len([json.loads(x) for x in (out1 / f['path']).read_text(encoding='utf-8').splitlines()]), f['rows'])
        with self.assertRaises(ValueError): m.write_package(out1, t, self.snapshots, self.sources)

    def test_git_blocked(self):
        (self.root / '.git').mkdir()
        with self.assertRaisesRegex(ValueError, 'Git'):
            m.write_package(self.root / 'out', {}, [], [])

    def test_header_drift(self):
        path = self.root / m.FILES['v02']; w = load_workbook(path)
        w['Catálogo ampliado']['H1'] = 'Campo inesperado'; w.save(path)
        with self.assertRaisesRegex(ValueError, 'Header mismatch'): m.read_sources(self.root)

    def test_activation_blocked(self):
        self.tables['v02', 'Grafo v0.2'][0]['Ativar alerta?'] = 'Sim'
        with self.assertRaisesRegex(ValueError, 'active relation'): m.normalize(self.tables)

    def test_review_activation_blocked(self):
        self.tables['v09', 'Revisão por etapa'][0]['Ativar sugestão?'] = 'Sim'
        with self.assertRaisesRegex(ValueError, 'Review activation'): m.normalize(self.tables)

    def test_orphan_reference(self):
        self.tables['v09', 'Índice científico'][0]['Fontes candidatas'] = 'FICT_UNKNOWN'
        with self.assertRaisesRegex(ValueError, 'Orphan reference'): m.normalize(self.tables)

    def test_duplicate_position(self):
        self.tables['v02', 'Itens diagnóstica 2026'][1]['Posição'] = 1
        with self.assertRaisesRegex(ValueError, 'duplicate key'): m.normalize(self.tables)

    def test_position_gap(self):
        self.tables['v02', 'Itens diagnóstica 2026'][1]['Posição'] = 3
        with self.assertRaisesRegex(ValueError, 'position gap'): m.normalize(self.tables)

    def test_item_conflict(self):
        self.tables['v02', 'Itens diagnóstica 2026'][1]['Código item'] = 'FICT_ITEM_1'
        with self.assertRaisesRegex(ValueError, 'Inconsistent instrument or item'): m.normalize(self.tables)

    def test_cycle(self):
        r = copy.deepcopy(self.tables['v02', 'Grafo v0.2'][0])
        r.update({'Origem candidata': 'FICT_B', 'Alvo candidato': 'FICT_A', 'Componente': 'Física'})
        self.tables['v02', 'Grafo v0.2'].append(r)
        with self.assertRaisesRegex(ValueError, 'Cycle'): m.normalize(self.tables)

    def test_library_occurrence_conflict(self):
        self.tables['v09', 'CRMG — vínculos do lote'][0]['Página'] = 999
        with self.assertRaisesRegex(ValueError, 'Library source occurrence mismatch'): m.normalize(self.tables)

    def test_applicability_count(self):
        self.tables['v03', 'Aplicabilidade'][0]['Itens base distintos'] = 2
        with self.assertRaisesRegex(ValueError, 'Applicability item count mismatch'): m.normalize(self.tables)

    def test_public_scope_unavailable(self):
        result = subprocess.run([sys.executable, '-m', 'tools.migrate', '--source-dir', str(self.root), '--scope', 'public'], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('unrecognized arguments', result.stderr)

    def test_coverage(self):
        self.tables['v09', 'Fila de expansão'].clear()
        with self.assertRaisesRegex(ValueError, 'Coverage mismatch'): m.normalize(self.tables)


class Version11Tests(unittest.TestCase):
    """No real descriptors, source files or item keys are used in the tests."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
        fixture(self.root)
        path = self.root / m.FILES['v09']; w = load_workbook(path)
        w['Catálogo 2026']['I3'] = 'FICT_INT_B'
        w['Natureza — atividades'].append(['FICT_INT_B', 'FICT_B', 'Física', 'Fictícia B', None, None, None, None, None, None, None, 'Pendente — não ativar'])
        w['Fila de expansão'].delete_rows(2, 1)
        w['Revisão por etapa'].append(['FICT_INT_B', 'FICT_B', 'Física', 'FICT_ETAPA', None, 'Pendente', None, None, None, None, None, 'Não'])
        w['Índice científico']['E1'] = 'ID atividade v0.11'
        sheet = w.create_sheet('Evidências — Demais')
        sheet.append(m.CONTRACT['v09', 'Evidências — Humanas'].split('|'))
        sheet.append(['FICT_INT_B', 'FICT_B', 'Física', 'FICT_ETAPA', 'Fictícia', 'FICT_E1', 'FICT_E2'])
        self.path = self.root / 'MG_Biblioteca_Intervencoes_v11.xlsx'
        w.save(self.path); w.close()

    def tearDown(self):
        self.tmp.cleanup()

    def test_complete_library_and_provenance(self):
        rows, snapshots, sources = m.read_sources(self.root, 'v11')
        tables = m.normalize(rows, 'v11')
        self.assertEqual(len(tables['interventions']), 2)
        self.assertEqual(tables['expansion_queue'], [])
        self.assertTrue(all(r['source'][0] == 'v11' and not r['active'] for r in tables['interventions']))
        self.assertTrue(any(r['source'][:2] == ['v11', 'Evidências — Demais'] for r in tables['evidence']))
        self.assertIn('v11', {r['version'] for r in sources})
        self.assertNotIn('v09', {r['version'] for r in sources})
        out = self.root / 'new'; manifest = m.write_package(out, tables, snapshots, sources)
        self.assertEqual(manifest['bundle_version'], 'v11-internal-draft')
        self.assertEqual((out / 'expansion_queue.csv').read_text().strip(), 'descriptor_id,source')
        self.assertEqual((out / 'expansion_queue.jsonl').read_text(), '')

    def test_missing_new_evidence_sheet(self):
        w = load_workbook(self.path); w.remove(w['Evidências — Demais']); w.save(self.path); w.close()
        with self.assertRaisesRegex(ValueError, 'Missing contracted sheets'): m.read_sources(self.root, 'v11')

    def test_new_evidence_reference_must_exist(self):
        rows, _, _ = m.read_sources(self.root, 'v11')
        rows['v11', 'Evidências — Demais'][0]['Fontes candidatas da estratégia'] = 'FICT_UNKNOWN'
        with self.assertRaisesRegex(ValueError, 'Orphan reference'): m.normalize(rows, 'v11')

    def test_new_header_version_mismatch(self):
        w = load_workbook(self.path); w['Índice científico']['E1'] = 'ID atividade v0.9'; w.save(self.path); w.close()
        with self.assertRaisesRegex(ValueError, 'Header mismatch'): m.read_sources(self.root, 'v11')

    def test_cli_selects_new_version(self):
        result = subprocess.run([sys.executable, '-m', 'tools.migrate', '--source-dir', str(self.root), '--library-version', 'v11'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['counts']['expansion_queue'], 0)


if __name__ == '__main__':
    unittest.main()
