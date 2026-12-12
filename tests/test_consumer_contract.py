import copy
import json
import unittest
from unittest.mock import patch

from tools.consumer_contract import CONTRACT, RELEASE, FLAGS, PAGE_SIZE, simulate
from tools.consult_interventions import FIELDS

DGE = 'SYN-DGE-PRA'
CCA = 'SYN-CONSELHO'


def catalog(**changes):
    return dict({'contrato': CONTRACT, 'edicao': 2026, 'componente': 'SYN-LP',
                 'etapa': 'SYN-6', 'pagina': 1, 'revisao_biblioteca': None}, **changes)


def detail(**changes):
    r = catalog(); del r['pagina']
    return dict(r, **({'descritor': 'SYN-D00', 'revisao_biblioteca': RELEASE} | changes))


class ConsumerContractTest(unittest.TestCase):
    def test_default_deny_and_expired(self):
        for session,state in [(None,'acesso_negado'),('SYN-OTHER','acesso_negado'),
                              ('SYN-EXPIRED','sessao_expirada')]:
            for operation,request in [('catalogo',catalog()),('detalhe',detail())]:
                result=simulate(operation,request,simulated_session=session)
                self.assertEqual(result['estado'],state)
                self.assertNotIn('resultados',result); self.assertNotIn('proposta',result)

    def test_distinct_scopes_for_both_consumers(self):
        for session,component,stage,allowed in [(DGE,'SYN-LP','SYN-8',True),
                (CCA,'SYN-LP','SYN-8',False),(DGE,'SYN-MAT','SYN-8',False),
                (CCA,'SYN-MAT','SYN-8',True)]:
            r=simulate('catalogo',catalog(componente=component,etapa=stage),simulated_session=session)
            self.assertEqual(r['estado'],'consulta' if allowed else 'acesso_negado')

    def test_body_cannot_grant_access(self):
        for k,v in [('sessao',DGE),('papel','gestao'),('aluno','SYN-PESSOA'),
                    ('ativar',True),('escola','SYN-ESCOLA'),('nota',10)]:
            r=simulate('detalhe',detail(**{k:v}),simulated_session=DGE)
            self.assertEqual(r['estado'],'consulta_invalida')
            if isinstance(v,str):
                self.assertNotIn(v,json.dumps(r))

    def test_exact_schema_and_types(self):
        for request in (None,[],{'contrato':CONTRACT},catalog(edicao=True),catalog(etapa=''),
                        catalog(etapa='6 ano'),catalog(componente=['SYN-LP']),catalog(pagina=True),
                        catalog(pagina=0),catalog(pagina=1001)):
            self.assertEqual(simulate('catalogo',request,simulated_session=DGE)['estado'],'consulta_invalida')
        self.assertEqual(simulate('gravar',detail(),simulated_session=DGE)['estado'],'consulta_invalida')

    def test_contract_and_edition_version(self):
        self.assertEqual(simulate('catalogo',catalog(contrato='2.0'),simulated_session=DGE)['estado'],'contrato_incompativel')
        self.assertEqual(simulate('catalogo',catalog(edicao=2027),simulated_session=DGE)['estado'],'edicao_nao_suportada')
        self.assertEqual(simulate('detalhe',detail(revisao_biblioteca='SYN-OLD'),simulated_session=DGE)['estado'],'versao_alterada')

    def test_pagination_and_identity(self):
        first=simulate('catalogo',catalog(),simulated_session=DGE)
        second=simulate('catalogo',catalog(pagina=2,revisao_biblioteca=RELEASE),simulated_session=DGE)
        empty=simulate('catalogo',catalog(pagina=3,revisao_biblioteca=RELEASE),simulated_session=DGE)
        self.assertEqual(len(first['resultados']),PAGE_SIZE)
        self.assertEqual(len(second['resultados']),1)
        self.assertEqual(first['total'],26);self.assertEqual(second['total'],26)
        self.assertEqual(empty['estado'],'sem_resultados');self.assertEqual(empty['total'],26)
        ids=[r['descritor'] for r in first['resultados']+second['resultados']]
        self.assertEqual(ids,sorted(set(ids)));self.assertEqual(len(ids),26)
        self.assertEqual(first['revisao_biblioteca'],second['revisao_biblioteca'])

    def test_catalog_requires_revision_for_continuation(self):
        for page,revision,state in [(2,None,'consulta_invalida'),(1,'SYN-OLD','versao_alterada'),(2,'SYN-OLD','versao_alterada'),(2,RELEASE,'consulta')]:
            r=simulate('catalogo',catalog(pagina=page,revisao_biblioteca=revision),simulated_session=DGE)
            self.assertEqual(r['estado'],state)
            if state!='consulta': self.assertNotIn('resultados',r)

    def test_catalog_projection(self):
        r=simulate('catalogo',catalog(),simulated_session=DGE)
        self.assertTrue(all(set(x)=={'descritor','titulo','estado'} for x in r['resultados']))
        self.assertTrue(all(x['estado']=='rascunho_para_revisao_docente' for x in r['resultados']))

    def test_both_consumers_get_same_proposal_in_common_scope(self):
        a=simulate('detalhe',detail(),simulated_session=DGE)
        b=simulate('detalhe',detail(),simulated_session=CCA)
        self.assertEqual(a,b)
        self.assertEqual(a['estado'],'rascunho_para_revisao_docente')
        self.assertEqual(set(a['proposta']),set(FIELDS))
        self.assertEqual(a['proposta']['nova_evidencia'],'SYN-nova_evidencia-00')

    def test_detail_scope_deny_even_for_known_descriptor(self):
        r=simulate('detalhe',detail(etapa='SYN-8'),simulated_session=CCA)
        self.assertEqual(r['estado'],'acesso_negado');self.assertNotIn('proposta',r)

    def test_no_cross_context_fallback_or_existence_leak(self):
        wrong_component=simulate('detalhe',detail(descritor='SYN-D29'),simulated_session=DGE)
        unknown=simulate('detalhe',detail(descritor='SYN-D99'),simulated_session=DGE)
        self.assertEqual(wrong_component,unknown)
        self.assertEqual(unknown['estado'],'sem_proposta');self.assertIsNone(unknown['proposta'])

    def test_same_descriptor_distinct_stages(self):
        first=simulate('detalhe',detail(),simulated_session=DGE)
        second=simulate('detalhe',detail(etapa='SYN-8'),simulated_session=DGE)
        self.assertEqual(first['descritor'],second['descritor'])
        self.assertNotEqual(first['etapa'],second['etapa'])

    def test_internal_fields_never_projected(self):
        for r in (simulate('catalogo',catalog(),simulated_session=DGE),simulate('detalhe',detail(),simulated_session=DGE)):
            s=json.dumps(r)
            for key in ('proveniencia','_source','sha256','atividade','sessao','SYN-A00','ID atividade'):
                self.assertNotIn(key,s)
            self.assertTrue(r['requer_revisao_docente'])
            self.assertTrue(all(r[k] is v for k,v in FLAGS.items()))

    def test_failure_is_not_empty_and_has_no_exception_detail(self):
        with patch('tools.consumer_contract._fixture_library',side_effect=RuntimeError('private-source-path')):
            result=simulate('detalhe',detail(),simulated_session=DGE)
        self.assertEqual(result['estado'],'falha_temporaria')
        self.assertNotIn('private-source-path',json.dumps(result));self.assertNotIn('proposta',result)

    def test_no_input_mutation_and_repeatable(self):
        data=detail(); saved=copy.deepcopy(data)
        a=simulate('detalhe',data,simulated_session=DGE)
        self.assertEqual(data,saved);self.assertEqual(a,simulate('detalhe',data,simulated_session=DGE))


if __name__=='__main__':unittest.main()
