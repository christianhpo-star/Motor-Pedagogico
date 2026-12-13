import copy
import http.client
import json
import re
import threading
import unittest

from test_consult_interventions import fixture
from tools.consult_interventions import Library
from tools.local_workshop import LocalServer, local_query, CATALOG_FIELDS, FLAGS


class LocalWorkshopTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.library = Library(fixture(), 'synthetic')
        cls.server = LocalServer(cls.library)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()

    def request(self, path, data=None, headers=None, method=None, raw=None):
        request_headers = {'Origin': self.server.origin,
                           'X-Motor-Session': self.server.token,
                           'Content-Type': 'application/json'}
        request_headers.update(headers or {})
        if raw is not None:
            body = raw
        else:
            body = None if data is None else json.dumps(data).encode()
        with_connection = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=4)
        try:
            with_connection.request(method or ('GET' if body is None else 'POST'), path, body=body, headers=request_headers)
            response = with_connection.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            with_connection.close()

    def catalog(self):
        return self.request('/local/v1/catalog', {'edicao':2026})

    def detail_data(self):
        return {'edicao':2026,'descritor':'SYN-D0','componente':'SYN-C','etapa':'SYN-EF'}

    def test_listener_and_bootstrap(self):
        self.assertEqual(self.server.server_address[0], '127.0.0.1')
        status, headers, body = self.request('/')
        self.assertEqual(status, 200)
        self.assertEqual(re.search(rb'name="motor-local-token" content="([^"]+)"',body).group(1).decode(),self.server.token)
        self.assertIn(b'local_transport.js', body)
        self.assertEqual(headers['Cache-Control'],'no-store')
        self.assertEqual(headers['X-Frame-Options'],'DENY')
        self.assertIn("connect-src 'self'",headers['Content-Security-Policy'])
        self.assertNotIn('Access-Control-Allow-Origin',headers)

    def test_catalog_minimum_and_stage_identity(self):
        status, headers, body = self.catalog(); self.assertEqual(status,200)
        data=json.loads(body); rows=data['resultados']
        self.assertEqual(len(rows),10)
        self.assertEqual(len({(r['descritor'],r['componente'],r['etapa']) for r in rows}),10)
        self.assertTrue(all(set(row)==set(CATALOG_FIELDS) for row in rows))
        self.assertTrue(all(data[k] is v for k,v in FLAGS.items()))
        self.assertNotIn(self.server.token.encode(),body)
        self.assertNotIn(b'proveniencia',body)

    def test_detail_exact_and_no_private_locator(self):
        data=json.loads(self.request('/local/v1/detail',self.detail_data())[2])
        self.assertEqual(data['proposta']['nova_evidencia'],'SYN-nova_evidencia')
        self.assertEqual(data['estado'],'rascunho_para_revisao_docente')
        self.assertTrue(data['requer_revisao_docente'])
        self.assertTrue(all(data[k] is v for k,v in FLAGS.items()))
        self.assertNotIn('proveniencia',data)
        self.assertNotIn('atividade',data)

    def test_unknown_context_no_fallback(self):
        for changes,state in [({'etapa':'SYN-OTHER'},'etapa_sem_proposta_registrada'),({'componente':'SYN-X'},'componente_divergente'),({'edicao':2099},'edicao_nao_suportada')]:
            data=json.loads(self.request('/local/v1/detail',dict(self.detail_data(),**changes))[2])
            self.assertEqual(data['estado'],state); self.assertIsNone(data['proposta'])

    def test_denied_token(self):
        for token in ('', 'stale', 'invalid'):
            self.assertEqual(self.request('/local/v1/catalog',{'edicao':2026},{'X-Motor-Session':token})[0],403)

    def test_host_origin_and_fetch_site(self):
        for headers in ({'Host':'other.example'},{'Origin':'https://other.example'},{'Sec-Fetch-Site':'cross-site'},{'Sec-Fetch-Site':'same-site'}):
            self.assertEqual(self.request('/local/v1/catalog',{'edicao':2026},headers)[0],403)
            self.assertEqual(self.request('/',headers=headers)[0],403)

    def test_forbidden_extra_fields(self):
        for body in (dict(self.detail_data(),note='SYN-not-a-contract-field'),dict(self.detail_data(),aplicar=True),dict(self.detail_data(),student='SYN-TEST')):
            self.assertEqual(self.request('/local/v1/detail',body)[0],400)

    def test_invalid_values(self):
        for body in ({'edicao':True},{'edicao':'2026'},{'edicao':2099}, {'edicao':2026,'extra':None}):
            self.assertEqual(self.request('/local/v1/catalog',body)[0],400)
        self.assertEqual(self.request('/local/v1/detail',dict(self.detail_data(),etapa='x'*201))[0],400)

    def test_invalid_json_and_size(self):
        for body in (b'{',b'{"edicao":2026,"edicao":2026}',b'[]',b'\xff'):
            self.assertEqual(self.request('/local/v1/catalog',raw=body)[0],400)
        self.assertEqual(self.request('/local/v1/catalog',raw=b'x'*4097)[0],413)
        self.assertEqual(self.request('/local/v1/catalog',{'edicao':2026},{'Content-Type':'text/plain'})[0],415)

    def test_only_allowlisted_routes_and_methods(self):
        for route in ('/data.xlsx','/../tools/common.py','/local/v1/catalog','/style.css?private=1'):
            self.assertEqual(self.request(route)[0],404)
        self.assertEqual(self.request('/local/v1/plan',{'edicao':2026})[0],404)
        self.assertEqual(self.request('/local/v1/catalog',method='PUT')[0],405)
        self.assertEqual(self.request('/local/v1/catalog',method='OPTIONS')[0],405)
        for asset in ('/style.css','/app.js','/local_transport.js'):
            self.assertEqual(self.request(asset)[0],200)

    def test_read_only_and_no_activation(self):
        before=copy.deepcopy(self.library.index)
        self.catalog(); self.request('/local/v1/detail',self.detail_data())
        self.assertEqual(before,self.library.index)

    def test_token_rotates(self):
        with LocalServer(self.library) as other:
            self.assertNotEqual(self.server.token,other.token)

    def test_invalid_route_or_type_direct(self):
        for path,body in (('unexpected',{'edicao':2026}),('/local/v1/catalog',None)):
            with self.assertRaises(ValueError): local_query(self.library,path,body)


if __name__=='__main__': unittest.main()
