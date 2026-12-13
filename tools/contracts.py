"""Cabeçalhos das versões de origem; não inferir colunas."""
FILES = {
    'v02': 'MG_Coerencia_Pedagogica_v02.xlsx',
    'v03': 'MG_Motor_Coerencia_v03.xlsx',
    'v04': 'MG_Motor_Recomposicao_v04.xlsx',
    'v09': 'MG_Biblioteca_Intervencoes_v09.xlsx',
}
ACTIVITIES = ('Português', 'Matemática', 'Natureza', 'Humanas', 'Demais')
# Exact versioned headers for the normalized tables. Unknown columns stop migration.
CONTRACT = {
    ('v02', 'Catálogo ampliado'): 'Código|Componente|Descrição|Etapas|Natureza da descrição|Posições diagnóstica|Fonte',
    ('v02', 'Itens diagnóstica 2026'): 'Ano|Avaliação|Instrumento|Componente|Etapa original|Posição|Código item|Gabarito|Descritor|Descrição oficial|Código CRMG original|Descrição CRMG|Página|Fonte',
    ('v02', 'Vínculo oficial CRMG'): 'Descritor|Componente|Etapa|Código CRMG original|Descrição CRMG original|Página|Fonte',
    ('v02', 'Grafo v0.2'): 'Origem candidata|Descrição origem|Alvo candidato|Descrição alvo|Componente|Tipo|Justificativa|Versão|Status|Ativar alerta?|Fonte origem|Fonte alvo',
    ('v02', 'Afinidades CRMG'): 'Componente|Código CRMG|Descritor A|Descritor B|Evidência|Fonte',
    ('v03', 'Relações'): 'Base|Descrição base|Alvo|Descrição alvo|Componente|Natureza|Cadernos com ambos|Base ≥2|Base e alvo ≥2|Justificativa|Estado|Ativar?|Fonte base|Fonte alvo',
    ('v03', 'Aplicabilidade'): 'Base|Alvo|Componente|Natureza|Caderno|Etapa|Itens base distintos|Itens alvo distintos|Base ≥2?|Base e alvo ≥2?|IDs base e páginas|IDs alvo e páginas|Ativar?|Fonte base|Fonte alvo',
    ('v09', 'Catálogo 2026'): 'Código|Componente|Descrição de referência|Etapas do catálogo (não aprovadas)|Natureza|CRMG (códigos observados)|Relações candidatas de saída|Pares com ≥2 itens em ambas|ID atividade|Situação|Fonte',
    ('v09', 'Revisão por etapa'): 'ID atividade|Código|Componente|Etapa registrada|Prioridade|Status|Adequação curricular|Adequação à faixa etária/modalidade|Acessibilidade e materiais|Responsável autorizado|Data da revisão|Ativar sugestão?',
    ('v09', 'CRMG — vínculos do lote'): 'Descritor|Componente|Etapa|Código CRMG original|Descrição CRMG original|Página|Fonte',
    ('v09', 'Fila de expansão'): 'Código|Componente|Descrição|Etapas|Pares com ≥2 itens em ambas|Relações candidatas de saída|Fonte|Encaminhamento',
    ('v09', 'Referências científicas'): 'ID|Tema|Autores e ano|Título|Publicação|Data da publicação/defesa|Objeto e localização|Desenho e população|Resultado/objeto reportado|Limites|Aplicação proposta (não testada)|Tipo de apoio|Proveniência / estado de leitura|DOI ou URL persistente|Página consultada',
    ('v09', 'Índice científico'): 'Código|Componente|Descrição de referência|Etapas do catálogo|ID atividade v0.9|Cobertura de autoria|Fontes candidatas|Limite e próxima busca|Estado da revisão|Ativação|Fonte descritor',
}
for area in ACTIVITIES:
    CONTRACT['v09', area + ' — atividades'] = 'ID|Código|Componente|Título|Etapas registradas no catálogo|Materiais|Retomada — roteiro|Nova evidência (tarefa diferente)|Critério observável|Adaptação à etapa e modalidade|Duração estimada|Status|CRMG (códigos observados)|Natureza da descrição|Fonte descritor'
for area in ('Natureza', 'Humanas'):
    CONTRACT['v09', 'Evidências — ' + area] = 'ID atividade|Descritor|Componente|Etapa de origem|Estratégia|Fontes candidatas da estratégia|Estudos mineiros contextuais|Decisão didática proposta|Limites de transposição|Nível de apoio|Estado|Limite comum'



def contracts_for(library_version):
    """Select the exact versioned headers without relabeling source provenance."""
    if library_version == 'v09':
        return dict(FILES), dict(CONTRACT)
    if library_version != 'v11':
        raise ValueError('Unsupported library version')
    files = {('v11' if k == 'v09' else k): ('MG_Biblioteca_Intervencoes_v11.xlsx' if k == 'v09' else v) for k, v in FILES.items()}
    contract = {('v11' if v == 'v09' else v, sheet): (headers.replace('ID atividade v0.9', 'ID atividade v0.11') if v == 'v09' and sheet == 'Índice científico' else headers) for (v, sheet), headers in CONTRACT.items()}
    contract['v11', 'Evidências — Demais'] = CONTRACT['v09', 'Evidências — Humanas']
    return files, contract
