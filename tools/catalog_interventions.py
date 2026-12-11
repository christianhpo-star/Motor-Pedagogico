"""Read-only discovery over the validated v11 Library. No ranking or export."""
from .consult_interventions import EDITION, FIELDS, text_value
from .common import require


def discover(library, edition, component=None, stage=None, query=''):
    """Exact context filters; optional literal search in code and draft title.

    Intended for authorized local use, not a public API. Stage labels remain
    unchanged; returned rows are discovery results, not recommendations.
    """
    require(type(edition) is int and isinstance(query, str) and
            all(v is None or text_value(v) for v in (component, stage)),
            'invalid discovery context')
    base = {'edicao': edition, 'biblioteca': 'v11', 'resultados': [],
            'aplicar': False, 'ativar': False, 'inferencia_relacional': False}
    if edition != EDITION:
        return dict(base, estado='edicao_nao_suportada')
    components = sorted(set(library.catalog.values()))
    stages = sorted({s for code, s in library.index
                     if component is None or library.catalog[code] == component})
    q = query.strip().casefold()
    rows = []
    for (code, label), (activity, _) in sorted(library.index.items()):
        comp = library.catalog[code]
        title = activity[FIELDS['titulo']]
        if ((component is not None and comp != component) or
                (stage is not None and label != stage) or
                (q and q not in (code + ' ' + title).casefold())):
            continue
        rows.append({'descritor': code, 'componente': comp, 'etapa': label,
                     'titulo': title, 'atividade': activity['ID'],
                     'estado': 'rascunho_para_revisao_docente'})
    return dict(base, estado='consulta' if rows else 'sem_resultados',
                componentes=components, etapas=stages, resultados=rows)
