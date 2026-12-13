import copy
import tempfile
import unittest
from pathlib import Path

from openpyxl import Workbook
from tools.contracts import contracts_for
from tools.consult_interventions import (ACTIVITY_SHEETS, ACTIVITY_STATUS, CATALOG,
    CODE, EDITION, FIELDS, REVIEW, VERSION, Library)


def fixture():
    """One invented descriptor per contracted area, two exact stage labels."""
    selected = {name: [] for name in (CATALOG, REVIEW, *ACTIVITY_SHEETS)}
    for i, sheet in enumerate(ACTIVITY_SHEETS):
        code, activity = 'SYN-D' + str(i), 'SYN-A' + str(i)
        base = {CODE: code, 'Componente': 'SYN-C', 'ID atividade': activity}
        selected[CATALOG].append(dict(base, **{'Etapas do cat\u00e1logo (n\u00e3o aprovadas)': 'SYN-EJA; SYN-EF'}))
        a = {CODE: code, 'ID': activity, 'Componente': 'SYN-C', 'Status': ACTIVITY_STATUS,
             'Etapas registradas no cat\u00e1logo': 'SYN-EJA; SYN-EF', '_source': (sheet, 2)}
        a.update({name: 'SYN-' + field for field, name in FIELDS.items()})
        selected[sheet].append(a)
        for stage in ('SYN-EJA', 'SYN-EF'):
            selected[REVIEW].append(dict(base, **{'Etapa registrada': stage, 'Status': 'Pendente',
              'Ativar sugest\u00e3o?': 'N\u00e3o', '_source': (REVIEW, len(selected[REVIEW])+2)}))
    return selected


class ConsultationTest(unittest.TestCase):
    def setUp(self):
        self.data = fixture()
        self.library = Library(self.data, 'synthetic')

    def test_counts(self):
        counts = self.library.counts()
        self.assertEqual((counts['descritores'], counts['revisoes'], counts['rotulos_etapa']), (5, 10, 2))
        self.assertEqual(counts['ativadas'], 0)

    def test_exact_match_preserves_draft(self):
        before = copy.deepcopy(self.data)
        result = self.library.consult(EDITION, 'SYN-D0', 'SYN-C', 'SYN-EJA')
        self.assertEqual(result['estado'], 'rascunho_para_revisao_docente')
        self.assertEqual(result['atividade'], 'SYN-A0')
        self.assertEqual(result['proposta']['nova_evidencia'], 'SYN-nova_evidencia')
        self.assertEqual(result['status_original'], 'Pendente')
        self.assertEqual(before, self.data)
        self.assertFalse(result['aplicar'] or result['ativar'] or result['inferencia_relacional'])

    def test_no_fallback(self):
        for args, expected in [((2099,'SYN-D0','SYN-C','SYN-EF'),'edicao_nao_suportada'),
                               ((EDITION,'SYN-D9','SYN-C','SYN-EF'),'descritor_nao_localizado'),
                               ((EDITION,'SYN-D0','SYN-X','SYN-EF'),'componente_divergente'),
                               ((EDITION,'SYN-D0','SYN-C','syn-eja'),'etapa_sem_proposta_registrada')]:
            result = self.library.consult(*args)
            self.assertEqual(result['estado'], expected)
            self.assertIsNone(result['proposta'])

    def test_missing_or_duplicate_stage(self):
        self.data[REVIEW].pop()
        with self.assertRaises(ValueError):
            Library(self.data, 'synthetic')
        data = fixture()
        data[REVIEW].append(data[REVIEW][0])
        with self.assertRaises(ValueError):
            Library(data, 'synthetic')

    def test_missing_or_duplicate_activity(self):
        self.data[ACTIVITY_SHEETS[0]].clear()
        with self.assertRaises(ValueError):
            Library(self.data, 'synthetic')
        data = fixture()
        data[ACTIVITY_SHEETS[0]].append(data[ACTIVITY_SHEETS[0]][0])
        with self.assertRaises(ValueError):
            Library(data, 'synthetic')

    def test_inconsistent_reference(self):
        self.data[REVIEW][0]['ID atividade'] = 'SYN-OTHER'
        with self.assertRaises(ValueError):
            Library(self.data, 'synthetic')

    def test_active_state_blocked(self):
        self.data[REVIEW][0]['Ativar sugest\u00e3o?'] = 'Sim'
        with self.assertRaises(ValueError):
            Library(self.data, 'synthetic')

    def test_incomplete_draft_blocked(self):
        self.data[ACTIVITY_SHEETS[0]][0][FIELDS['nova_evidencia']] = None
        with self.assertRaises(ValueError):
            Library(self.data, 'synthetic')

    def test_invalid_context(self):
        with self.assertRaises(ValueError):
            self.library.consult(EDITION, '', 'SYN-C', 'SYN-EF')

    def test_workbook_roundtrip_and_schema_error(self):
        files, contract = contracts_for(VERSION)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / files[VERSION]
            book = Workbook()
            book.remove(book.active)
            for name, rows in self.data.items():
                sheet = book.create_sheet(name)
                headers = contract[VERSION, name].split('|')
                sheet.append(headers)
                for row in rows:
                    sheet.append([row.get(h) for h in headers])
            book.save(path)
            original = path.read_bytes()
            loaded = Library.open(path)
            self.assertEqual(loaded.counts(), self.library.counts())
            self.assertEqual(path.read_bytes(), original)
            book[CATALOG].cell(1,1,'unexpected')
            book.save(path)
            with self.assertRaises(ValueError):
                Library.open(path)
            book.close()


if __name__ == '__main__':
    unittest.main()
