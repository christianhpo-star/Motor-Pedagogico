# Situação — 2026-12-10

## Inicialização e retomada
O responsável criou o repositório público Motor-Pedagogico. A retomada conferiu a revisão main 95caaac5cb2cef6eaf5ae4cdf15e567826e489ac, com AGENTS.md, docs/PROJECT.md e docs/AI_WORKFLOW.md já existentes. O presente lote completa a documentação, política de exclusão e proposta de contrato de migração; não importa dados reais, não publica uma versão da biblioteca e não cria infraestrutura BigQuery.

## Auditoria local dos arquivos de origem
Leitura integral das abas relevantes dos arquivos de trabalho v0.2, v0.3, v0.4 e v0.9, em modo somente leitura. Os arquivos permanecem preservados.

| Conjunto | Registros | Verificação |
| --- | ---: | --- |
| Catálogo v0.2 / v0.9 | 526 | 526 códigos distintos; conjuntos idênticos |
| Biblioteca v0.9 | 475 | IDs e descritores distintos; todos pertencem ao catálogo; nenhuma proposta ativada |
| Fila de expansão | 51 | Complemento exato do catálogo (Arte 22, Educação Física 13, Inglês 16) |
| Revisão por etapa | 1822 | Nenhuma referência órfã ou divergência de código; todas desabilitadas |
| Referências | 44 | IDs distintos; campo DOI/URL preenchido; não implica verificação bibliográfica integral |
| Grafo v0.2 / v0.3 | 415 | Pares distintos, mesmos pares entre versões; sem órfãos; ordenação topológica completa de 526 nós; 0 alertas ativos |
| Instrumentos | 132 | 3484 posições únicas instrumento/posição; 1591 códigos de item; nenhum descritor órfão |
| CRMG v0.2 | 1441 | 1404 chaves lógicas distintas (descritor, componente, etapa de origem, código CRMG); 37 ocorrências adicionais |
| CRMG v0.9 (subconjunto da biblioteca) | 1272 | 1235 chaves lógicas distintas; todas presentes na v0.2; preservar as ocorrências |
| Aplicabilidade v0.3 | 702 | Contagem de linhas |
| Afinidades CRMG v0.2 | 242 | Contagem de linhas |

O resultado confirma integridade estrutural nos critérios explicitados. Não comprova validade psicométrica, direitos de redistribuição, adequação didática nem efetividade em sala. Testes anteriores são sintéticos e não foram reexecutados nesta etapa.

## Próximos marcos
- [x] Confirmar repositório, visibilidade e retomada.
- [x] Reconciliar contagens, códigos, relações e referências dos arquivos de origem.
- [x] Registrar proposta de migração com segregação de dados públicos e restritos.
- [ ] Aprovar licença, escopo de publicação e campos redistribuíveis.
- [x] Implementar exportador determinístico local e validação com dados fictícios (v0.10, proposta em revisão).
- [ ] Exportar projeção autorizada, com manifesto, hashes e reconciliação.
- [x] Completar 51 propostas (Arte, Educação Física, Inglês), priorizando estudos recentes sobre Minas (v0.11; elaboração, não validação).
- [ ] Revisar referências e as 415 relações candidatas.
- [ ] Aprovar arquitetura, região, permissões e orçamento do BigQuery antes de criar tabelas.
- [ ] Calibrar modelos em ambiente autorizado.
- [ ] Integrar sistemas consumidores mediante contratos e autorização.

O registro de desenvolvimento é público. Nomes de estudantes, gabaritos de aplicação, documentos restritos, planilhas brutas, dados identificáveis, credenciais e identificadores de acesso não devem ser commitados.

## Continuidade v0.10 — adaptador local (em revisão)

Foram implementados os módulos de contratos, leitura somente leitura, normalização, pacote interno determinístico e CLI. Auditoria local nas quatro planilhas de trabalho, sem exportação real: 15.360 linhas não vazias preserváveis, 526 descritores, 475 intervenções, 51 pendências, 415 relações, 242 afinidades, 702 registros de aplicabilidade, 132 instrumentos, 1.591 itens, 3.484 posições, 1.404 vínculos curriculares lógicos e 1.441 ocorrências oficiais, 1.272 ocorrências da biblioteca, 44 referências, 3.413 vínculos científicos candidatos, 1.822 revisões por etapa. Os cadernos multidisciplinares e as divergências de componente em Ciências da Natureza são preservados explicitamente. Quinze testes locais com fixtures sintéticas passaram (Python 3.13.5, openpyxl 3.1.5), inclusive repetibilidade do manifesto, ocorrências e aplicabilidade, bloqueio de ativação, lacunas, duplicatas, referências órfãs e exportação pública indisponível. O código não contém dados reais. Sem merge, CI, release, tabelas BigQuery ou publicação de pacote. A licença e a revisão de direitos permanecem pendentes; os vínculos são hipóteses, não evidência validada. Próximo marco: concluir as 51 propostas e revisar a projeção redistribuível e os contratos, antes de criar infraestrutura ou exportar dados reais.

## Continuidade v0.11 — biblioteca completa em elaboração e compatibilidade do conversor

As 51 propostas restantes foram elaboradas em nova versão de trabalho, mantendo integralmente os 475 IDs e conteúdos anteriores. Arte 24/24, Educação Física 16/16, Inglês 19/19; catálogo total 526/526; 55 referências (11 novas, nove de 2025–2026, seis com objeto mineiro confirmado), 1.990 registros para revisão por etapa, 1.441 ocorrências curriculares oficiais e 3.670 vínculos científicos candidatos. Zero atividades e relações ativadas. Bibliografia selecionada mediante busca dirigida em repositórios e Consensus; não revisão sistemática formal nem leitura integral de todos os estudos. A dissertação sobre Inglês/SIMAVE 2022–2024 (Silva, 2026, DOI 10.34019/ufjf/di/2026/00326) foi reaproveitada; estudos recentes de estratégias em inglês L2 e cooperação em EF são apoio indireto, não comprovação de eficácia de atividades ou pré-requisitos. Regras R24–R26 preservam especificidade disciplinar, acessibilidade, segurança e leitura situada.

O adaptador aceita explicitamente --library-version v11, mantendo v09 como padrão compatível. Cabeçalhos e proveniência são versionados; a aba de evidências das demais áreas é requerida e a fila vazia mantém cabeçalho CSV. Auditorias somente leitura: v11 com 15.787 linhas não vazias, v09 com 15.360; 20/20 testes sintéticos locais aprovados, incluindo cinco novos cenários de v11. Nenhuma planilha, dado ou gabarito real incluído no Git. Não houve exportação de pacote real, CI, merge ou criação de recursos BigQuery. Conferência visual integral e aprovação de direitos/licença ainda pendentes.

Próximo marco: revisão científica das 415 relações candidatas (priorizar as cinco relações operacionais e verificar estudos mineiros recentes, especificidade dos itens e caminhos alternativos); separar apoio curricular, teórico e psicométrico; preparar proposta de projeção pública e critérios de aprovação. Não ativar relações sem revisão pedagógica e sustentação empírica.

## Continuidade v0.12 — triagem e revisão preliminar

Triagem das 415 relações por natureza e melhor cobertura: 243 sem coocorrência, 105 com coocorrência sem dois itens de base, 34 com base ≥2 mas alvo insuficiente, 33 com ambos ≥2. Dos 29 operacionais, cinco foram examinados individualmente por metadados (14 registros de caderno, sete conjuntos distintos por etapa, quatro com ambos ≥2). Cadernos reordenados não são replicações independentes. Uma aparente divergência curricular em leitura argumentativa na 2ª série EM ficou pendente de conferência; proposta de reclassificação de conservação/balanceamento para apoio conceitual, sem alteração histórica. As 415 relações permanecem desativadas. A revisão é autoral, não parecer docente; sem enunciados integrais nem dados empíricos locais. Relatório interno MG_Revisao_Relacoes_v12.json separado do Git público.

Documentação: docs/REVISAO_RELACOES_V12.md; consultas sintéticas: sql/v12_associacao_sintetica.sql e sql/v12_gates_sinteticos.sql. BigQuery: 6/6 + 13/13 testes aprovados, zero bytes faturados em ambas; nenhum recurso permanente criado. Prioridade seguinte: ampliar a revisão individual para as 24 relações operacionais restantes e desenhar a matriz Q por item após acesso autorizado aos enunciados; obter pareceres, critérios de calibração e aprovação de escopo antes de analisar resultados reais. Sem merge ou publicação de dados.

## Continuidade v0.13 — revisão operacional e preparação da matriz Q

29/29 relações originalmente operacionais revisadas preliminarmente, 24 novas e cinco preservadas. Propostas: 26 condicionadas à tarefa e três reclassificações para apoio conceitual; não alterar o grafo original. Das 24 novas, 18 sem coocorrência e seis com cobertura insuficiente, total de 18 registros de caderno e nove conjuntos distintos por etapa/IDs de itens, nenhum com ambos ≥2. Todas as 415 relações desativadas; 386 apoios/progressões aguardam revisão individual. Fila Q com 1591 itens e 3484 ocorrências preservadas; atributos nulos, 0 atribuições aprovadas. Relatório interno MG_Revisao_Operacional_MatrizQ_v13.json (fora do Git), 14 referências no registro de investigação (sete novas). A bibliografia recente inclui estudo mineiro de sistemas lineares e artigo de novembro de 2026 sobre completude da matriz Q. Sem enunciados completos ou respostas reais.

BigQuery: 15/15 testes sintéticos de gates Q, 0 bytes faturados, job job_qXDAmyDeBfXmtsxlUNgLi6Qte1YV; 34/34 cenários de v0.12 e v0.13 somados, não testes de validade empírica. Documentação docs/MATRIZ_Q_V13.md, SQL sql/v13_q_gates_sinteticos.sql e esquema preliminar schemas/q-review.schema.json (não validado como contrato integral; unicidade, autorização, concordância e independência dependem de controles adicionais). Próximo marco: localizar enunciados autorizados e organizar blocos pequenos de atributos e revisão especializada; elaborar novas sondagens para pares sem cobertura. Sem merge, publicação de dados ou recursos permanentes.

## Continuidade v0.14 — piloto de enunciados e novas sondagens

Portal oficial e painel de download localizados; conteúdo do painel não confirmado. Índice externo oferece 16 cadernos de 6º–9º EF; 14 PDFs acessíveis, dois falharam. Cobertura potencial dos metadados: 400 itens/420 ocorrências nos 16; 350/366 nos 14. Análise preliminar de 14 enunciados em quatro cadernos, 14 códigos/posições coincidentes, 12 inspeções visuais e dois textos com imagem pendente. Não autenticados integralmente; contextos de outras etapas não substituem os cinco pares prioritários originais. Seis blocos e 18 sondagens autorais preparadas, sem aprovação. Registro interno MG_Piloto_Enunciados_Sondagens_v14.json fora do Git. Dois estudos de 2026 localizados via Consensus, incluindo um preprint, e referências mineiras anteriores reutilizadas. BigQuery: 12/12 novos cenários de proveniência sintética, 0 bytes faturados; 46/46 cenários acumulados desde v0.12. Arquivos docs/PILOTO_ENUNCIADOS_V14.md e sql/v14_proveniencia_sintetica.sql. Próximo marco: conferir cadernos oficiais originais, expandir revisão dos itens acessíveis e organizar pareceres de especialistas. 0 atributos aprovados, 415 relações desativadas, sem merge ou recursos permanentes.

## Continuidade v0.15 — revisão dos itens operacionais acessíveis

Reabertos os dois PDFs que haviam falhado na v0.14; 16/16 cadernos com acesso registrado entre rodadas, sem nova inspeção integral. Cobertura potencial: 400 itens/420 ocorrências. Novas revisões: 31 ocorrências, 29 itens distintos (23 visuais, quatro textuais, dois parciais). Total 43 itens/45 ocorrências, correspondência de código/posição em 45/45; fila dos descritores ligados às 29 relações operacionais esgotada na amostra, não na rede. Uma possível ambiguidade em problema fracionário deve ser conferida com original e especialista; nenhum gabarito alterado. Restam 357 itens da amostra; busca pelos cadernos prioritários de EM, anos iniciais e EJA sem confirmação dos enunciados. Registro interno MG_Expansao_Enunciados_v15.json fora do Git. Duas referências sobre complexidade linguística e matemática localizadas via Consensus e conferidas nos periódicos. BigQuery: 9/9 cenários sintéticos, 0 bytes faturados, acumulado 55/55 desde v0.12. Documentação docs/EXPANSAO_ENUNCIADOS_V15.md, SQL sql/v15_integridade_itens_sinteticos.sql. Próximo marco: ampliar revisão dos 357 itens por componente e priorizar relações de apoio/progressão, obter fontes oficiais e pareceres especializados. Zero atributos Q aprovados, 415 relações desativadas, sem merge ou recursos permanentes.

## Continuidade v0.16 — revisão de leitura e suportes

50 novos itens distintos de dois cadernos de linguagens (44 LP/6 LI), sem sobreposição; 8 visuais, 29 textuais, 13 parciais; 50/50 códigos/posições coincidentes com os metadados. Total 93 itens/95 ocorrências examinados, inclusive parciais; 307 itens da amostra de 400 ainda sem exame. Identificados 32 grupos de suporte locais, 13 com múltiplos itens (31 questões); 12 relações não operacionais coocorrentes em 18 contextos, oito com ao menos um par em suportes distintos e sem leitura parcial. Triagem descritiva, não independência ou validade comprovadas. Uma nova suspeita de ambiguidade em alternativas demanda revisão oficial/especializada. Registro interno MG_Revisao_Leitura_Suportes_v16.json salvo no Drive institucional; preservados histórico e 18 sondagens autorais. Duas referências de 2026, uma sobre SIMAVE/planejamento de LP em escola mineira e outra sobre dependência local em modelos diagnósticos. BigQuery: 9/9 novos cenários sintéticos, 0 bytes faturados; 64/64 acumulados desde v0.12. Documentação docs/REVISAO_LEITURA_SUPORTES_V16.md e SQL sql/v16_suportes_sinteticos.sql. Próximo marco: 8º/9º EF linguagens, deduplicar itens e verificar reutilização de suportes, resolver leituras parciais e continuar obtenção dos originais. 415 relações desativadas, nenhum atributo Q aprovado, sem dados reais, merge ou recursos permanentes.

## Continuidade v0.17 — Linguagens e reutilização entre etapas

56 posições dos cadernos de Linguagens do 8º/9º EF conferidas; 45 novos itens (33 LP/12 LI; 39 textuais, seis parciais), oito novas ocorrências de itens já vistos e três reconferências separadas. Total 138 itens/148 ocorrências distintas; restam 262 da amostra. 41 grupos locais de suporte, 13 múltiplos; três códigos de suporte e quatro códigos de item comuns ao 7º/8º/9º EF (12 ocorrências, sem identidade visual ou equivalência de escala confirmadas). 14 relações não operacionais coocorrentes em 17 contextos; 11 com par em suportes distintos sem leitura parcial. Capturas de páginas falharam; sem nova inspeção visual. Registro interno MG_Revisao_Linguagens_Reuso_v17.json confirmado no Drive (212406 bytes). Três referências novas, incluindo Borges (UFJF/CAEd, julho de 2026) e estudos de escalonamento vertical. BigQuery 11/11 novos cenários, zero bytes faturados, acumulado 75/75 desde v0.12. Arquivos docs/REVISAO_LINGUAGENS_REUSO_V17.md e sql/v17_comparabilidade_sintetica.sql. Próximo marco: cadernos de Matemática da amostra, pendências visuais e obtenção dos originais. 415 relações desativadas, 0 atributos Q aprovados; sem dados reais, merge ou criação de infraestrutura.

## Continuidade v0.18 — Matemática e representações

38 novos itens/ocorrências de Matemática, 13/12/13 do 6º/7º/9º EF, 21 visuais, oito textuais, nove parciais. 38/38 códigos/posições conferidos, sem sobreposição. 66/66 posições de Matemática dos três cadernos com registro, inclusive parciais; total 176 itens/186 ocorrências; restam 224 da amostra. M0801 não abriu em duas tentativas; oito itens de Matemática e 18 de Arte continuam na fila. Cinco relações não operacionais coocorrentes, seis descritores com contrastes de tarefa, sem validação. Registro de representação e integridade da notação separado da operação; não inferir figura ou fração por extração incompleta. Arquivo MG_Revisao_Matematica_Representacoes_v18.json salvo e conferido por metadados no Drive institucional (261735 bytes); permissões não auditadas. Duas referências mineiras CAEd/UFJF de 2025, resumos indexados. BigQuery 9/9 novos cenários de perfis por tipo de tarefa, zero bytes faturados; 84/84 acumulados desde v0.12, sem inferência de domínio/causa. Documentação docs/REVISAO_MATEMATICA_V18.md e SQL sql/v18_perfis_tarefa_sinteticos.sql. Próximo marco: Arte, Matemática 8º se disponível, Ciências e Humanas, pareceres e originais. 415 relações desativadas, zero atributos Q aprovados; sem merge ou recursos permanentes.
