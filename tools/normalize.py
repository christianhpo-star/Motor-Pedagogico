"""Normalização e validação dos vínculos entre entidades."""
from collections import Counter, defaultdict

from .common import encode, identity, require
from .contracts import ACTIVITIES


def unique(rows, field):
    result = {}
    for row in rows:
        key = row[field]
        require(key is not None and key != '' and key not in result, 'Missing/duplicate key: ' + field)
        result[key] = row
    return result


def no_cycles(nodes, edges):
    indegree = dict.fromkeys(nodes, 0)
    graph = defaultdict(list)
    for a, b in edges:
        require(a in indegree and b in indegree, 'Orphan relation')
        graph[a].append(b)
        indegree[b] += 1
    queue = [n for n in indegree if indegree[n] == 0]
    seen = 0
    while queue:
        node = queue.pop()
        seen += 1
        for target in graph[node]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    require(seen == len(nodes), 'Cycle in candidate graph')


def normalize(tables, library_version='v09'):
    """Build logical entities; retain the entire original row and its locator separately."""
    require(library_version in ('v09', 'v11'), 'Unsupported library version')
    def get(v, s):
        return tables[v, s]
    catalog = unique(get('v02', 'Catálogo ampliado'), 'Código')
    latest = unique(get(library_version, 'Catálogo 2026'), 'Código')
    require(set(catalog) == set(latest), 'Catalog mismatch')
    for code in catalog:
        require(catalog[code]['Componente'] == latest[code]['Componente'], 'Component mismatch')
    def did(code):
        require(code in catalog, 'Unknown descriptor')
        return identity('descriptor', 2026, catalog[code]['Componente'], code)
    def check_component(code, component, interdisciplinary=False):
        nature = {'Ciências', 'Biologia', 'Física', 'Química'}
        require(code in catalog, 'Unknown descriptor')
        canonical = catalog[code]['Componente']
        require(canonical == component or (interdisciplinary and {canonical, component} <= nature), 'Descriptor/component mismatch')
    def record(row, **fields):
        return dict(fields, source=row['_source'])
    descriptors = [record(r, descriptor_id=did(c), edition=2026, code=c, component=r['Componente'], description=r['Descrição'], description_kind=r['Natureza da descrição'], stages_original=r['Etapas'], latest_source=latest[c]['_source']) for c, r in catalog.items()]
    activities = unique([r for a in ACTIVITIES for r in get(library_version, a + ' — atividades')], 'ID')
    by_code = unique(list(activities.values()), 'Código')
    pending = unique(get(library_version, 'Fila de expansão'), 'Código')
    require(set(by_code).isdisjoint(pending) and set(by_code) | set(pending) == set(catalog), 'Coverage mismatch')
    proposals = []
    for aid, r in activities.items():
        check_component(r['Código'], r['Componente'])
        require(r['Status'] == 'Pendente — não ativar' and latest[r['Código']]['ID atividade'] == aid, 'Activity approval or catalog mismatch')
        proposals.append(record(r, activity_id=aid, descriptor_id=did(r['Código']), title=r['Título'], materials=r['Materiais'], intervention=r['Retomada — roteiro'], transfer=r['Nova evidência (tarefa diferente)'], criterion=r['Critério observável'], adaptation=r['Adaptação à etapa e modalidade'], duration=r['Duração estimada'], status=r['Status'], active=False))
    reviews = []
    for r in get(library_version, 'Revisão por etapa'):
        aid, code = r['ID atividade'], r['Código']
        require(aid in activities and activities[aid]['Código'] == code, 'Orphan review')
        check_component(code, r['Componente'])
        require(r['Ativar sugestão?'] == 'Não' and r['Status'] == 'Pendente', 'Review activation blocked')
        reviews.append(record(r, review_id=identity('review', aid, r['Etapa registrada']), activity_id=aid, descriptor_id=did(code), stage_original=r['Etapa registrada'], status=r['Status'], active=False))
    unique(reviews, 'review_id')
    relations, pairs = [], set()
    for r in get('v02', 'Grafo v0.2'):
        a, b = r['Origem candidata'], r['Alvo candidato']
        check_component(a, r['Componente']); check_component(b, r['Componente'], interdisciplinary=True)
        require((a, b) not in pairs and r['Ativar alerta?'] == 'Não', 'Duplicate or active relation')
        pairs.add((a, b))
        relations.append(record(r, relation_id=identity('relation', did(a), did(b)), base_id=did(a), target_id=did(b), component_original=r['Componente'], base_component=catalog[a]['Componente'], target_component=catalog[b]['Componente'], interdisciplinary=catalog[a]['Componente'] != catalog[b]['Componente'], kind=r['Tipo'], justification=r['Justificativa'], version=r['Versão'], status=r['Status'], active=False))
    no_cycles(catalog, pairs)
    compared = [(r['Base'], r['Alvo']) for r in get('v03', 'Relações')]
    require(len(compared) == len(pairs) and set(compared) == pairs and all(r['Ativar?'] == 'Não' for r in get('v03', 'Relações')), 'Graph version mismatch')
    instruments, items, positions = {}, {}, []
    instrument_components = defaultdict(set)
    for r in get('v02', 'Itens diagnóstica 2026'):
        code = r['Descritor']; check_component(code, r['Componente'], interdisciplinary=True)
        require(r['Ano'] == 2026 and type(r['Posição']) is int and r['Posição'] > 0, 'Invalid item position or edition')
        iid = identity('instrument', r['Ano'], r['Avaliação'], r['Instrumento'])
        item = identity('item', r['Ano'], r['Código item'])
        inst = dict(instrument_id=iid, edition=r['Ano'], assessment=r['Avaliação'], book=r['Instrumento'], stage_original=r['Etapa original'])
        obj = dict(item_id=item, edition=r['Ano'], code=r['Código item'], descriptor_id=did(code))
        require(instruments.setdefault(iid, inst) == inst and items.setdefault(item, obj) == obj, 'Inconsistent instrument or item')
        instrument_components[iid].add(r['Componente'])
        positions.append(record(r, position_id=identity('position', iid, r['Posição']), instrument_id=iid, item_id=item, position=r['Posição'], component_original=r['Componente'], component_differs_from_catalog=r['Componente'] != catalog[code]['Componente']))
    for iid, inst in instruments.items():
        inst['components'] = sorted(instrument_components[iid])
    unique(positions, 'position_id')
    per_book = defaultdict(list)
    for p in positions:
        per_book[p['instrument_id']].append(p['position'])
    for ps in per_book.values():
        require(sorted(ps) == list(range(1, len(ps) + 1)), 'Book position gap')
    links, occurrences = {}, []
    for r in get('v02', 'Vínculo oficial CRMG'):
        code = r['Descritor']; check_component(code, r['Componente'], interdisciplinary=True)
        lid = identity('curriculum_link', did(code), r['Componente'], r['Etapa'], r['Código CRMG original'])
        links.setdefault(lid, dict(link_id=lid, descriptor_id=did(code), component=r['Componente'], stage_original=r['Etapa'], curriculum_code_original=r['Código CRMG original'], curriculum_version=None))
        occurrences.append(record(r, occurrence_id=identity('occurrence', *r['_source']), link_id=lid, page=r['Página']))
    official_occurrences = Counter(encode({k:v for k,v in r.items() if k != '_source'}) for r in get('v02', 'Vínculo oficial CRMG'))
    library_occurrences = Counter(encode({k:v for k,v in r.items() if k != '_source'}) for r in get(library_version, 'CRMG — vínculos do lote'))
    require(not (library_occurrences - official_occurrences), 'Library source occurrence mismatch')
    library_links = []
    for r in get(library_version, 'CRMG — vínculos do lote'):
        lid = identity('curriculum_link', did(r['Descritor']), r['Componente'], r['Etapa'], r['Código CRMG original'])
        require(lid in links, 'Orphan curriculum link in library')
        library_links.append(record(r, occurrence_id=identity('library_occurrence', *r['_source']), link_id=lid, page=r['Página']))
    affinities = []
    for r in get('v02', 'Afinidades CRMG'):
        a, b = sorted((did(r['Descritor A']), did(r['Descritor B'])))
        require(a != b, 'Self affinity')
        affinities.append(record(r, affinity_id=identity('affinity', a, b, r['Código CRMG'], r['Componente']), a_id=a, b_id=b, curriculum_code=r['Código CRMG'], component_original=r['Componente'], kind='association'))
    unique(affinities, 'affinity_id')
    books = {r['book']: i for i, r in instruments.items()}
    per_descriptor = defaultdict(set)
    for p in positions:
        per_descriptor[p['instrument_id'], items[p['item_id']]['descriptor_id']].add(p['item_id'])
    applicability = []
    for r in get('v03', 'Aplicabilidade'):
        a, b, book = r['Base'], r['Alvo'], r['Caderno']
        require((a,b) in pairs and book in books and r['Ativar?'] == 'Não', 'Invalid applicability')
        require(len(per_descriptor[books[book], did(a)]) == r['Itens base distintos'] and len(per_descriptor[books[book], did(b)]) == r['Itens alvo distintos'], 'Applicability item count mismatch')
        applicability.append(record(r, applicability_id=identity('applicability', did(a), did(b), books[book], r['Componente']), relation_id=identity('relation', did(a), did(b)), instrument_id=books[book], component_original=r['Componente'], stage_original=r['Etapa'], base_items=r['Itens base distintos'], target_items=r['Itens alvo distintos'], active=False))
    unique(applicability, 'applicability_id')
    refs = unique(get(library_version, 'Referências científicas'), 'ID')
    references = [record(r, reference_id=k, title=r['Título'], authors_year=r['Autores e ano'], doi_or_url=r['DOI ou URL persistente'], method=r['Desenho e população'], limits=r['Limites'], reading_state=r['Proveniência / estado de leitura']) for k, r in refs.items()]
    for r in references:
        require(bool(r['doi_or_url']), 'Reference without locator')
    evidence = []
    for sheet, field, kind in [('Índice científico', 'Fontes candidatas', 'index')] + [(f'Evidências — {a}', f, k) for a in (('Natureza', 'Humanas', 'Demais') if library_version == 'v11' else ('Natureza', 'Humanas')) for f, k in [('Fontes candidatas da estratégia', 'strategy'), ('Estudos mineiros contextuais', 'context')]]:
        for r in get(library_version, sheet):
            code = r.get('Código', r.get('Descritor'))
            parts = str(r[field] or '').split(' | MG: ') if kind == 'index' else [str(r[field] or '')]
            for n, part in enumerate(parts):
                label = 'context' if n else kind
                for rid in part.split(';'):
                    rid = rid.strip()
                    if not rid or rid == '—':
                        continue
                    require(rid in refs, 'Orphan reference ID')
                    evidence.append(record(r, evidence_id=identity('evidence', *r['_source'], label, rid), descriptor_id=did(code), reference_id=rid, kind=label, status='candidate'))
    unique(evidence, 'evidence_id')
    return dict(descriptors=descriptors, interventions=proposals, reviews=reviews, prerequisites=relations, instruments=list(instruments.values()), items=list(items.values()), item_positions=positions, curriculum_links=list(links.values()), curriculum_occurrences=occurrences, library_curriculum_occurrences=library_links, affinities=affinities, applicability=applicability, expansion_queue=[record(r, descriptor_id=did(c)) for c,r in pending.items()], references=references, evidence=evidence)

