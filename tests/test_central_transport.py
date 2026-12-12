import http.client
import json
import threading
import unittest
from unittest.mock import patch

from tools.central_transport import RehearsalServer
from tools.consumer_contract import CONTRACT, RELEASE, simulate

DGE = 'SYN-DGE-PRA'
CCA = 'SYN-CONSELHO'
CAT = dict(contrato=CONTRACT, edicao=2026, componente='SYN-LP', etapa='SYN-6',
           pagina=1, revisao_biblioteca=None)
DET = {k: v for k, v in CAT.items() if k != 'pagina'} | dict(descritor='SYN-D00', revisao_biblioteca=RELEASE)


class TransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.now = 0
        cls.server = RehearsalServer(clock=lambda: cls.now)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=3)

    def setUp(self):
        type(self).now = 0
        self.dge = self.server.issue(DGE)
        self.cca = self.server.issue(CCA)

    def tearDown(self):
        self.server.revoke(self.dge)
        self.server.revoke(self.cca)

    def call(self, token, request=DET, route='/candidate/v1/detalhe', headers=None, method='POST', raw=None):
        h = {'Content-Type': 'application/json'}
        if token is not None:
            h['Authorization'] = 'Bearer ' + token
        h.update(headers or {})
        c = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=3)
        try:
            c.request(method, route, body=json.dumps(request).encode() if raw is None else raw, headers=h)
            response = c.getresponse()
            self.assertEqual(response.getheader('Cache-Control'), 'no-store')
            return response.status, json.loads(response.read())
        finally:
            c.close()

    def state(self, token, status, state, **kwargs):
        code, result = self.call(token, **kwargs)
        self.assertEqual((code, result['estado']), (status, state))
        self.assertIs(result['ativar'], False)
        self.assertIs(result['aplicar'], False)
        return result

    def test_shared_result_matches_reference(self):
        a = self.call(self.dge)
        self.assertEqual(a, self.call(self.cca))
        self.assertEqual(a, (200, simulate('detalhe', DET, simulated_session=DGE)))

    def test_pagination(self):
        path = '/candidate/v1/catalogo'
        first = self.state(self.dge, 200, 'consulta', request=CAT, route=path)
        second = self.state(self.dge, 200, 'consulta', route=path,
                            request=CAT | dict(pagina=2,revisao_biblioteca=first['revisao_biblioteca']))
        self.assertEqual(len(first['resultados'])+len(second['resultados']),26)
        self.assertEqual(second['revisao_biblioteca'], RELEASE)

    def test_scope_and_unknown_denied(self):
        self.state(self.cca,403,'acesso_negado',request=DET | {'etapa':'SYN-8'})
        self.state(self.dge,200,'rascunho_para_revisao_docente',request=DET | {'etapa':'SYN-8'})
        for token in (None,'not-issued',DGE):
            self.assertNotIn('proposta',self.state(token,403,'acesso_negado'))

    def test_revocation_and_expiry(self):
        self.server.revoke(self.dge)
        self.state(self.dge,403,'acesso_negado')
        type(self).now=60
        self.state(self.cca,401,'sessao_expirada')

    def test_versions(self):
        for changes,state in [({'contrato':'other'},'contrato_incompativel'),
                              ({'revisao_biblioteca':'SYN-OLD'},'versao_alterada')]:
            self.state(self.dge,409,state,request=DET | changes)

    def test_missing_not_failure(self):
        self.state(self.dge,200,'sem_proposta',request=DET | {'descritor':'SYN-D99'})
        with patch('tools.central_transport.simulate',side_effect=RuntimeError('SECRET-PATH')):
            response=self.state(self.dge,503,'falha_temporaria')
            self.assertNotIn('SECRET-PATH',str(response))
            self.assertNotIn('proposta',response)

    def test_invalid_payload(self):
        for raw in (b'{"edicao":1,"edicao":2}',b'NaN',b'\xff',b'{',b'[]'):
            self.state(self.dge,400,'consulta_invalida',raw=raw)
        self.state(self.dge,400,'consulta_invalida',request=DET | {'aluno':'SYN-PESSOA'})
        self.state(self.dge,413,'consulta_invalida',raw=b'x'*4097)
        self.state(self.dge,415,'consulta_invalida',headers={'Content-Type':'text/plain'})

    def test_no_browser_or_wrong_host(self):
        for headers in ({'Origin':'http://localhost'}, {'Host':'wrong'}, {'Sec-Fetch-Site':'same-origin'}):
            self.state(self.dge,403,'acesso_negado',headers=headers)

    def test_no_write_no_grant_route(self):
        self.state(self.dge,404,'consulta_invalida',route='/candidate/v1/issue')
        self.state(self.dge,405,'consulta_invalida',method='PUT')
        self.state(self.dge,405,'consulta_invalida',method='GET')


if __name__ == '__main__': unittest.main()
