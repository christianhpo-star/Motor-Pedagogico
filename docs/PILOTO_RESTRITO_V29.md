# Piloto documental restrito — v0.29

## Decisão de escopo
Responsável pelo projeto, 10/12/2026: restringir provisoriamente a validação documental aos 16 cadernos já examinados. A expansão de 50 cadernos proposta na v0.28 fica adiada. Preservar integralmente a base de 526 descritores, 526 intervenções, 415 relações preliminares, 132 cadernos catalogados e 1591 itens. Não alterar os demais projetos. Esta decisão não autoriza publicação de dados, licença, acesso, custos, coleta de respostas, merge, aprovação psicométrica ou aplicação real.

## Dossiê e triagem
Reabertos e conferidos por SHA-256 os arquivos internos v0.13, v0.27 e v0.28. Reconciliadas 420 ocorrências de 400 itens e 415 pares. No mesmo componente declarado e no mesmo caderno da amostra há 68 pares em 90 contextos, envolvendo 175 IDs/180 ocorrências. Os outros 347 ficam fora do piloto documental, preservados como hipóteses e com suas revisões anteriores. Nenhum novo exame de PDF nesta rodada.

| Estado prioritário por relação | Quantidade |
|---|---:|
| Ao menos um par sem pendência registrada em grupos de suporte distintos | 9 |
| Ao menos um par sem pendência registrada, suporte não identificado | 22 |
| Suporte compartilhado, sem alternativa anterior | 1 |
| Nenhum par sem pendência de item | 35 |
| Conferência de possível sobreposição da relação | 1 |
| Total | 68 |

Os estados são mutuamente exclusivos por melhor contexto, com alerta de relação prevalecendo. As 149 combinações de posições são 32 em grupos distintos, 30 com suporte desconhecido, duas com suporte compartilhado e 85 com pendências. Não representam respostas nem observações independentes. Sete relações possuem pelo menos dois IDs por lado em algum caderno; quatro conservam dois por lado após exclusões por pendência. Não usar isso como limiar psicométrico. Os nove pares prioritários são de Língua Portuguesa, pois os grupos locais de suporte foram registrados principalmente nos cadernos de Linguagens; isso não representa diferença de validade disciplinar. Grupos distintos registrados não confirmam independência. Os 10 alertas catalogados, campos de pendência, sinalizadores antigos relevantes e estados de leitura são insumos, não auditoria exaustiva de conteúdo. O alerta histórico relativo ao Ensino Médio permanece fora do escopo do piloto; não transferi-lo automaticamente ao 9º EF. A relação sobreposta fica retida para conferência.

Dos 26 blocos autorais históricos, 23 (49 tarefas de 58) vinculam-se a pares do piloto; três blocos/nove tarefas ficam fora. Vínculo com o piloto não comprova adequação de etapa, particularmente tarefas originalmente propostas para EJA ou EM. Quatro das nove relações prioritárias possuem blocos redigidos v0.23. Os pareceres independentes ficam em branco. Manter as 103 páginas mínimas e suportes associados na fila dos 121 itens/130 ocorrências parciais.

## Implementação
tools/pilot_review.py: função local sobre registros normalizados, seleciona somente cadernos permitidos, cruza descritor e componente, distingue etapa/identidade, grupos conhecidos, suporte compartilhado/desconhecido e pendências. Campos de aprovação/ativação sempre falsos; Q sempre nulo. Não é mecanismo de segurança, autorização ou validação psicométrica: o chamador é responsável pela normalização e por fornecer exclusivamente metadados, sem campos restritos, respostas ou dados de estudantes. IDs de caderno devem distinguir edição e versão; grupos e alertas dependem da qualidade das anotações. O estado da relação prevalece sobre a lista de combinações; não utilizar combinações de uma relação com alerta como fundamento positivo. O módulo não escreve arquivos, não importa respostas, não usa rede e não publica dados.

tests/test_pilot_review.py: 11/11 testes unittest locais executados, com fixtures sintéticas e subcasos para pendências, divergências de contexto, suporte compartilhado, grupos desconhecidos, alternativa não bloqueada e duplicação. Sem nova consulta BigQuery, 158/158 cenários históricos não reexecutados. O dossiê interno MG_Piloto_Restrito_Validacao_v29.json (820398 bytes; SHA-256 84e33fc75cfbc52520b9749a235396342a7a7e7e95161859c820e7cd82a6ce3e) foi salvo no Drive institucional e conferido por metadados. Permissões não auditadas ou alteradas. Mantê-lo fora do Git público.

## Continuidade
Priorizar pareceres independentes dos nove pares, verificar identidade de suportes dos 22 e tratar pendências nos demais dentro da amostra. Não repetir buscas de originais ou capturas falhas indiscriminadamente. Autenticação dos originais, revisão independente, direitos e calibração continuam pendentes. Não simular pareceres ou atribuir validade empírica a evidência documental. Planejar eventual piloto exclusivamente formativo após revisão e autorização. Sem novos dados de estudantes, nenhuma ativação, publicação, merge ou recurso permanente.
