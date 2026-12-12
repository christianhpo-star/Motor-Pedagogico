# Revisão operacional e matriz Q — v0.13 experimental

## Escopo
O lote responde à continuidade autorizada da v0.12. Revisão autoral preliminar com base em descrições, justificativas e metadados, sem enunciados integrais e sem respostas reais. Não é parecer de especialistas, matriz Q calibrada ou validação empírica. Fonte histórica preservada. O registro completo fica no ambiente institucional autorizado, nunca no Git público.

## Resultados
- 29/29 relações originalmente operacionais revisadas preliminarmente (5 anteriores preservadas e 24 novas).
- 26 propostas de manutenção condicionada à tarefa e 3 propostas de reclassificação como apoio conceitual. Não aplicar as reclassificações automaticamente.
- Das 24 novas, 18 sem coocorrência e 6 com coocorrência, porém base com menos de dois itens. 18 registros de caderno correspondem a 9 conjuntos distintos por etapa e IDs do par. Nenhum desses 9 tem pelo menos dois itens de cada habilidade. Cadernos reordenados não são replicações.
- Das demais 386 relações (371 apoios e 15 progressões), todas foram triadas na v0.12 e permanecem pendentes de revisão individual.
- Registro preparatório da matriz Q: 1591 itens distintos por edição/código, 3484 ocorrências. Mapeamento oficial de descritores preservado, 0 atribuições cognitivas aprovadas, atributos nulos (não avaliados). A fila não é uma matriz Q.
- 415 relações permanecem desativadas.

## Fundamentação e limites
Reutilização de estudos mineiros de 2025–2026 da v0.12 (PROEB/Geometria, CAEd/UFJF). Busca dirigida em Consensus e verificação de registros públicos, sem revisão sistemática formal.
- Teodoro et al. (2026), relato qualitativo em escola estadual mineira, PIBID/IFSULDEMINAS: https://doi.org/10.18406/2359-1269v13n12026852. Cálculo mental, tabelas e material concreto em sistemas lineares; não testa dependência necessária.
- Rodrigues (2025), UFSJ, disponibilizada em 2026: https://repositorio.ufsj.edu.br/handle/123456789/2262. Balança virtual em turma de 7º ano, 33 alunos, percepção/engajamento; local da escola não confirmado no resumo. Não demonstra eficácia causal nem dependência necessária.
- Nascimento e Silva (2025), análise documental CRMG: https://doi.org/10.28976/1984-2686rbpec2025u321350. Distingue dimensões da ciência; não comprova a relação em teias alimentares.
- Wang e Sun (2025): https://doi.org/10.3724/SP.J.1041.2025.1295. Simulações e aplicação de rede bayesiana para revisão conjunta da matriz Q e hierarquias. Qualidade de itens, erro de especificação e amostra importam; não valida o catálogo de MG.
- Wang e Chiu (2026), publicado em 3 de novembro: https://doi.org/10.1017/psy.2026.10150. Completude em modelos de múltipla escolha com distratores codificados e condições próprias. Não reduzir completude a contagem de itens.
- Xu et al. (2026), longitudinal de aritmética e frações, 1055 estudantes chineses; relações conceitual-procedimentais variam no tempo e contexto curricular. Registro consultado no Consensus: https://consensus.app/papers/xu-burr-a-longitudinal-investigation-of-the-codevelopment/w:024aa7c7-9261-4976-8d41-f64de3ca365d/. Não prova necessidade universal.

## Estrutura proposta de matriz Q
O descritor oficial indica o que se pretende avaliar; o atributo cognitivo especifica uma operação necessária em determinado item, conforme modelo e condições. Não copiar a lista de descritores para uma matriz binária nem inferir requisitos por associação no CRMG.

- Identidade do item: edição/código, versão efetiva do enunciado, etapa, modalidade, instrumento e componente. Reordenamento não cria novo item. Alterações do enunciado exigem revisão do mapeamento.
- Atributo: ID e versão, definição operacional, exemplos e contraexemplos, critérios de observação, escopo e fontes. Atributos podem decompor descritores amplos, sem modificar a origem oficial.
- Unidade de revisão: item × atributo × versão × contexto. Registrar enunciado revisado com acesso autorizado, operação, condições fornecidas, caminhos alternativos, dois pareceres independentes e adjudicação. Identificadores de revisão ficam em ambiente autorizado. Dois IDs distintos não provam independência ou qualificação.
- Estados: requerido, nao_requerido, condicional, desconhecido. Ausência de avaliação = null, nunca zero. Condicional não é um valor binário; modelar caminhos alternativos explicitamente e escolher modelo apropriado. Somente após revisão humana e definição de modelo, eventual candidato 0/1 pode ser avaliado.
- Guardar distratores e conteúdo dos itens somente no ambiente autorizado; não inferir raciocínio individual a partir de uma alternativa assinalada. Se houver autorização futura, avaliar códigos de distratores com especialistas e condições próprias de modelos MC. Não aplicar as condições de um modelo binário indiscriminadamente.

### Exemplo inteiramente fictício (não pertence ao SIMAVE)
Uma soma de frações com denominadores iguais pode dispensar transformação por equivalência. Uma tarefa que pede explicitamente reescrever duas frações em denominador comum mobiliza equivalência. Em um problema aberto de soma, o estudante pode usar áreas, reta numérica ou outra estratégia. A necessidade da transformação simbólica depende da tarefa; não declarar ausência de conhecimento pela escolha de outro método. Separar o objetivo de obter o resultado e o de demonstrar o processo solicitado.

## BigQuery — protótipo de gates de revisão
Arquivo sql/v13_q_gates_sinteticos.sql: 15 cenários, 15 aprovados, 0 bytes faturados. Job job_qXDAmyDeBfXmtsxlUNgLi6Qte1YV, US. Acesso nulo/negado, enunciado ausente, escopo inválido, atributo desconhecido, caminhos não revisados, repetição/ausência de revisor, voto ausente/inválido, divergência, condicional e desconhecido bloqueiam a conversão. Dois votos concordantes em fixtures hipotéticas geram apenas proposta Q_1/Q_0; aprovado e ativar sempre falsos. A consulta é teste de lógica, não mecanismo de autorização ou prova de validade.

## Próximos marcos
1. Localizar os enunciados completos e confirmar acesso/redistribuição; começar com os cinco pares prioritários da v0.12, excluindo fontes divergentes até conferência. Criar novas sondagens para pares sem cobertura, com tarefas inéditas.
2. Definir atributos em blocos pequenos e por etapa; obter dois pareceres independentes e adjudicar. Registrar a versão, escopo e caminhos alternativos.
3. Avaliar completude, identificabilidade, comparabilidade, dependência local e equidade no modelo selecionado; não confundir cobertura com completude. Avaliar incerteza, calibração, amostra e replicação; não estimar domínio por associação bivariada.
4. Investigar 386 apoios/progressões separadamente; utilizar como sugestões pedagógicas revisáveis, sem forçar relações de necessidade.
5. Projetar integração e custos do BigQuery antes de recursos permanentes. Manter fontes, dados pessoais, códigos de itens e relatórios internos fora do Git público.

Nenhuma aprovação de especialista, política de produção, alteração de nota, inferência de chute ou ativação foi realizada.
