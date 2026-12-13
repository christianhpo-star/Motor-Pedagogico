"""Synthetic fixtures only; no instruments or student data."""
import unittest
from tools.pilot_review import scope_review


def item(d, p, **kw):
    r = dict(item=f'fake-{p}', caderno='FICTICIO', posicao=p,
             descritor=d, componente='COMP', etapa='ETAPA', modo='visual',
             alerta_catalogado=False, pendencia_registrada=False,
             posicao_conferida=True, grupo_suporte=f'g{p}')
    r.update(kw)
    return r


class PilotTests(unittest.TestCase):
    def run_pair(self, rows, **kw):
        relation = dict(base='A', alvo='B', componente='COMP', alerta_relacao=False)
        relation.update(kw)
        result = scope_review([relation], rows, {'FICTICIO'})[0]
        self.assertIsNone(result['q_candidate'])
        for flag in ('independencia_confirmada', 'aprovado', 'ativar'):
            self.assertIs(result[flag], False)
        return result['estado']

    def test_distinct(self):
        self.assertEqual(self.run_pair([item('A', 1), item('B', 2)]), 'revisar_grupos_distintos')

    def test_shared(self):
        self.assertEqual(self.run_pair([item('A', 1), item('B', 2, grupo_suporte='g1')]), 'revisar_suporte_compartilhado')

    def test_printed_overrides_group(self):
        self.assertEqual(self.run_pair([item('A', 1, suporte_impresso='s'), item('B', 2, suporte_impresso='s')]), 'revisar_suporte_compartilhado')

    def test_unknown(self):
        self.assertEqual(self.run_pair([item('A', 1), item('B', 2, grupo_suporte=None)]), 'revisar_identidade_do_suporte')

    def test_partial_and_alerts(self):
        for change in ({'modo':'parcial'}, {'alerta_catalogado':True}, {'alerta_catalogado':None},
                       {'pendencia_registrada':True}, {'posicao_conferida':None}, {'modo':None}):
            with self.subTest(change=change):
                self.assertEqual(self.run_pair([item('A', 1), item('B', 2, **change)]), 'resolver_pendencias_de_item')

    def test_scope_and_component(self):
        for change in ({'caderno':'OUTRO'}, {'componente':'OUTRO'}):
            self.assertEqual(self.run_pair([item('A', 1), item('B', 2, **change)]), 'fora_do_piloto_documental')

    def test_relation_alert(self):
        for value in (True, None):
            self.assertEqual(self.run_pair([item('A', 1), item('B', 2)], alerta_relacao=value), 'conferir_relacao')

    def test_context_mismatch(self):
        self.assertEqual(self.run_pair([item('A', 1), item('B', 2, etapa='OUTRA')]), 'resolver_pendencias_de_item')
        self.assertEqual(self.run_pair([item('A', 1), item('B', 2, item='fake-1')]), 'resolver_pendencias_de_item')

    def test_duplicate_position(self):
        with self.assertRaises(ValueError):
            self.run_pair([item('A', 1), item('B', 1)])

    def test_duplicate_relation(self):
        r = dict(base='A', alvo='B', componente='COMP', alerta_relacao=False)
        with self.assertRaises(ValueError):
            scope_review([r, r], [item('A', 1), item('B', 2)], {'FICTICIO'})

    def test_clean_alternative(self):
        self.assertEqual(self.run_pair([item('A', 1), item('B', 2, modo='parcial'), item('B', 3)]), 'revisar_grupos_distintos')


if __name__ == '__main__':
    unittest.main()
