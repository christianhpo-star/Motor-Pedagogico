# Revisão das sondagens e lote de parecer — v0.39–v0.40

## Escopo
Continuidade da PR #1, a partir de c99035f5c7af7564b30f4c4b3478c819a6031972. A recuperação de cadernos permanece bloqueada; não foi repetida nesta rodada. Revisão qualitativa autoral dos materiais de sondagem existentes, à luz dos contraexemplos sintéticos v0.35–v0.38. Não é revisão bibliográfica nova, validação dos itens oficiais ou parecer independente. Nenhuma mudança de grafo, matriz Q, contrato operacional, autorização de aplicação ou integração.

Reabertas seis fontes internas: v0.14, v0.23, v0.29, v0.31, v0.33 e v0.34; hashes locais reconferidos (v0.14 calculado nesta aquisição, b617f699930b281a7cf47d1ff1aec5308172af246c0d0fe83519a49aceb4ce12, sem reivindicar conferência com hash histórico). As 18 tarefas v0.14 coincidem integralmente com a cópia preservada em v0.23; as nove presentes no piloto e as 40 v0.23 coincidem com as respectivas tarefas v0.29. Resolvidos os ponteiros dos 65 registros v0.34 e reconciliadas as nove tarefas externas ao piloto, sem expansão documental.

## v0.39 — revisão autoral
74 tarefas históricas conferidas individualmente, com observação específica e proposta de encaminhamento. No piloto, 65:
| Encaminhamento preliminar | Tarefas |
| --- | ---: |
| Manter com ressalvas | 39 |
| Contraste condicionado ou parcial | 9 |
| Revisão autoral proposta de enunciado/critério | 10 |
| Contextualização ou fonte pendente | 7 |
| Total | 65 |

Das nove tarefas externas ao piloto, seis mantidas com ressalvas e três classificadas como contrastes condicionados/parciais; nenhuma revisão de versão ou tarefa nova fora do piloto. Categorias são encaminhamentos autorais mutuamente exclusivos, não estados de homologação.

Dez minutas de revisão redigidas como versões alternativas, preservando integralmente as originais. Duas de sistemas lineares (procedimento e autonomia da tarefa); uma de reta numérica (retirar exigência de construir a escala); duas de geometria (fornecer figuras em malha, não confundir plotagem/medidas com a operação solicitada); duas de gênero textual (retirar rótulo que entrega resposta; distinguir gênero e finalidade); uma de ciclo da água (explicitar circulação e reposição); duas de separação/tratamento de água (distinguir escolha do método, função e limites). Três especificações de materiais gráficos estão registradas, não renderizadas nem testadas com estudantes. A adequação do material visual e acessibilidade continua pendente. Não somar as versões alternativas como itens novos, nem substituir automaticamente. Sete tarefas que exigem contextualização (seis de História, uma de Arte) continuam ilustrativas até acesso a fontes autorizadas e revisão especializada. Não equiparar exercício com informação fornecida à operação autônoma. Não contar subcritérios ou textos do mesmo item como respostas independentes.

Redigidas quatro transferências inéditas a partir das ideias v0.23, para as quatro relações prioritárias de Língua Portuguesa que tinham apenas duas propostas. Operações: inferir interlocutor, reconhecer conflito/resolução por pistas, comparar marcas de registro, distinguir afirmação verificável, hipótese e avaliação. Suportes textuais autorais inéditos. Resultado: 78 tarefas lógicas (74 históricas + 4 novas), 69 no piloto e nove externas preservadas. 28/68 relações com tarefas, 40/68 sem; 13 relações com três propostas e 15 com duas. Todos os nove pares prioritários têm três propostas redigidas. Isso não significa três itens por atributo, independência, equivalência, discriminação ou identificabilidade suficiente.

## v0.40 — preparação do primeiro lote de parecer das sondagens
Separação de arquivos e fases, sem coletar ou encaminhar pareceres:
- Fase A: 27 enunciados de nove pares de LP, ordem de revisão embaralhada de forma determinística, referências neutras, etapa proposta e campos nulos de operações, caminhos alternativos, informação fornecida, habilidades concorrentes, pistas, acessibilidade, critérios e justificativa. Não inclui códigos de descritores, agrupamento por relação, critérios autorais ou conclusões anteriores.
- Fase B: nove relações com descrições de base/alvo e referências às três tarefas respectivas, campos nulos para natureza, direção, condições, contraexemplos, cobertura, comparabilidade e justificativa. Sem conclusões autorais ou critérios de resposta previamente redigidos. Consultar somente após preservar devolutiva da fase A.
- Mapa interno: referência neutra, ID original, versão selecionada, fonte e ponteiro v0.39, papel e critério autoral proposto. Manter apartado dos materiais destinados a revisores. Duas minutas de revisão v0.39 selecionadas para discussão; quatro tarefas novas; 21 versões históricas. Seleção não substitui versões anteriores nem autoriza aplicação.

Procedimento de dois revisores distintos permanece proposta v0.30, não homologada. A ordem embaralhada é de revisão, não de aplicação. Separar etapas reduz indução explícita, mas não garante cegamento ou independência na prática. Preservar devolutiva inicial de cada revisor, registrar qualificação, conflitos e divergências; não compartilhar mapa ou parecer alheio previamente. Este lote é de sondagens autorais, não substitui o dossiê de 68 fichas documentais v0.34 nem depende de reproduzir cadernos oficiais.

## Auditoria e armazenamento
Verificações locais por Python: hashes e imutabilidade das seis entradas, correspondência de tarefas históricas, unicidade de 74 IDs, correspondência das 65 tarefas com os ponteiros v0.34, chaves e escopo, dez revisões e quatro novas tarefas sem duplicar IDs/enunciados, nove grupos prioritários com três referências cada, reabertura dos arquivos, flags de aplicação/aprovação/ativação falsas e Q nulo. Checagem estrutural de que a fase A não contém IDs originais, chaves de relação ou critérios autorais; fase B sem critérios autorais; referências da fase B particionam as 27 tarefas exatamente uma vez e os pareceres estão em branco. Nenhum novo teste de código analítico, PDF, SQL ou BigQuery; nenhum parecer humano.

Arquivos internos salvos na pasta institucional anterior, hashes e tamanhos conferidos pelos metadados:
- MG_Revisao_Sondagens_v39.json — 132656 bytes; SHA-256 f0df7a6fa370bf14c687dce7d19f50ba4b48def37fe4f5adc83f63d91c7dceb9.
- MG_Parecer_Sondagens_FaseA_v40.json — 20138 bytes; SHA-256 796d94aaf5670e59da91ed4b4fbb8b675851517130186c288b8944c53d380e6d.
- MG_Parecer_Sondagens_FaseB_v40.json — 8114 bytes; SHA-256 6222214747b53b81cceec627d8d8065caf54717ccee1b4de38f0bb27059c24cd.
- MG_Mapa_Interno_Parecer_Sondagens_v40.json — 19532 bytes; SHA-256 f45d83be8a58357a43ded7d43e5c7ea780c99d454c4967f416cfa26dc90de099.

Os quatro arquivos retornaram shared=false; permissões não alteradas ou integralmente auditadas. Não publicar conteúdo, localizadores restritos ou mapa de critérios no Git público.

## Continuidade
Não redigir dezenas de atividades apenas para preencher as 40 relações sem sondagens. Primeiro obter parecer autorizado sobre o lote prioritário e revisar o desenho dos instrumentos, preservando alternativas, omissão, modalidade e dependência; discutir quais relações realmente requerem novas tarefas. Preparar eventual plano de aplicação e análise em ambiente autorizado, sem limiar universal e sem tratar resposta isolada como intenção de chute. Acesso aos 12 cadernos prioritários (32 páginas e suportes integrais, no conjunto de 16 do piloto) continua bloqueio da autenticação. Não enviar fichas a terceiros sem autorização. A decisão de modelo, calibração real, licença, infraestrutura, exportação e integração continua pendente. Cinco de onze marcos originais concluídos (contagem não ponderada). 415 relações desativadas, 68 no piloto, 347 fora, zero Q aprovados, zero pareceres e tarefas aplicadas. Sem merge, publicação de dados, alteração de permissões ou outros projetos.
