"""Documentary pilot triage, never a diagnostic or authorization engine."""
from collections import defaultdict, Counter
from itertools import product


def compare_support(a, b):
    """Only compare explicit local support groups within the same booklet."""
    if a['caderno'] != b['caderno']:
        return 'contextos_distintos'
    if a.get('suporte_impresso') and a.get('suporte_impresso') == b.get('suporte_impresso'):
        return 'compartilhado'
    ga, gb = a.get('grupo_suporte'), b.get('grupo_suporte')
    if not ga or not gb:
        return 'desconhecido'
    return 'compartilhado' if ga == gb else 'grupos_distintos_registrados'


def item_ready(r):
    """Absence of a recorded alert is not confirmation of validity."""
    return (r.get('modo') in ('visual', 'textual')
            and r.get('alerta_catalogado') is False
            and r.get('pendencia_registrada') is False
            and r.get('posicao_conferida') is True)


def scope_review(relations, occurrences, allowed_booklets):
    """Return a restricted, auditable queue; all approvals remain disabled.

    Inputs must be normalized, edition-specific, and metadata-only. No answers,
    scores, or student records are accepted or needed. Booklet identifiers must
    distinguish editions and versions. Support groups are descriptive, not
    evidence of statistical independence.
    """
    if not allowed_booklets:
        raise ValueError('Empty pilot scope')
    allowed = set(allowed_booklets)
    index = defaultdict(lambda: defaultdict(list))
    positions, pairs_seen = set(), set()
    for r in occurrences:
        k = (r['caderno'], r['posicao'])
        if k in positions:
            raise ValueError('Duplicate booklet position')
        positions.add(k)
        if r['caderno'] in allowed:
            index[(r['descritor'], r['componente'])][r['caderno']].append(r)
    out = []
    for r in relations:
        k = (r['base'], r['alvo'], r['componente'])
        if k in pairs_seen or r['base'] == r['alvo']:
            raise ValueError('Duplicate or self relation')
        pairs_seen.add(k)
        a = index.get((r['base'], r['componente']), {})
        b = index.get((r['alvo'], r['componente']), {})
        contexts = []
        for book in sorted(set(a) & set(b)):
            counts, candidates = Counter(), []
            for x, y in product(a[book], b[book]):
                if x['item'] == y['item'] or x['etapa'] != y['etapa']:
                    counts['identidade_ou_etapa_incompativel'] += 1
                    continue
                if not item_ready(x) or not item_ready(y):
                    counts['pendencia_de_item'] += 1
                    continue
                support = compare_support(x, y)
                counts[support] += 1
                candidates.append({'base_posicao': x['posicao'], 'alvo_posicao': y['posicao'],
                                   'suporte': support})
            contexts.append({'caderno': book, 'etapas': sorted({x['etapa'] for x in a[book]+b[book]}),
                             'itens_base': sorted({x['item'] for x in a[book]}),
                             'itens_alvo': sorted({x['item'] for x in b[book]}),
                             'combinacoes': dict(counts), 'pares_para_revisao': candidates})
        counts = Counter()
        for c in contexts:
            counts.update(c['combinacoes'])
        if not contexts:
            state = 'fora_do_piloto_documental'
        elif r.get('alerta_relacao') is not False:
            state = 'conferir_relacao'
        elif counts['grupos_distintos_registrados']:
            state = 'revisar_grupos_distintos'
        elif counts['desconhecido']:
            state = 'revisar_identidade_do_suporte'
        elif counts['compartilhado']:
            state = 'revisar_suporte_compartilhado'
        else:
            state = 'resolver_pendencias_de_item'
        out.append({'base': r['base'], 'alvo': r['alvo'], 'componente': r['componente'],
                    'estado': state, 'contextos': contexts,
                    'autenticacao': 'pendente', 'pareceres': [],
                    'validacao_empirica': 'pendente', 'q_candidate': None,
                    'independencia_confirmada': False, 'aprovado': False, 'ativar': False})
    return out
