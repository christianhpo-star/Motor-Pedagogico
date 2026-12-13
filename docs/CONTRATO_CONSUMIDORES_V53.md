# Contrato candidato de consulta entre produtos — v0.53

## Escopo
Continuidade da v0.52, commit 06c8c3d719c74ace8908b150ff546bc51852df78. Responsável autorizou prosseguir com a preparação dos contratos para DGE-PRA e Conselho Ágil. Mantida a consulta local. Este lote não integra os consumidores, não amplia acesso e não aprova arquitetura, autenticação, permissões ou infraestrutura definitiva. Não usar o token loopback como credencial institucional. Não publicar documentos restritos ou registros pessoais.

Conferidas as instruções e documentação de arquitetura dos dois consumidores, bem como os pontos de edição de ações e deliberação, somente para planejamento. Ambos utilizam Apps Script e regras próprias de autorização e armazenamento. Preservar a autoria, escopo e registros operacionais do respectivo produto; nenhuma alteração foi realizada nos repositórios consumidores. Não reproduzir conteúdo ou identificadores internos de outro produto no Git público.

## Contrato lógico proposto
Identidade da tarefa: edição + componente + etapa original + descritor. Identidade da versão: contrato + biblioteca + revisão imutável da biblioteca. Não confundir revisão da biblioteca com edição da avaliação; não assumir equivalência entre anos, EJA e rótulos distintos. Exemplo inteiramente fictício, contrato 1.0-candidate, biblioteca v11, revisão SYN-v11-r1. Os rótulos SYN do ensaio não são uma proposta de vocabulário curricular real. A identidade da revisão real deverá ser vinculada a uma fonte validada e imutável, sem expor localizadores ou hashes de origem privados.

Operação catálogo:
```json
{"contrato":"1.0-candidate","edicao":2026,"componente":"SYN-LP","etapa":"SYN-6","pagina":1,"revisao_biblioteca":null}
```
A primeira consulta retorna revisão, contexto exato, total, página, quantidade por página e somente descritor, título e estado de cada resultado. Página fixa de 25 no ensaio, ordenação estável por descritor. A primeira página pode solicitar a revisão atual com null; páginas subsequentes exigem revisão retornada. Revisão divergente exige nova consulta explícita; não misturar páginas de versões diferentes.

Operação detalhe:
```json
{"contrato":"1.0-candidate","edicao":2026,"componente":"SYN-LP","etapa":"SYN-6","descritor":"SYN-D00","revisao_biblioteca":"SYN-v11-r1"}
```
Retorno contextual versionado, com descritor e estado rascunho_para_revisao_docente; proposta de sete campos: titulo, materiais, retomada, nova_evidencia, criterio_observavel, adaptacao, duracao_estimada. A versão e a escolha explícita acompanham o rascunho ao consumidor. Não assumir permissão de transferência desses campos reais; a futura projeção interna depende de finalidade, origem e acesso autorizados. Todas as respostas têm requer_revisao_docente=true e aplicar=false, ativar=false, inferencia_relacional=false. Não retornar fonte bruta, localizadores, linhas de planilha, gabarito, identidade de estudante, credenciais, dados de escola ou indicadores privados.

Sem operação de escrita, sem busca livre transmitida, sem identificação de aluno, notas, frequência, turma, texto de deliberação ou ajuste docente no corpo. Rejeitar campos inesperados e tipos incompatíveis. Seleção/filtro de catálogo por contexto, pesquisa de texto local no consumidor se necessária; eventual busca remota deve ter revisão própria. O ensaio não recebe corpo HTTP, não constitui contrato de transporte ou esquema final homologado.

## Estados e experiência
| Estado | Resposta proposta para consumidor |
| --- | --- |
| consulta / rascunho_para_revisao_docente | Exibir conteúdo versionado; oferecer revisão e uso opcional no formulário já existente. |
| sem_resultados / sem_proposta | Informar ausência no contexto; preservar ação manual, sem fallback automático. |
| versao_alterada / contrato_incompativel | Solicitar atualização explícita; preservar texto digitado, sem substituir proposta ou misturar versões. |
| edicao_nao_suportada / consulta_invalida | Conferir contexto, sem inventar equivalência. |
| sessao_expirada / acesso_negado | Remover conteúdo remoto não autorizado, sem abrir acesso ou repetir consulta automaticamente; encaminhar para autenticação e conferência de vínculo no sistema responsável. |
| falha_temporaria | Informar indisponibilidade, não ausência de habilidade. Nova tentativa explícita de leitura; preservar ação local e registrar falha sem conteúdo sensível. |

Motion funcional permanece diretriz: estado de carregamento/erro ligado à operação real, cancelamento ou descarte de resposta obsoleta, foco e retorno ao registro, destaque de escolha confirmada (não aplicação), alternativa de movimento reduzido. Em mudança de contexto não mostrar proposta anterior como se fosse atual. Uma consulta não conclui etapa, salva ação ou comprova aprendizagem. Esta rodada é exclusivamente de contrato lógico; não houve implementação visual nova nem QA de navegador.

## Consumo futuro (proposta, não integrado)
DGE-PRA: manter a seleção de habilidade dentro do planejamento/edição de ação de recomposição, sem criar módulo paralelo ou alterar os registros oficiais. Docente ou responsável revisa roteiro e nova evidência, decide o que aproveitar e confirma o registro no fluxo existente. A evidência planejada não equivale a evidência realizada ou anexada.

Conselho Ágil: opção contextual dentro da elaboração de encaminhamento pedagógico, sem novo preenchimento obrigatório, sem inferir descritores a partir de notas/frequência ou fazer decisão normativa/individual. A proposta não substitui deliberação, autoria, prazo, escopo nem confirma execução. Não sobrescrever texto digitado; opção manual permanece. Somente uma ação confirmada pelas regras próprias do produto pode compor registro e exportação.

Ambos: reutilizar os controles de autorização do próprio servidor para o contexto local, autenticar o acesso à camada central com identidade verificável e concessão mínima estabelecida no servidor. A instituição e as permissões não podem ser declaradas pelo navegador como autorização; evitar cruzar dados entre produtos/escolas. Revisar retenção, logging, revogação, acesso de serviço, cache por autorização/revisão e falhas. O código e os dados canônicos permanecem no Motor; bancos operacionais independentes. Não colocar a biblioteca restrita em bundle público, nem expor o serviço local à rede.

## Implementação de referência sintética
tools/consumer_contract.py usa as funções Library e discover das versões anteriores. Cria somente fixture própria, 30 descritores inventados, 60 combinações de contexto, dois escopos fictícios distintos. Uma consulta comum aos dois produz exatamente a mesma proposta. Os escopos simulados são escolhas para exercitar negação por padrão; não representam papéis/permissões reais. O argumento simulated_session é entrada do harness, não credencial ou autenticação. Sem leitura de workbook real, conexão, listener, persistência, usuário real ou autorização concedida. Sem resultados fora do escopo; código inexistente e fora do contexto têm resposta sem_proposta indistinguível no ensaio. Exceções não retornam detalhes internos.

15/15 testes focais Python executados em workspace temporário isolado com dependências já disponíveis: negação por padrão, expiração, escopos diferentes, rejeição de campos de autorização ou pessoais, schema e tipos, compatibilidade de contrato/edição/revisão, paginação consistente e revisão obrigatória, projeção mínima, igualdade no contexto comum, ausência de fallback e de vazamento de localizadores, identidade distinta por etapa, falha sanitizada, imutabilidade e flags falsas.
Comando: python -m unittest discover -s tests -p 'test_consumer_contract.py' -v
SHA-256:
- tools/consumer_contract.py: 9b3d691ed0542f113ad29a1297c66a3044befb26dfa7b760f919c2a9f91e0960
- tests/test_consumer_contract.py: 8b20fa3d1db96f54a54d5042205dbfa4a5e9749bc4b249982c2fb4b1464fc34a
A versão da v0.52 foi consolidada sem modificar seu código ou repetir seus testes. A v0.53 não valida segurança de ambiente real, autenticação, aplicação de políticas HTTP, concorrência, cache ou implantação dos consumidores.

## Decisão estrutural pendente
A Oficina loopback não pode servir aplicações remotas em Apps Script. Alternativa recomendada para discutir: camada de consulta central autorizada, acessível aos backends dos consumidores por contrato versionado e autenticado, independentemente do armazenamento; manter BigQuery como camada analítica candidata, não fazer consultas arbitrárias a partir do navegador. Outra alternativa é pacote de referência privado, imutável e versionado em ambiente institucional autorizado, consumido por leitura controlada; tem menos dependências de serviço, mas exige atualização, controle de versão e revogação em cada consumidor. Nenhuma transferência real ou contratação autorizada. Definir responsável, ambiente, identidade entre serviços, controle institucional de acesso, campos permitidos, mecanismo de revogação, custos e versão da fonte antes de escolher ou implementar transporte real. Não usar escopos do harness em produção, não expor a porta local, não presumir que autorização de um produto se transfere ao outro.

Próximo: aprovar contrato e arquitetura de acesso; preparar adaptadores de consumo somente sintéticos nos ambientes de teste existentes, sem concorrer com as atualizações em andamento, após autorização específica. Preservar publicação externa adiada e 415 relações desativadas. Sem cadernos novos, revisão independente, calibração, Q aprovada, dados de estudantes, criação de Sandbox, faturamento, integração real, merge ou deploy.
