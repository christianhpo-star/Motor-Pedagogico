"""Private, read-only consultation of the v11 intervention drafts.

No student input, ranking, relation activation, API, or public export.
Run only in an environment already authorized to access the library.
"""
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import load_workbook

from .common import digest, require
from .contracts import ACTIVITIES, contracts_for

VERSION = 'v11'
EDITION = 2026
CATALOG = 'Cat\u00e1logo 2026'
REVIEW = 'Revis\u00e3o por etapa'
CODE = 'C\u00f3digo'
ACTIVITY_STATUS = 'Pendente \u2014 n\u00e3o ativar'
ACTIVITY_SHEETS = tuple(a + ' \u2014 atividades' for a in ACTIVITIES)
FIELDS = {
    'titulo': 'T\u00edtulo', 'materiais': 'Materiais',
    'retomada': 'Retomada \u2014 roteiro',
    'nova_evidencia': 'Nova evid\u00eancia (tarefa diferente)',
    'criterio_observavel': 'Crit\u00e9rio observ\u00e1vel',
    'adaptacao': 'Adapta\u00e7\u00e3o \u00e0 etapa e modalidade',
    'duracao_estimada': 'Dura\u00e7\u00e3o estimada',
}


def text_value(value):
    return isinstance(value, str) and bool(value.strip())


def stages(value):
    require(text_value(value), 'missing stage list')
    labels = value.split('; ')
    require(all(text_value(x) for x in labels) and len(labels) == len(set(labels)),
            'invalid or duplicate stage label')
    return set(labels)


def unique(rows, field):
    result = {}
    for row in rows:
        key = row[field]
        require(text_value(key) and key not in result, 'missing or duplicate catalog key')
        result[key] = row
    return result


def read_selected(path):
    """Reuse the exact versioned headers; keep all reads local and immutable."""
    path = Path(path)
    files, contract = contracts_for(VERSION)
    require(path.name == files[VERSION], 'unexpected workbook version/name')
    before = digest(path.read_bytes())
    book = load_workbook(path, read_only=True, data_only=False)
    selected = {}
    try:
        for name in (CATALOG, REVIEW, *ACTIVITY_SHEETS):
            require(name in book.sheetnames, 'missing contracted sheet')
            sheet = book[name]
            sheet.reset_dimensions()
            headers = contract[VERSION, name].split('|')
            rows = []
            for number, cells in enumerate(sheet.iter_rows(), 1):
                values = [cell.value for cell in cells]
                if number == 1:
                    require(values == headers, 'header mismatch')
                    continue
                if not any(value is not None for value in values):
                    continue
                require(len(values) <= len(headers) and
                        not any(cell.data_type in ('f', 'e') for cell in cells),
                        'unexpected field, formula or error')
                values += [None] * (len(headers) - len(values))
                rows.append(dict(zip(headers, values), _source=(name, number)))
            require(rows, 'empty contracted sheet')
            selected[name] = rows
    finally:
        book.close()
    require(before == digest(path.read_bytes()), 'source changed during read')
    return selected, before


class Library:
    """Exact-stage index of pending drafts; no inference from score or graph."""
    def __init__(self, selected, source_hash):
        self.source_hash = source_hash
        catalog = unique(selected[CATALOG], CODE)
        proposals = unique([r for sheet in ACTIVITY_SHEETS for r in selected[sheet]], CODE)
        require(catalog.keys() == proposals.keys(), 'catalog coverage mismatch')
        unique(proposals.values(), 'ID')
        self.index = {}
        reviewed_stages = defaultdict(set)
        for r in selected[REVIEW]:
            code, stage = r[CODE], r['Etapa registrada']
            require(code in proposals and text_value(stage), 'unknown review target or stage')
            a, c = proposals[code], catalog[code]
            require(r['ID atividade'] == a['ID'] == c['ID atividade'] and
                    r['Componente'] == a['Componente'] == c['Componente'],
                    'inconsistent review link')
            require(r['Status'] == 'Pendente' and r['Ativar sugest\u00e3o?'] == 'N\u00e3o'
                    and a['Status'] == ACTIVITY_STATUS, 'unexpected review or activation state')
            require(stage not in reviewed_stages[code], 'duplicate review stage')
            reviewed_stages[code].add(stage)
            self.index[code, stage] = (a, r)
        for code, c in catalog.items():
            a = proposals[code]
            require(stages(c['Etapas do cat\u00e1logo (n\u00e3o aprovadas)']) ==
                    stages(a['Etapas registradas no cat\u00e1logo']) == reviewed_stages[code],
                    'stage coverage mismatch')
            require(all(text_value(a[key]) for key in FIELDS.values()), 'incomplete draft')
        self.catalog = {code: c['Componente'] for code, c in catalog.items()}

    @classmethod
    def open(cls, path):
        return cls(*read_selected(path))

    def counts(self):
        return {'descritores': len(self.catalog), 'intervencoes': len(self.catalog),
                'revisoes': len(self.index), 'rotulos_etapa': len({s for _, s in self.index}),
                'pendentes': len(self.index), 'ativadas': 0,
                'por_componente': dict(Counter(self.catalog.values()))}

    def consult(self, edition, code, component, stage):
        """Teacher-selected descriptor and exact context, with no fallback."""
        require(type(edition) is int and all(text_value(v) for v in (code, component, stage)),
                'invalid consultation context')
        out = {'biblioteca': VERSION, 'edicao': edition, 'descritor': code,
               'componente': component, 'etapa': stage, 'proposta': None,
               'requer_revisao_docente': True, 'aplicar': False, 'ativar': False,
               'inferencia_relacional': False, 'uso': 'consulta_local_restrita'}
        if edition != EDITION:
            out['estado'] = 'edicao_nao_suportada'
        elif code not in self.catalog:
            out['estado'] = 'descritor_nao_localizado'
        elif component != self.catalog[code]:
            out['estado'] = 'componente_divergente'
        elif (code, stage) not in self.index:
            out['estado'] = 'etapa_sem_proposta_registrada'
        else:
            a, r = self.index[code, stage]
            out.update(estado='rascunho_para_revisao_docente',
                       atividade=a['ID'], status_original=r['Status'],
                       proposta={key: a[field] for key, field in FIELDS.items()},
                       proveniencia={'sha256': self.source_hash,
                                     'atividade': list(a['_source']),
                                     'revisao': list(r['_source'])})
        return out
