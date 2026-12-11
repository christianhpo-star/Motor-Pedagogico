# Contratos de dados — rascunho para revisão

A base editorial e a camada analítica compartilharão contratos versionados. Estas são chaves lógicas propostas, não um esquema de produção aprovado.

| Entidade | Identidade | Campos essenciais |
| --- | --- | --- |
| descritor | descriptor_id | código, componente, edição, descrição autorizada ou síntese, fonte, natureza, modalidade/etapas |
| habilidade_curricular | skill_id | versão CRMG, código, componente, etapa, referência |
| vinculo_curricular | link_id | descriptor_id, skill_id, etapa, modalidade, natureza |
| ocorrencia_documental | occurrence_id | link_id, fonte, localizador, rótulo de origem, versão |
| instrumento | instrument_id | edição, tipo de avaliação, etapa, modalidade, componente, versão |
| item | item_id | edição, código, descriptor_id; sem conteúdo protegido em projeção pública |
| mapa_item | instrument_id + posição | item_id; posição não equivale ao índice H |
| prerequisito | relation_id | origem, alvo, tipo, contexto, justificativa, revisão pedagógica, evidência empírica, ativação |
| afinidade | par canônico + escopo | associação curricular não dirigida, sem inferência de dependência |
| intervencao | activity_id | descriptor_id, título, materiais, mediação, prática autônoma, feedback, tarefa inédita, rubrica |
| revisao_atividade | activity_id + etapa + modalidade + versão | estado, adequação e acessibilidade, validação, ativação |
| referencia | reference_id | autores, título, ano, DOI/URL, método, população, limites, estado de leitura |
| evidencia | evidence_id | referência, proposição, tipo de apoio, escopo, limite |
| modelo | model_id + versão | consulta, parâmetros, pré-condições, teste, status |

IDs serão estáveis entre versões. Regras de unicidade, normalização e crosswalk histórico serão aprovadas com o responsável. Toda tabela deve distinguir evidência curricular, hipótese e validação. Não usar código de descritor para identificar estudante.

O arquivo [manifest.schema.json](manifest.schema.json) propõe um manifesto mínimo para pacotes públicos ou internos. Não autoriza distribuição.
