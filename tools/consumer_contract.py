"""Candidate inter-product query contract, exercised only on invented data.

No HTTP endpoint, real workbook reader, authentication, or persistence.
The simulated session is a test-harness input, never a grant from a browser.
A real adapter must establish identity and permitted context on the server.
"""
from .catalog_interventions import discover
from .consult_interventions import (
    ACTIVITY_SHEETS, ACTIVITY_STATUS, CATALOG, REVIEW, CODE, FIELDS, Library,
)

CONTRACT = '1.0-candidate'
RELEASE = 'SYN-v11-r1'
PAGE_SIZE = 25
FLAGS = {'aplicar': False, 'ativar': False, 'inferencia_relacional': False}
BASE = {'contrato', 'edicao', 'componente', 'etapa'}
SCHEMAS = {'catalogo': BASE | {'pagina', 'revisao_biblioteca'},
           'detalhe': BASE | {'descritor', 'revisao_biblioteca'}}
# Arbitrary, intentionally different scopes; not a proposal for real roles.
SIMULATED_SCOPES = {
    'SYN-DGE-PRA': frozenset({('SYN-LP', 'SYN-6'), ('SYN-LP', 'SYN-8')}),
    'SYN-CONSELHO': frozenset({('SYN-LP', 'SYN-6'), ('SYN-MAT', 'SYN-8')}),
}


def _fixture_library():
    """Thirty invented descriptors, each with two independently keyed stages."""
    tables = {name: [] for name in (CATALOG, REVIEW, *ACTIVITY_SHEETS)}
    for i in range(30):
        code = f'SYN-D{i:02d}'
        activity = f'SYN-A{i:02d}'
        component = 'SYN-LP' if i < 26 else 'SYN-MAT'
        sheet = ACTIVITY_SHEETS[i % len(ACTIVITY_SHEETS)]
        base = {CODE: code, 'Componente': component, 'ID atividade': activity}
        tables[CATALOG].append(dict(base, **{'Etapas do cat\u00e1logo (n\u00e3o aprovadas)': 'SYN-6; SYN-8'}))
        row = {CODE: code, 'ID': activity, 'Componente': component,
               'Status': ACTIVITY_STATUS, 'Etapas registradas no cat\u00e1logo': 'SYN-6; SYN-8',
               '_source': (sheet, len(tables[sheet])+2)}
        row.update({label: f'SYN-{field}-{i:02d}' for field, label in FIELDS.items()})
        tables[sheet].append(row)
        for stage in ('SYN-6', 'SYN-8'):
            tables[REVIEW].append(dict(base, **{'Etapa registrada': stage, 'Status': 'Pendente',
                'Ativar sugest\u00e3o?': 'N\u00e3o', '_source': (REVIEW, len(tables[REVIEW])+2)}))
    return Library(tables, 'synthetic')


def _response(state, **fields):
    """Explicitly disclose draft state; never echo rejected request content."""
    return {'contrato': CONTRACT, 'estado': state, **fields,
            'requer_revisao_docente': True, **FLAGS}


def _synthetic_text(value):
    return (isinstance(value, str) and 4 < len(value) <= 200 and
            value.startswith('SYN-') and all(c.isascii() and (c.isalnum() or c == '-') for c in value))


def simulate(operation, request, *, simulated_session=None):
    """Pure, synthetic contract harness. Session names are not credentials.

    The only trusted-input analogue is the explicit harness argument. A real
    consumer must authenticate and authorize the request without using this
    fixture mapping, and must never accept a client-asserted session or scope.
    """
    if simulated_session == 'SYN-EXPIRED':
        return _response('sessao_expirada')
    if not isinstance(simulated_session, str) or simulated_session not in SIMULATED_SCOPES:
        return _response('acesso_negado')
    if not isinstance(operation, str) or operation not in SCHEMAS or not isinstance(request, dict):
        return _response('consulta_invalida')
    if set(request) != SCHEMAS[operation]:
        return _response('consulta_invalida')
    if request['contrato'] != CONTRACT:
        return _response('contrato_incompativel')
    if type(request['edicao']) is not int or not all(_synthetic_text(request[k]) for k in ('componente', 'etapa')):
        return _response('consulta_invalida')
    scope = (request['componente'], request['etapa'])
    if scope not in SIMULATED_SCOPES[simulated_session]:
        return _response('acesso_negado')
    if request['edicao'] != 2026:
        return _response('edicao_nao_suportada')
    context = {'edicao': 2026, 'componente': scope[0], 'etapa': scope[1],
               'biblioteca': 'v11', 'revisao_biblioteca': RELEASE}
    if operation == 'catalogo':
        page = request['pagina']
        if type(page) is not int or not 1 <= page <= 1000:
            return _response('consulta_invalida')
        revision = request['revisao_biblioteca']
        if revision is None:
            if page != 1:
                return _response('consulta_invalida')
        elif not _synthetic_text(revision):
            return _response('consulta_invalida')
        elif revision != RELEASE:
            return _response('versao_alterada')
    else:
        if not _synthetic_text(request['descritor']) or not _synthetic_text(request['revisao_biblioteca']):
            return _response('consulta_invalida')
        if request['revisao_biblioteca'] != RELEASE:
            return _response('versao_alterada')
    try:
        library = _fixture_library()
        if operation == 'catalogo':
            result = discover(library, 2026, *scope)
            rows = result['resultados']
            if not rows or page > (len(rows)+PAGE_SIZE-1)//PAGE_SIZE:
                return _response('sem_resultados', **context, resultados=[], total=len(rows),
                                 pagina=page, por_pagina=PAGE_SIZE)
            selected = rows[(page-1)*PAGE_SIZE:page*PAGE_SIZE]
            return _response('consulta', **context, pagina=page, por_pagina=PAGE_SIZE,
                             total=len(rows), resultados=[{k: r[k] for k in ('descritor', 'titulo', 'estado')} for r in selected])
        result = library.consult(2026, request['descritor'], *scope)
        if result['estado'] != 'rascunho_para_revisao_docente':
            # Do not disclose existence or component/step of out-of-context rows.
            return _response('sem_proposta', **context, proposta=None)
        return _response('rascunho_para_revisao_docente', **context, descritor=result['descritor'],
                         proposta={key: result['proposta'][key] for key in FIELDS})
    except Exception:
        # No exception details, source paths or supplied values leave the harness.
        return _response('falha_temporaria')
