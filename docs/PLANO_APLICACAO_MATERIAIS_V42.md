# Planejamento de aplicação e materiais gráficos — v0.41–v0.42

## Escopo e fontes
Continuidade da PR #1 a partir de 51625a586f90a25b52a877d3eba16628378d9f62. Reabertos os quatro arquivos internos v0.39/v0.40 e conferidos SHA-256, as 27 referências neutras, correspondência de texto e etapa com mapa interno e ponteiros v0.39, a partição exata das tarefas em nove relações e os três papéis autorais por relação. Nenhum original de avaliação recuperado, parecer recebido ou aplicação efetuada. Não publicar os enunciados, localizadores, mapas ou materiais internos no Git público.

## v0.41 — planejamento de aplicação
Proposta de 24 ordenações, seis para cada ano, somente segundo as etapas explicitamente propostas no material autoral. A elegibilidade é uma hipótese a revisar, não equivalência entre etapas.

| Ano | Relações elegíveis | Tarefas por forma | Formas |
| --- | ---: | ---: | ---: |
| 6º EF | 7 | 21 | 6 |
| 7º EF | 5 | 15 | 6 |
| 8º EF | 4 | 12 | 6 |
| 9º EF | 2 | 6 | 6 |

Cada forma contém uma ocorrência de cada tarefa elegível; as três tarefas de cada relação são intercaladas com tarefas das demais relações. Para cada relação elegível em cada ano, as seis permutações dos papéis base, alvo e transferência aparecem exatamente uma vez no conjunto de seis formas. Cada tarefa aparece duas vezes em cada rodada ordinal. Rodadas são posições de ordenação, não sessões de aplicação. A rotação não garante equilíbrio de posição absoluta, ausência de pistas entre relações que compartilham habilidades, fadiga equivalente ou independência. A ordem de revisão cega v0.40 continua distinta da ordem de aplicação. O plano não constitui 24 cadernos diagramados nem autorização de uso.

Protocolo proposto:
1. Obter pareceres independentes, revisar operações, acessibilidade, critérios e adequação por ano. Examinar sobreposição de habilidades e possíveis pistas; realizar pré-teste cognitivo autorizado para decidir carga, modalidade e ordem final. Não retirar acomodações para testar comparabilidade.
2. Definir população-alvo, desenho amostral, cobertura, precisão e perdas, sem adotar tamanho universal. Registrar versões e alocação das formas dentro de contexto; preservar a autonomia pedagógica e separar linha de base de mediação e reavaliação.
3. Obter autorização institucional, base jurídica e condições éticas pertinentes, regras de acesso e retenção. Não coletar identificadores desnecessários; não usar Git público para dados pessoais. Distinguir item não apresentado, omissão, resposta inválida, ausência de informação e resposta válida; não recodificar ausência automaticamente como erro.
4. Revisar rubrica, codificar critérios separadamente e planejar dupla codificação de uma amostra com resolução de divergências. Considerar dependência entre observações e agrupamento por participante, turma e escola quando pertinente. Validar fora da amostra sem separar respostas da mesma pessoa entre ajuste e avaliação. Não reunir anos, modalidades ou versões sem evidências de comparabilidade.
5. Analisar cobertura, dificuldade, discriminação, dependência local, incerteza, omissões informativas, estabilidade, equidade, identificabilidade e ajuste. Comparar modelos apenas com atributos Q e hipóteses sustentados, sem inferir intenção de chute ou rotular estudantes. Não automatizar ativação.

Decisões ainda pendentes: aprovação dos pareceres, revisão das versões e das etapas, pré-teste cognitivo, tamanho e desenho amostral, critérios de análise, autorização de coleta, infraestrutura e adoção de modelo. Nenhuma amostra real, data de aplicação ou limiar foi definido.

## v0.42 — materiais matemáticos
Renderizados os três suportes especificados na v0.39: reta numérica com nove marcas equidistantes e somente os três rótulos especificados; figuras geométricas com as coordenadas relativas da especificação e malhas de mesma escala; três painéis de malha 9 x 6 preservando as matrizes originais de preenchimento. Cada suporte tem SVG vetorial e PNG em resolução dobrada. Verificados parsing XML, correspondência de dimensões e matrizes, integridade do ZIP e hashes individuais, com inspeção visual dos renders. Reforçado contraste das linhas da malha; não há dependência de distinção cromática. Coordenadas e dimensões de resposta não foram inseridas nos comandos visuais. Acessibilidade tátil/descritiva e adequação psicométrica permanecem em revisão; não se afirma conformidade ou equivalência de modalidades. Não substituir as minutas históricas.

## Auditoria e armazenamento
Python local: conferência dos quatro hashes v0.39/v0.40; resolução dos ponteiros, preservação de fontes, unicidade, cobertura e ordenação de 24 formas, 324 posições (repetições entre formas, não itens novos), não adjacência de tarefas do mesmo par, distribuição de permutações e rodadas, releitura do JSON e flags falsas. Renderização CairoSVG e inspeção do painel de prévias; arquivo ZIP com seis materiais (três SVG e três PNG) e manifesto, verificado por reabertura e hashes. Nenhum teste novo de código analítico, SQL, BigQuery ou aplicação com estudantes.

Arquivos internos salvos no Drive institucional, tamanho/hash conferidos após envio:
- MG_Plano_Aplicacao_Experimental_v41.json — 51141 bytes; SHA-256 62a18727443116fab8844d87e563bf535adfdce51bc77acfb89928812113cd63.
- MG_Materiais_Graficos_v42.zip — 16322 bytes; SHA-256 76fdb4d07cdc21e54fadb44d92d9596543b1366e08b80db4b1113b6377e9a1bb.
Ambos retornaram shared=false; não houve alteração de permissões. Não redistribuir nem aplicar sem autorização.

## Continuidade
O planejamento geral permanece com cinco de onze marcos originais concluídos, contagem não ponderada. O recorte de 68 relações e as 347 externas permanecem intactos; 415 desativadas, zero Q aprovados, pareceres ou aplicações. Próxima frente preparatória: planejar uma auditoria de prontidão e a proposta de coleta/análise em ambiente autorizado, sem criar recursos ou contratar serviços; não confundir proposta de amostragem com autorização ou calibração real. A recuperação dos cadernos originais, pareceres independentes, decisões de licença, exportação, infraestrutura e integração seguem pendentes. Sem merge, publicação de dados ou alterações nos outros projetos.
