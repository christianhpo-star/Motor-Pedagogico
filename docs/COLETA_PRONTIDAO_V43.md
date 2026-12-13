# Estrutura experimental de coleta e análise — v0.43

## Escopo

Continuidade da PR #1, base d87802fe0815aef3cadeaf04a90e374e08a0cdad. Preparação técnica em fixtures integralmente sintéticas. Nenhum dado real, infraestrutura, autorização institucional, decisão de modelo ou contrato de produção. Mantidos os contratos editoriais existentes e as 415 relações desativadas.

Reabertos os três arquivos internos (plano v0.41, fases A e B v0.40), com os SHA-256 iguais aos registros históricos. Conferidos 27 IDs únicos de tarefa, partição nas nove relações do plano, correspondência das referências das relações entre plano e fase B, 24 IDs de forma, posições consecutivas e cobertura exata dos conjuntos de tarefas por ano (seis formas de 21, 15, 12 e 6 tarefas, total de 324 posições). Flags de aplicação, aprovação e ativação falsas. Não se exportaram enunciados, referências internas ou critérios autorais.

## Proposta de contrato lógico (não aprovado)

Separar catálogo e registros de aplicação de modo que a versão de uma tarefa, a forma e a posição não sejam confundidas com uma nova tarefa.

| Entidade candidata | Chave e responsabilidade |
| --- | --- |
| Tarefa | ID lógico e versão; referência da rubrica, etapa e modalidade em revisão; fonte e estado de autorização. |
| Forma | ID e versão, contexto elegível e sequência versionada. |
| Ocorrência planejada | Forma/versão + posição; vínculo exato com tarefa/versão e, quando pertinente, suporte e recursos. |
| Sessão de aplicação | Identidade interna da sessão; referência pseudonimizada do participante, contexto de escola/turma, forma/versão, momento da avaliação, modalidade e recursos autorizados. |
| Registro de resposta | Sessão + posição; estado de apresentação e resposta, referência da versão da tarefa; evidência bruta apenas quando necessária e autorizada. |
| Codificação | Registro de resposta + versão da rubrica + referência do codificador; preservar julgamentos originais e adjudicação separadamente. |
| Partição analítica | Versão do desenho, unidade de agrupamento, regra e semente de alocação; preservar participantes e grupos entre ajuste e avaliação. |
| Resultado analítico | Contexto, versão do modelo, denominadores, parâmetros, incerteza, limitações, proveniência e estado de revisão. |

Este é um roteiro para discussão e não altera esquemas existentes. O protótipo testa um subconjunto de campos com identificadores inventados, uma versão de forma, rubrica binária fictícia, uma modalidade e duas fases. Não implementa coleta, persistência, dupla codificação, anonimização, autenticação, autorização, regressão ou calibração. Em produção, versão da tarefa e da rubrica devem ser chaves independentes; não presumir equivalência a versão da forma. Os prefixos da fixture não provam anonimização e não são controle de segurança.

## Estados e denominadores

Estados explícitos da fixture: resposta válida, omitida, item não apresentado, inválida, estado desconhecido. Uma linha ausente é contabilizada separadamente como lacuna de registro, sem afirmar que o item foi omitido ou não apresentado.

- Planejadas = válidas + omitidas + não apresentadas + inválidas + desconhecidas + lacunas de registro.
- Apresentadas conhecidas = válidas + omitidas + inválidas, sob a definição da fixture.
- Válidas = corretas + incorretas na rubrica binária fictícia.
- Proporção de acerto entre respostas válidas = corretas / válidas; nula quando o denominador é zero. Não é nota, domínio ou taxa sobre todos os itens.

A semântica de inválido deve ser confirmada pelo responsável no protocolo real. Não imputar erro a omissões ou ausência de registro. Separar omissão de estado desconhecido e investigar seu mecanismo. Preservar versões, modalidades, ano, forma, posição, fase e partição no resumo; não misturar automaticamente contextos. Critérios múltiplos de uma mesma tarefa não são observações independentes. Não divulgar células pequenas reais: política de supressão, risco de reidentificação e acesso ainda precisam de aprovação; este resumo sintético não é uma camada de privacidade.

## Experimento e resultados

tools/synthetic_collection.py: 24 formas fictícias com dimensões do plano v0.41, não cópia de seus enunciados, IDs, atribuições ou contrabalanceamento. Três escolas inteiramente fictícias; um participante fictício por forma em cada escola, duas sessões por participante (linha de base e acompanhamento). Semente 43. Não há efeito de intervenção no gerador nem inferência causal. 72 participantes, 144 sessões, 1944 posições planejadas, 1894 registros presentes. Duas escolas no ajuste e uma no holdout, com todas as sessões da mesma pessoa mantidas na mesma partição; 1296 linhas de resumo contextual. É ensaio da lógica de separação, não amostra adequada para inferência estatística ou validação externa.

| Estado | Posições |
| --- | ---: |
| Corretas entre válidas | 936 |
| Incorretas entre válidas | 499 |
| Omitidas | 198 |
| Não apresentadas | 73 |
| Inválidas | 71 |
| Estado desconhecido explícito | 117 |
| Registro ausente | 50 |
| Total | 1944 |

Em 213 linhas de resumo não há resposta válida; o indicador de acerto retorna nulo. O protótipo rejeita duplicatas, órfãos, incompatibilidade de posição, forma, versão ou etapa, estados inválidos, score indevido e partição vazia. Não gera decisões individuais ou ativa relações. As contagens pequenas são inteiramente fictícias e não demonstram suficiência de amostra ou qualidade pedagógica.

## Testes reais e reprodução

Python 3.13.5, biblioteca padrão, workspace local isolado. Executados:
- python -m unittest discover -s tests -p 'test_synthetic_collection.py' -v — 13/13.
- python -m tools.synthetic_collection — resumo reconciliado, JSON válido.
- Auditoria separada, somente leitura, dos três arquivos internos v0.40/v0.41 conforme escopo acima.

SHA-256:
- tools/synthetic_collection.py: 9b084a5aafd31cc9618797cc218942bf236bad56048992e0578bfb440ff3e948
- tests/test_synthetic_collection.py: d843571d0a06e0a812c23967887efe6dfb09a1f61a67b9e617fd23600b8afbe5
- result.json local: 54da8e57e0a44daeebf7681fbff657fcec15ed0055b68f1f0f21d6d343304164 (596987 bytes, reproduzível, não versionado).
Sem nova execução da suíte histórica, BigQuery, SQL ou uso de dados reais. O módulo novo não modifica os anteriores.

## Auditoria de prontidão e decisões externas

| Condição | Evidência atual | Encaminhamento |
| --- | --- | --- |
| Catálogo piloto, índice e versões | Organizados; v0.34–v0.42 | Preservar; conferir mudanças antes de aplicação. |
| Fluxo de registro e qualidade | Ensaio sintético local concluído | Revisar contrato real, codificação e integração futura. |
| Parecer independente e rubrica | Formulários preparados; nenhum parecer | Autorizar revisores e preservar devolutivas. |
| Originais oficiais | Bloqueio mantido | Obter por meio institucional autorizado; não repetir buscas idênticas. |
| Acessibilidade e pré-teste | Materiais candidatos; não aplicados | Revisar adequação, recursos e compreensão das tarefas. |
| Amostragem e comparabilidade | Protocolo proposto, sem amostra definida | Definir população, desenho, perdas, dependência e precisão; não adotar a fixture como regra. |
| Governança | Não aprovada para coleta | Definir finalidade, base jurídica, condições éticas, minimização, acesso, retenção e descarte; autorização separada. |
| Infraestrutura | Arquitetura em estudo | Aprovar ambiente, localização, permissões e orçamento antes de criar tabelas. |
| Calibração e validação | Experimentos sintéticos; Q não aprovada | Revisar atributos, identificabilidade, incerteza, equidade e avaliação independente. |
| Exportação, licença e integração | Não autorizadas | Decisões próprias; não publicar nem integrar por consequência do teste. |

## Encaminhamento
Concluir decisões de prontidão externas sem criar novo ciclo de triagem. Próximas preparações possíveis: revisão de dupla codificação e concordância em fixtures, simulação de precisão amostral condicionada ao desenho e comparação de alternativas de infraestrutura (sem implantação ou custo). Não confundir as preparações com coleta ou parecer. Qualquer aplicação, mudança de contrato de produção, uso de dados reais, publicação ou criação de recursos exige autorização específica. Cinco de onze marcos originais concluídos (contagem não ponderada); 68 pares no piloto, 347 externos, nenhuma ativação, Q aprovada, aplicação, merge ou alteração de outro projeto.
