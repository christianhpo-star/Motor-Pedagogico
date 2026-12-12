import unittest
from test_consult_interventions import fixture
from tools.consult_interventions import Library, EDITION
from tools.catalog_interventions import discover


class CatalogTest(unittest.TestCase):
    def setUp(self):
        self.library = Library(fixture(), 'synthetic')

    def test_all_contexts(self):
        result = discover(self.library, EDITION)
        self.assertEqual(len(result['resultados']), 10)
        self.assertEqual(result['etapas'], ['SYN-EF', 'SYN-EJA'])
        self.assertFalse(result['ativar'] or result['aplicar'] or result['inferencia_relacional'])

    def test_exact_stage(self):
        rows = discover(self.library, EDITION, 'SYN-C', 'SYN-EJA')['resultados']
        self.assertEqual(len(rows), 5)
        self.assertTrue(all(r['etapa'] == 'SYN-EJA' for r in rows))
        self.assertEqual(discover(self.library, EDITION, stage='syn-eja')['estado'], 'sem_resultados')

    def test_search(self):
        rows = discover(self.library, EDITION, query='syn-d0')['resultados']
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(r['descritor'] == 'SYN-D0' for r in rows))

    def test_no_fallback(self):
        self.assertEqual(discover(self.library, 2099)['estado'], 'edicao_nao_suportada')
        self.assertEqual(discover(self.library, EDITION, 'SYN-X')['resultados'], [])

    def test_consult_link(self):
        for row in discover(self.library, EDITION)['resultados']:
            detail = self.library.consult(EDITION, row['descritor'], row['componente'], row['etapa'])
            self.assertEqual(detail['atividade'], row['atividade'])
            self.assertEqual(detail['estado'], row['estado'])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            discover(self.library, EDITION, query=None)
