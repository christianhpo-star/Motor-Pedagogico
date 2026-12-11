# Motor Pedagógico — escopo e arquitetura proposta

## Finalidade
Construir uma base de conhecimento educacional reutilizável e auditável para interpretação formativa de avaliações, recomposição das aprendizagens e planejamento docente. O foco inicial é Minas Gerais (SIMAVE, avaliações diagnósticas e trimestrais, CRMG). Não é uma publicação oficial da SEE/MG nem um sistema de decisão automatizada sobre estudantes.

## Arquitetura em estudo
- GitHub público: fonte versionada de código, esquemas, documentação, dados publicáveis e materiais autorais cuja redistribuição esteja autorizada.
- BigQuery: camada analítica separada para consultas, testes sintéticos e, somente em ambiente institucional autorizado, análise de dados educacionais.
- Drive: documentos de origem, backups e arquivos de acesso restrito, com permissões preservadas.
- Aplicações consumidoras: Conselho de Classe Ágil, DGE-PRA e outros projetos por contratos versionados. Não replicar bases independentes de regras em cada aplicação.
- Banco operacional de cada aplicação permanece separado; tecnologia, permissões, custos e integração serão aprovados antes de implantação.

## Domínios previstos
| Entidade | Chave e responsabilidade |
| --- | --- |
| descritores | código e edição da fonte; preservar descrição original quando redistribuição permitida |
| habilidades_crmg | código, versão curricular, etapa |
| instrumentos | avaliação, edição, modalidade, etapa, componente, caderno |
| itens | identificador estável por edição; posição não é identidade |
| mapa_itens | vínculo item, instrumento, posição e descritor; gabaritos e itens restritos ficam fora da base pública |
| prerequisitos | relação dirigida, contexto, tipo, justificativa, versão e estados independentes de revisão |
| intervencoes | identificador, descritor, etapa, objetivo, mediação, prática, feedback, transferência, rubrica |
| referencias | autoria, ano, título, DOI/URL, desenho, população, limitações e situação de verificação |
| evidencias | vínculo entre referência e proposição específica; apoio direto, indireto, conceitual ou contextual |
| validacoes | escopo, método, resultado, revisão e rastreabilidade |
| modelos_analiticos | regras, parâmetros experimentais, testes, versões e limites |

Contratos, esquemas e formato final de distribuição serão revisados antes da primeira importação. O repositório não é o banco operacional nem deve guardar identificadores pessoais, segredos ou resultados de estudantes.

## Princípios pedagógicos
- Avaliação como instrumento de mediação, não redução do currículo a descritores.
- Respostas isoladas não demonstram domínio nem intenção de chutar. Usar somente encaminhamentos formativos revisáveis, como "acerto a confirmar"; não descontar notas nem rotular.
- Distinguir associação curricular, hipótese pedagógica, apoio empírico e validação local.
- Priorizar pesquisa sobre Minas Gerais, especialmente 2025–2026 e trabalhos de 2023 em diante; usar estudos anteriores quando fundamentais. Não confundir pertinência regional com qualidade metodológica.
- Respeitar estratégias alternativas, acessibilidade, EJA e especificidade disciplinar.
- Preservar autonomia docente e agrupamentos temporários, flexíveis e revisáveis.
- Proibir inferência causal automática a partir de comparações antes/depois.

## Estado jurídico e editorial
Visibilidade pública não equivale a uma licença de redistribuição. A escolha de licença para código e materiais autorais depende de decisão do responsável. Não reproduzir obras, artigos, cadernos de avaliação, gabaritos restritos ou bases de terceiros sem autorização. Preferir referências e links públicos verificados.
