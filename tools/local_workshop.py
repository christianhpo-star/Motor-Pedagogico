"""Experimental single-workstation workshop. No public or production API.

The operator explicitly loads a locally authorized workbook. Loopback and a
per-process browser token limit this prototype; they are not user authentication
or institutional authorization. Never expose/forward this listener remotely.
"""
import argparse
import hmac
import json
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .catalog_interventions import discover
from .consult_interventions import EDITION, FIELDS, Library

ASSETS = Path(__file__).resolve().parents[1] / 'prototypes/recomposicao'
STATIC = {'/style.css': ('style.css', 'text/css; charset=utf-8'),
          '/app.js': ('app.js', 'text/javascript; charset=utf-8'),
          '/local_transport.js': ('local_transport.js', 'text/javascript; charset=utf-8')}
FLAGS = {'aplicar': False, 'ativar': False, 'inferencia_relacional': False}
CATALOG_FIELDS = ('descritor', 'componente', 'etapa', 'titulo', 'estado')
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; "
       "img-src 'self' data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
MAX_BODY = 4096


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError('duplicate field')
        out[key] = value
    return out


def local_query(library, route, data):
    """Explicit projections only; no paths, workbook rows or plan text returned."""
    if not isinstance(data, dict) or type(data.get('edicao')) is not int:
        raise ValueError('invalid request')
    if route == '/local/v1/catalog':
        if set(data) != {'edicao'} or data['edicao'] != EDITION:
            raise ValueError('invalid catalog context')
        result = discover(library, EDITION)
        return {'biblioteca': 'v11', 'edicao': EDITION,
                'resultados': [{k: row[k] for k in CATALOG_FIELDS}
                               for row in result['resultados']], **FLAGS}
    if route == '/local/v1/detail':
        if set(data) != {'edicao', 'descritor', 'componente', 'etapa'}:
            raise ValueError('invalid detail context')
        if any(not isinstance(data[k], str) or not data[k].strip() or len(data[k]) > 200
               for k in ('descritor', 'componente', 'etapa')):
            raise ValueError('invalid detail fields')
        result = library.consult(data['edicao'], data['descritor'], data['componente'], data['etapa'])
        proposal = result['proposta']
        return {**{k: result[k] for k in ('biblioteca', 'edicao', 'descritor', 'componente', 'etapa', 'estado')},
                'proposta': None if proposal is None else {k: proposal[k] for k in FIELDS},
                'requer_revisao_docente': True, **FLAGS}
    raise ValueError('unknown route')


class LocalServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, library, port=0):
        self.library = library
        self.token = secrets.token_urlsafe(32)
        # No configurable host, wildcard listener, forwarding or CORS.
        super().__init__(('127.0.0.1', port), Handler)
        self.host = f'127.0.0.1:{self.server_port}'
        self.origin = 'http://' + self.host


class Handler(BaseHTTPRequestHandler):
    server_version = 'MotorLocal'
    sys_version = ''

    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def log_message(self, *args):
        # Do not log requests, catalogue queries or tokens.
        pass

    def respond(self, status, body, mime='application/json; charset=utf-8'):
        self.close_connection = True
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('Content-Security-Policy', CSP)
        self.send_header('Connection', 'close')
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def json_response(self, status, data):
        self.respond(status, json.dumps(data, ensure_ascii=False, allow_nan=False).encode('utf-8'))

    def deny(self, status, code):
        self.json_response(status, {'erro': code})

    def same_site(self):
        # Strict host check also blocks DNS-rebinding names. Reject cross-site
        # contexts and unexpected origins rather than reflecting them.
        return (self.headers.get_all('Host') == [self.server.host] and
                self.headers.get('Sec-Fetch-Site', 'none') in ('none', 'same-origin') and
                self.headers.get('Origin', self.server.origin) == self.server.origin)

    def do_GET(self):
        if not self.same_site():
            return self.deny(403, 'acesso_local_negado')
        if self.path == '/':
            html = (ASSETS / 'index.html').read_text(encoding='utf-8')
            marker = '<script defer src="app.js"></script>'
            if html.count(marker) != 1:
                return self.deny(500, 'interface_incompativel')
            # Token is fresh per process, never part of URL or persistent disk.
            html = html.replace('<html lang="pt-BR">', '<html lang="pt-BR" data-mode="local">')
            html = html.replace(marker, '<meta name="motor-local-token" content="' + self.server.token + '">' +
                                '<script defer src="local_transport.js"></script>' + marker)
            return self.respond(200, html.encode('utf-8'), 'text/html; charset=utf-8')
        if self.path not in STATIC:
            return self.deny(404, 'rota_inexistente')
        filename, mime = STATIC[self.path]
        return self.respond(200, (ASSETS / filename).read_bytes(), mime)

    def do_POST(self):
        if not self.same_site() or self.headers.get_all('Origin') != [self.server.origin]:
            return self.deny(403, 'acesso_local_negado')
        tokens = self.headers.get_all('X-Motor-Session', [])
        if len(tokens) != 1 or not hmac.compare_digest(tokens[0].encode('utf-8'), self.server.token.encode('ascii')):
            return self.deny(403, 'sessao_local_invalida')
        if self.path not in ('/local/v1/catalog', '/local/v1/detail'):
            return self.deny(404, 'rota_inexistente')
        if self.headers.get_all('Content-Type') != ['application/json'] or self.headers.get('Transfer-Encoding'):
            return self.deny(415, 'formato_invalido')
        lengths = self.headers.get_all('Content-Length', [])
        if len(lengths) != 1 or not lengths[0].isascii() or not lengths[0].isdigit() or len(lengths[0]) > 6:
            return self.deny(400, 'tamanho_invalido')
        size = int(lengths[0])
        if not 0 < size <= MAX_BODY:
            return self.deny(413, 'tamanho_invalido')
        try:
            raw = self.rfile.read(size)
            if len(raw) != size:
                raise ValueError('incomplete body')
            payload = json.loads(raw.decode('utf-8'), object_pairs_hook=unique_object)
            result = local_query(self.server.library, self.path, payload)
        except (ValueError, UnicodeError, TimeoutError, RecursionError):
            return self.deny(400, 'consulta_invalida')
        except Exception:
            return self.deny(500, 'falha_na_consulta')
        return self.json_response(200, result)

    def do_OPTIONS(self):
        return self.deny(405, 'metodo_nao_permitido')

    do_PUT = do_DELETE = do_PATCH = do_HEAD = do_OPTIONS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', type=Path, required=True, help='Authorized local v11 workbook')
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    library = Library.open(args.library)
    with LocalServer(library, args.port) as server:
        print('Oficina local: ' + server.origin + '/', flush=True)
        print('Somente neste computador. Nao encaminhe a porta. Ctrl+C para encerrar.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
