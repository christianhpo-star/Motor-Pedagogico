# Revisão de relações — v0.12 (exploratória)

## Escopo e limites
Reabriram-se os arquivos de trabalho v0.2 e v0.3, abas de relações, aplicabilidade, revisão prioritária e itens diagnósticos. Triagem estrutural de 415 relações; revisão autoral preliminar de cinco, sem parecer de especialistas. Somente metadados de itens e vínculos curriculares, não enunciados integrais nem respostas. O relatório interno com códigos, posições, páginas e fontes fica fora deste repositório público. Não há validação local nem mudança no grafo histórico.

## Fila por natureza e cobertura
| Natureza | Sem coocorrência | Coocorre, base sem 2 itens | Base ≥2, alvo sem 2 | Ambos ≥2 | Total |
|---|---:|---:|---:|---:|---:|
| Apoio conceitual/estratégico | 213 | 96 | 32 | 30 | 371 |
| Progressão/ampliação | 12 | 3 | 0 | 0 | 15 |
| Operacional condicionado ao item | 18 | 6 | 2 | 3 | 29 |
| Total | 243 | 105 | 34 | 33 | 415 |

Categorias são mutuamente exclusivas por melhor cobertura encontrada em cadernos disponíveis, não medidas de domínio. Dos 29 operacionais, 5 têm base ≥2 em algum caderno; 3 desses têm ambos ≥2. Os demais 24 aguardam novo desenho de sondagem ou revisão, sem excluir ensino das habilidades. Dos 14 registros prioritários, 7 são conjuntos distintos por etapa e IDs de itens, 4 desses com ambos ≥2. Cadernos reordenados não são replicação independente; nem conjuntos diferentes garantem independência, comparabilidade ou qualidade. A contagem de dois itens é somente critério exploratório, não garantia psicométrica.

## Revisão individual preliminar (temas, sem dados de aplicação)
| Tema | Conjuntos distintos | Ambos ≥2 | Proposta não aprovada |
|---|---:|---:|---|
| Distinguir materiais / classificar misturas | 1 | 1 | Condicionar: se a mistura é informada, classificação por fases pode dispensar identificação prévia. |
| Tese / relação argumentativa | 3 | 2 | Condicionar: tese pode estar dada ou ser inferida. Conferir vínculo curricular aparentemente incompatível na 2ª série EM; não corrigir fonte por inferência. |
| Valor posicional / composição e decomposição | 1 | 1 | Condicionar a tarefas de ordens decimais; diferentes decomposições podem usar cálculo ou agrupamento. |
| Raízes / problemas quadráticos | 1 | 0 | Condicionar; gráficos, verificação de opções e fatoração são alternativas. Item alvo insuficiente. |
| Conservação / balanceamento | 1 | 0 | Propor reclassificação para apoio conceitual; procedimento e compreensão não são equivalentes. |

A divergência curricular é uma suspeita baseada no texto da fonte, não diagnóstico de erro oficial. Na próxima análise, solicitar enunciado completo autorizado, avaliação independente de especialistas e teste com novas tarefas. Manter tipos históricos e decisão proposta separadamente.

## Evidências científicas
Busca dirigida em Consensus e páginas institucionais/periódicos, priorizando MG e 2025–2026. Não é revisão sistemática. Leitura de registros/resumos e trechos disponíveis; não se afirma leitura integral.
- Rodrigues Junior, Januario e Costa (2025), PROEB MG 2015–2023, https://doi.org/10.46551/emd.v9n18a19 — progressão curricular e resultados agregados, sem identificar dependência individual.
- Rocha (2026), CAEd/UFJF, https://doi.org/10.34019/ufjf/di/2026/00232 — estudo de pensamento geométrico e parâmetros de itens; contexto metodológico, não extrapolável para toda a matriz.
- Effatpanah et al. (2026), https://doi.org/10.1111/emip.70016 — 5.336 estudantes de 3º ano no Luxemburgo; itens construídos a partir de atributos, hierarquia e modelos diagnósticos. Exige matriz Q local validada antes de transferência.
- Zhang et al. (2025), https://doi.org/10.3389/fpsyg.2025.1562807 — teste estatístico de hierarquias; proposta metodológica, não prova dos nossos vínculos.
- Herzog e Fritz (2026), https://doi.org/10.1093/chidev/aacag139 — estudo longitudinal de valor posicional, 195 estudantes, trajetórias heterogêneas; não valida descritores mineiros.
- Kirpouiki e Agaliotis (2025), https://doi.org/10.1111/1467-8578.12575 — instrução explícita de compreensão argumentativa em 59 estudantes gregos; apoio à intervenção, não à necessidade de um pré-requisito.
- Hamerská et al. (2024), https://doi.org/10.3390/educsci14060570 — dissociação entre balanceamento e compreensão em licenciandos de Química; contraexemplo indireto à equivalência entre procedimento e conceito, não confirmação local.

## Protocolo experimental
1. Revisar fonte, etapa, modalidade e enunciados autorizados; distinguir operações necessárias, condições fornecidas e caminhos alternativos.
2. Revisão por especialistas e matriz Q por item (atributos requeridos, não apenas um descritor por questão); testar concordância e resolver divergências.
3. Deduplicar versões reordenadas, manter contexto do instrumento e verificar qualidade e comparabilidade. Preservar distinção entre ausência de item e erro de resposta.
4. Coletar somente dados em ambiente autorizado, analisar padrões agregados e incerteza; estratificar por caderno/etapa e, quando apropriado, escola/turma; avaliar confundimento, dependência local, dificuldade e equidade. Não usar correlação como causalidade.
5. Comparar modelos com e sem restrição hierárquica, validar fora da amostra, analisar sensibilidade a especificação da matriz Q e tamanhos de amostra, replicar em novas tarefas. Aplicabilidade não implica ativação.
6. Revisão humana independente. Nenhuma associação, parâmetro de acerto casual ou erro isolado identifica intenção de chutar. Não rotular, mudar notas ou enturmar por desempenho fixo.

## BigQuery — resultados sintéticos
- Consulta de estratificação, 6/6 cenários: positivo +60 p.p.; inverso -60 p.p.; confundimento +36 p.p. agregado vs 0 p.p. média simples dos dois estratos; amostra pequena e ausência de variação retornam evidência insuficiente; dado inválido retorna revisão. Não é estimador causal; a média simples é demonstrativa.
- Consulta de gates, 13/13: autorização, fonte, tipo de relação, enunciado, parecer, dados, cobertura, conjunto adicional, amostra, comparabilidade e replicação. Mesmo o caso elegível só chega a análise descritiva; ativação sempre falsa. Booleanos da fixture são hipotéticos, não validações realizadas.
- Ambas as consultas SELECT-only retornaram 0 bytes faturados. Sem tabela real, infraestrutura criada ou dados pessoais. Limiares 20, 2 e 0,20 apenas para ensaio de lógica. Não são critérios universais. Não há implementação DINA/G-DINA nem calibração empírica nesta versão.
