# Concordância, desenho amostral e proposta de infraestrutura — v0.44–v0.46

## Escopo

Continuidade da PR #1, base 3cfb3f7b6264361fdebfd9ac6eed18a8ae371a0d. Reaproveitado o planejamento v0.41–v0.43. Dois módulos locais isolados de simulação e uma proposta de infraestrutura, sem alterar os contratos anteriores, adotar rubrica, importar dados, criar recursos, executar consultas BigQuery ou iniciar aplicação. Nenhuma nova revisão bibliográfica pedagógica ou autenticação dos cadernos.

## v0.44 — concordância de codificação

Seis matrizes de contagens inteiramente fictícias (três níveis ordinais igualmente espaçados por hipótese da fixture, quarto índice reservado à ausência de avaliação). As métricas consideram somente pares completos; ausências de A, B e ambos, marginais, divergências em cada direção e diferença extrema são preservadas separadamente. Kappa não ponderado e ponderado quadraticamente são calculados como 1 menos a razão entre desacordo observado e esperado pelas marginais. Denominador nulo retorna nulo, nunca concordância perfeita por convenção.

| Cenário | Pares completos | Concordância | Kappa simples | Kappa quadrático | Divergência extrema |
| --- | ---: | ---: | ---: | ---: | ---: |
| Equilibrado | 100 | 0,80 | 0,6970 | 0,8333 | 0 |
| Marginais concentradas | 100 | 0,80 | 0,2314 | 0,4478 | 0 |
| Divergências extremas | 100 | 0,80 | 0,6992 | 0,4286 | 0,20 |
| Ausências adicionais | 100 de 125 | 0,80 | 0,6970 | 0,8333 | 0 |
| Categoria única | 100 | 1,00 | nulo | nulo | 0 |
| Nenhum par completo | 0 de 13 | nulo | nulo | nulo | nulo |

Ausências adicionais: dez somente A, dez somente B e cinco ambos. Não interpretar concordância como validade, nem extrapolar pares completos aos não avaliados. Pesos quadráticos são somente ilustração de severidade para categorias ordinais igualmente espaçadas; não são pesos aprovados. Proposta para aplicação: treinar e revisar rubrica, documentar critérios ambíguos, selecionar amostra autorizada para dupla codificação sem exibir o julgamento alheio, registrar os julgamentos originais e a adjudicação separadamente, investigar discordâncias e ausências, considerar incerteza e agrupamento de respostas. Não inferir proficiência individual ou aprovar rubrica por limiar automático. O protótipo não implementa persistência, adjudicação ou parecer humano.

## v0.45 — precisão amostral sintética

Quatro desenhos balanceados (escolas, turmas por escola, pessoas por turma): (6,4,30), (12,2,30), (24,2,15), (24,4,30). Duas estruturas de geração, independente e aninhada, com um único desfecho binário. Probabilidade populacional média de 0,50; no cenário aninhado, desvios independentes de escola de +/-0,15 e de turma de +/-0,10, com respostas independentes condicionalmente aos desvios. Corresponde nessa construção a correlação marginal 0,09 entre pessoas de turmas diferentes da mesma escola e 0,13 dentro da turma. Três mecanismos: completo, omissão aleatória de 20% e omissão informativa (5% quando o resultado é 0, 35% quando é 1). Não representa dados mineiros nem mecanismo verificado.

24 células x 240 sementes (45000–45239) = 5760 simulações utilizáveis e 7257600 posições planejadas somadas entre células. Sementes reutilizadas para comparações entre células, não independência entre todos os ensaios. Estimador: média não ponderada das proporções observadas por escola (desenho balanceado em intenção); comparação descritiva com erro-padrão ingênuo da proporção agrupada e erro-padrão entre escolas, sem intervalos de confiança ou cálculo de poder. Um ensaio com escola sem observações é registrado como inutilizável; a suíte testa explicitamente essa condição, embora nenhuma tenha ocorrido nas células principais.

| Desenho aninhado, sem omissões | n planejado | Média | DP empírico (p.p.) | EP ingênuo médio (p.p.) | EP por escola médio (p.p.) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6 x 4 x 30 | 720 | 0,50590 | 6,970 | 1,845 | 6,457 |
| 12 x 2 x 30 | 720 | 0,50422 | 4,931 | 1,854 | 4,980 |
| 24 x 2 x 15 | 720 | 0,50157 | 3,753 | 1,858 | 3,772 |
| 24 x 4 x 30 | 2880 | 0,50180 | 3,133 | 0,930 | 3,343 |

No desenho 6 x 4 x 30 independente e completo, DP 1,936 p.p. e EP ingênuo 1,862 p.p. No desenho 24 x 4 x 30 aninhado, omissão aleatória: média 0,50189; omissão informativa: média 0,41709 (viés de -8,291 p.p. em relação a 0,50), mesmo com maior n. A redução de dispersão com 24 em vez de seis escolas (mesmo n=720) é cerca de 46,2%. Não generalizar as proporções ou ganhos de precisão, nem adotar n=720 ou 2880 como tamanho recomendado. Os experimentos não estimam parâmetros de item, DIF, identificabilidade, efeitos de intervenção ou necessidade cognitiva. O dimensionamento real depende de população-alvo, estratos, custos, acesso, dispersão, perdas, objetivo inferencial, complexidade do modelo, precisão pretendida e quantidade de escolas independentes reservadas à validação. Revisar o estimando e ponderação quando probabilidades de seleção não forem iguais. Não tratar estudantes de uma escola como replicações independentes.

## Validação local

11/11 testes focais (seis de concordância e cinco de amostragem) aprovados. Comandos em workspace isolado, biblioteca padrão:
- python -m unittest discover -s tests -v (workspace com somente os novos testes)
- python -m tools.synthetic_agreement > agreement.json
- python -m tools.synthetic_sampling > sampling.json

SHA-256 dos três arquivos testados:
- tools/synthetic_agreement.py e935b13fe4a0c204df956cc842140bf2422eef0d270b852ccf507bbfadaa8940
- tools/synthetic_sampling.py 6dd4b3ff79dd61b3497b05c882346f0e650ea8f5ed331b80ca6146531388540a
- tests/test_synthetic_readiness.py e541ecff845172980286a93d6578bda7b78e4f037ee177a942236b65e8a46cc1

Saídas reproduzíveis não versionadas: agreement.json (2517 bytes, SHA-256 d75773de4160981d364454863eb2fa5e1a554e4a2730c8453f2e1c0f3a7505e6); sampling.json (1017049 bytes, SHA-256 f9efcd7302c88d807dd0a0e29acd164a1f94e2a20432656052162be382bc2490). Sem nova execução da suíte histórica, SQL ou BigQuery. Flags de aprovação Q e ativação falsas.

## v0.46 — proposta de infraestrutura para decisão do responsável

Preservar a arquitetura em estudo de docs/PROJECT.md: repositório editorial e de código separado da camada analítica; Drive autorizado para originais; aplicações consumidoras com seus próprios bancos operacionais. Propor trabalho local com Python e arquivos versionados/manifestações de integridade para desenvolvimento sintético; nenhuma dependência ou servidor novo. Não transformar Git em banco de estudantes.

| Alternativa | Uso adequado | Limite e decisão |
| --- | --- | --- |
| Python local, arquivos e processamento em lote | Desenvolvimento, validação de pacote e ensaios fictícios, reprodutibilidade | Sem serviço novo; não substitui controle institucional de acesso ou processamento multiusuário |
| BigQuery sob demanda | Camada analítica de referência e análises em lote, após autorização | Custo de armazenamento, leitura e serviços associados; medir carga antes de aprovar |
| BigQuery por capacidade | Carga recorrente grande e previsível após medições | Compromisso/capacidade e custo ainda não justificáveis neste piloto |
| Banco operacional dos consumidores | Registro transacional, sessão e fluxo próprio de cada aplicação | Não replicar grafo ou critérios de forma divergente; integração continua adiada |

Região candidata southamerica-east1 (São Paulo), não aprovada. Os testes históricos foram na localização US; não mover seus recursos nem assumir que US e São Paulo são intercambiáveis. A localização de um dataset não pode ser alterada diretamente após criação; manter consultas e conjuntos de dados compatíveis com a região aprovada. Não afirmar conformidade jurídica por escolha regional.

Proposta de segregação lógica (nomes são ilustrativos, não datasets criados):
- referência editorial: projeção autorizada e versionada, sem dados pessoais ou enunciados protegidos;
- experimentos sintéticos: fixtures e resultados de desenvolvimento, sem dados reais;
- pesquisa restrita: somente após autorização, fontes e registros mínimos sob acesso institucional, identidades e chaves de reidentificação apartadas; não presumir anonimato de pseudônimos;
- saídas agregadas revisadas: acesso mediado por consultas aprovadas e política de células pequenas, revisão de reidentificação e finalidade. Não expor registros brutos a consumidores.

Separar projetos/ambientes quando as fronteiras de acesso e governança exigirem. Definir identidades de serviço e privilégios mínimos, acesso por função e instituição, trilha de auditoria, revisão de permissões, backup, restauração, retenção e descarte. Views autorizadas, políticas de linha/coluna e tabelas separadas são alternativas de controle, não garantia isolada de privacidade. Restringir consultas a templates aprovados, parâmetros e fontes autorizadas; sem SQL arbitrário vindo dos consumidores ou de IA. Testar tentativa de acesso negado e revogação no ambiente aprovado antes de disponibilizar. Revisar mecanismos de supressão, diferenciação e risco de células pequenas. Não criar recursos ou configurar permissões neste lote.

Custos: preferir avaliar sob demanda antes de reservas. Usar estimativa/dry run com as ressalvas documentadas para políticas de linha, máximo de bytes faturados por consulta, quotas diárias apropriadas, projeção de colunas e filtros de partição quando aplicáveis, acompanhar bytes e custos efetivos e alertas orçamentários. Alertas não são limite automático de gasto; avaliar controles efetivos e disponibilidade de eventual spend cap separadamente. A página de preços consultada lista franquias mensais gerais de 10 GiB de armazenamento e 1 TiB de consultas; não assumir saldo disponível, preço de região, conta, moeda, tributos ou custo zero. Levantar estimativas de carga e tarifas regionais antes de aprovar orçamento. Nenhum orçamento, compromisso ou tabela contratado/criado.

Documentação oficial consultada em 11/12/2026:
- https://docs.cloud.google.com/bigquery/docs/locations?hl=en
- https://docs.cloud.google.com/bigquery/docs/datasets
- https://docs.cloud.google.com/bigquery/docs/best-practices-costs
- https://cloud.google.com/bigquery/pricing
- https://docs.cloud.google.com/bigquery/docs/authorized-views
- https://docs.cloud.google.com/bigquery/docs/row-level-security-intro
- https://docs.cloud.google.com/bigquery/docs/column-level-security-intro
- https://docs.cloud.google.com/billing/docs/how-to/budgets
- https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps

## Decisões a formalizar antes de qualquer execução real

1. Titularidade da conta/projeto, responsável institucional, região e condições de acesso/transferência; finalidade, base jurídica, autorizações e condições éticas pertinentes.
2. Campos redistribuíveis, licença, revisão de direitos e lista positiva de exportação, sem itens restritos.
3. Contrato real, rubricas, desenho de amostragem e revisão independente, autenticidade dos cadernos e adequação das tarefas.
4. Separação de ambientes, política de acesso, retenção, descarte e recuperação; orçamento mensal e limites técnicos de consulta aprovados.
5. Somente depois de autorização específica, preparar ambiente de referência sintética, medir custos, executar testes de permissões, reconciliar pacote e discutir calibração real. A eventual aprovação de infraestrutura não autoriza dados reais, publicação, integração ou ativação.

Mantidos cinco de onze marcos originais concluídos (contagem não ponderada). A proposta v0.46 prepara decisão, não conclui o marco de aprovação da arquitetura. 415 relações desativadas, 68 no piloto, 347 externas, zero Q aprovados, pareceres ou aplicações. Cadernos continuam indisponíveis; nenhuma nova busca repetitiva. Sem merge, publicação de dados, recursos faturáveis ou alterações nos demais projetos. Próximo ponto decisivo: formalizar decisões de licença/infraestrutura e obter revisão independente/originais; evitar simulações redundantes sem uma pergunta nova.
