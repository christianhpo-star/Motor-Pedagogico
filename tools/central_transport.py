"""Loopback-only HTTP rehearsal of the synthetic v0.53 contract.

No workbook, institutional identity, persistent token, cloud resource or real
consumer. Ephemeral capabilities are issued by the test harness, not the API.
Never deploy or forward this listener. The real authorization design is pending.
"""
import json
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .consumer_contract import SIMULATED_SCOPES, _response, simulate

ROUTES = {'/candidate/v1/catalogo': 'catalogo', '/candidate/v1/detalhe': 'detalhe'}
STATUS = {'acesso_negado': 403, 'sessao_expirada': 401,
          'consulta_invalida': 400, 'contrato_incompativel': 409,
          'versao_alterada': 409, 'edicao_nao_suportada': 400,
          'falha_temporaria': 503, 'consulta': 200,
          'sem_resultados': 200, 'sem_proposta': 200,
          'rascunho_para_revisao_docente': 200}
MAX_BODY = 4096


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate field')
        result[key] = value
    return result


def reject_constant(_):
    raise ValueError('nonfinite JSON')


class RehearsalServer(ThreadingHTTPServer):
    """Fixture-only listener, bound to IPv4 loopback, with no issuance route."""
    daemon_threads = True

    def __init__(self, clock=time.monotonic):
        self.clock = clock
        self._grants = {}
        self._lock = threading.RLock()
        super().__init__(('127.0.0.1', 0), RehearsalHandler)
        self.host = f'127.0.0.1:{self.server_port}'

    def issue(self, scope, seconds=60):
        """Harness operation only. Never derive identity from a request field."""
        if scope not in SIMULATED_SCOPES or type(seconds) is not int or not 0 < seconds <= 600:
            raise ValueError('unsupported fixture grant')
        with self._lock:
            token = secrets.token_urlsafe(32)
            self._grants[token] = (scope, self.clock() + seconds)
            return token

    def revoke(self, token):
        with self._lock:
            self._grants.pop(token, None)

    def query(self, token, operation, request):
        # Serialize checks and fixture query relative to revocation in this test.
        with self._lock:
            grant = self._grants.get(token)
            if grant is None:
                return _response('acesso_negado')
            scope, expiry = grant
            if self.clock() >= expiry:
                return _response('sessao_expirada')
            return simulate(operation, request, simulated_session=scope)

    def server_close(self):
        with self._lock:
            self._grants.clear()
        super().server_close()


class RehearsalHandler(BaseHTTPRequestHandler):
    server_version = 'MotorRehearsal'
    sys_version = ''

    def setup(self):
        super().setup()
        self.connection.settimeout(3)

    def log_message(self, *args):
        pass

    def respond(self, state=None, result=None, status=None):
        result = _response(state) if result is None else result
        body = json.dumps(result, ensure_ascii=False, allow_nan=False).encode('utf-8')
        self.close_connection = True
        self.send_response(status if status is not None else STATUS[result['estado']])
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Connection', 'close')
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self):
        # Server-to-server rehearsal only: do not enable browser/CORS access.
        if (self.headers.get_all('Host') != [self.server.host] or
                self.headers.get_all('Origin') or self.headers.get('Sec-Fetch-Site')):
            return self.respond('acesso_negado')
        if self.path not in ROUTES:
            return self.respond('consulta_invalida', status=404)
        auth = self.headers.get_all('Authorization', [])
        if len(auth) != 1 or not auth[0].startswith('Bearer ') or len(auth[0]) > 100:
            return self.respond('acesso_negado')
        if self.headers.get_all('Content-Type') != ['application/json'] or self.headers.get_all('Transfer-Encoding'):
            return self.respond('consulta_invalida', status=415)
        lengths = self.headers.get_all('Content-Length', [])
        if len(lengths) != 1 or not lengths[0].isascii() or not lengths[0].isdigit() or len(lengths[0]) > 6:
            return self.respond('consulta_invalida')
        size = int(lengths[0])
        if not 0 < size <= MAX_BODY:
            return self.respond('consulta_invalida', status=413)
        try:
            raw = self.rfile.read(size)
            if len(raw) != size:
                raise ValueError('incomplete JSON')
            request = json.loads(raw.decode('utf-8'), object_pairs_hook=unique_pairs,
                                 parse_constant=reject_constant)
        except (ValueError, UnicodeError, TimeoutError, RecursionError):
            return self.respond('consulta_invalida')
        try:
            result = self.server.query(auth[0][7:], ROUTES[self.path], request)
        except Exception:
            return self.respond('falha_temporaria')
        return self.respond(result=result)

    def unsupported(self):
        return self.respond('consulta_invalida', status=405)

    do_GET = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = do_HEAD = unsupported
