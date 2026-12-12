# Piloto de enunciados e sondagens — v0.14

## Descoberta e integridade das fontes
- Portal oficial Diagnóstica 2026: https://avaliacoes.educacao.mg.gov.br/avalia%C3%A7%C3%B5es-estaduais/diagn%C3%B3stica. O link para o painel de download foi localizado, mas o conteúdo não pôde ser aberto na verificação web. Usar acesso institucional autorizado; não contornar autenticação.
- Portais oficiais da primeira e segunda trimestrais de 2026 localizados; cadernos integrais não confirmados.
- Índice externo público de 19/02/2026: https://geographia.com.br/avaliacoes-diagnosticas-2026-caed/. Oferece 16 cadernos do 6º ao 9º EF; 14 PDFs abriram, dois falharam. A base v0.13 contém 400 itens distintos e 420 ocorrências nesses 16 cadernos; para os 14 acessíveis, 350 itens e 366 ocorrências potenciais. Trata-se de cobertura dos metadados, não auditoria integral de 350 questões.
- Revisão preliminar de 14 enunciados de quatro cadernos (12 com inspeção visual e dois com texto disponível, mas imagem inacessível). Código e posição coincidem com os registros v0.13, 14/14. Autenticidade integral, versão oficial, direitos de uso e redistribuição pendentes. Não se reproduzem questões, alternativas, gabaritos ou códigos de aplicação neste Git público.

## Achados metodológicos
- Quando a condição de ser uma mistura já é fornecida, distinguir substância pura de mistura não é requisito independente para classificar fases.
- Quando a tese vem expressa no comando, reconhecer autonomamente a tese não é requisito da identificação de argumento.
- Selecionar um par de soluções de um sistema não exige demonstrar um algoritmo específico; problemas de sistemas podem admitir comparação aritmética e tabelas.
- Resolver situação quadrática com restrição de positividade não exige necessariamente determinar todas as raízes de uma equação geral.
- Nomear uma ordem decimal não comprova decomposição não canônica; selecionar fração equivalente não comprova operação entre frações.
São inferências autorais a revisar, não evidência de processos efetivamente usados pelos estudantes. Itens de etapas diferentes não substituem os cadernos prioritários EJA, EM ou 3º EF. A divergência curricular anterior segue pendente.

## Sondagens autorais
Preparados seis blocos, três tarefas inéditas por bloco: base, alvo com condição explícita e transferência. Temas: composição/fases das misturas, tese e argumento, valor posicional e decomposição, raízes e problemas quadráticos, conservação e balanceamento, sistemas lineares. Cada tarefa registra etapa proposta, objetivo observável, critério de resposta, alternativas de mediação e status não aprovado. Não são cadernos oficiais, instrumentos calibrados, réplicas independentes nem evidência de eficácia. Não aplicar sem revisão docente e condições institucionais. A resposta pode ser oral, escrita ou manipulativa quando compatível com o objetivo; registrar suporte e não presumir equivalência entre modalidades.

## Evidências científicas
- Rocha (2026), UFJF/CAEd, https://doi.org/10.34019/ufjf/di/2026/00232 — análise de itens de Geometria e níveis de Van Hiele; referência metodológica, sem validar os pares deste piloto.
- Teodoro et al. (2026), https://doi.org/10.18406/2359-1269v13n12026852 — estudo de experiência mineira, reaproveitado da revisão v0.13; caminhos alternativos não demonstram dependência necessária.
- Sun e Yin (27/08/2026), https://doi.org/10.3389/fpsyg.2026.1894358 — estudo de avaliação de leitura em inglês L2 no ensino superior chinês (642 participantes no conjunto de respostas); combina protocolos de verbalização, especialistas e modelagem. Fundamentação metodológica indireta.
- Fan, Bialo e Li (09/02/2026), https://arxiv.org/abs/2602.08796 — preprint sobre matrizes Q geradas por IA; concordância varia entre modelos e versões. Não constitui evidência revisada por pares nem substitui especialistas independentes.
Busca dirigida, não revisão sistemática; consulta de registros/resumos e reaproveitamento explícito de fontes anteriores.

## Testes
sql/v14_proveniencia_sintetica.sql: 12/12 cenários aprovados no BigQuery, job job_FIp4Z1uWOqYB8bmegratcfn8fo2Q, US, zero bytes faturados. Fixtures exclusivamente sintéticas; nenhum código de item ou resposta real enviado. Teste distingue coincidência preliminar de identidade autenticada; bloqueia ausência de documento, divergência de edição/código/posição/contexto e revisão visual pendente. Mesmo identidade confirmada não aprova matriz Q, publicação ou ativação.
Registro interno MG_Piloto_Enunciados_Sondagens_v14.json separado do Git; 14 vínculos código/posição conferidos, 18 IDs autorais únicos e relações candidatas existentes, todos q_candidate nulos e flags falso. A auditoria não altera a fila v0.13 nem o grafo histórico.

## Próximo marco
Obter os cinco conjuntos originais prioritários de 3º EF/EJA/EM pelo fluxo institucional. Ampliar revisão dos 350 itens potenciais dos PDFs acessíveis, com prioridade por relação operacional e etapa, conferência oficial e parecer independente. Testar blocos autorais somente após aprovação. Depois avaliar capacidade diagnóstica, comparabilidade e calibração. Não tratar associação como intenção, domínio ou causalidade. 415 relações desativadas; 0 atributos aprovados; nenhuma alteração em produção.
