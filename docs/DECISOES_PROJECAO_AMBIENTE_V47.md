# Decisões de licenciamento, projeção e ambiente — v0.47

## Escopo e conferência efetiva
Continuidade da PR #1, base 7c5f2d0c09347f789597773208542a3b40c82145. Inspecionados AGENTS.md, PROJECT, AI_WORKFLOW, STATUS, MIGRATION, documentação v0.46 e as fontes tools/contracts.py, tools/normalize.py, tools/source.py, tools/package.py, tools/migrate.py, schemas/manifest.schema.json e instruções de dados. A árvore da revisão, não truncada, não contém arquivo LICENSE, COPYING ou NOTICE; data/ contém apenas README.md. O conversor atualmente oferece auditoria e exportação local interna, não exportação pública. Preserva snapshots de origem que podem conter gabaritos e localizadores restritos. O esquema de manifesto não equivale a autorização de publicação.

Consulta somente de metadados listou cinco projetos acessíveis no BigQuery, nenhum identificado pelo nome Motor Pedagógico. Isso não prova inexistência de projeto fora do conjunto acessível. Não foram listados ou consultados datasets, tabelas, registros ou jobs de outros produtos. Não se presume titularidade, região, franquia disponível, conta de faturamento ou permissão de criar projeto. O conector disponível não expôs criação de projeto Cloud Resource Manager. Nenhum recurso criado, conta alterada ou consulta SQL executada. A criação de eventual projeto isolado exige autorização, conta e organização adequadas, e configuração no console ou ferramenta autorizada que efetivamente a suporte.

## Decisão A — licença, ainda não aprovada
Proposta: Apache-2.0 apenas para código, testes e esquemas próprios efetivamente licenciáveis; CC BY-SA 4.0 para materiais pedagógicos próprios individualmente identificados e com direitos conferidos, em etapa posterior. Ambas admitem uso comercial; a segunda exige que adaptações distribuídas do material licenciado mantenham licença compatível. Apache-2.0 contém condições de avisos, identificação de alterações e concessão expressa de direitos de patentes pelos contribuidores. Alternativa: MIT para código (mais simples), CC BY 4.0 para materiais próprios (sem obrigação de compartilhar adaptações sob a mesma licença) ou manter a licença pendente. A visibilidade pública do repositório e os direitos de visualização/fork previstos pelo GitHub não equivalem a uma licença geral de redistribuição.

Confirmar titularidade e contribuição antes de aplicar licença; delimitar expressamente seu alcance, excluir marcas, conteúdo protegido de terceiros e dados pessoais; preservar licenças de dependências e avisos existentes. Não presumir direitos sobre produção assistida por IA, materiais institucionais ou conteúdo de fonte externa. A Lei 9.610/1998, em especial arts. 7, 8, 29 e 46, distingue atos oficiais, obras e compilações e limitações aos direitos autorais. Não concluir que todo caderno, mapa curricular, atividade ou compilação é livre por ter origem pública. Registrar direitos e autorização por fonte/material, atribuição e condições de redistribuição. Revisão institucional/jurídica quando aplicável; este documento não decide direitos de terceiros. Não criar LICENSE ou atribuição de titular não confirmada nesta rodada.

## Decisão B — primeira projeção editorial candidata (não autorizada)
O normalizador em uso produz 15 entidades; o empacotador acrescenta source_rows e source_files. Proposta de lista positiva inicial, reduzida a oito entidades. Os campos abaixo são candidatos existentes no normalizador, não afirmação de que seus valores sejam publicáveis. Se a origem ou direito não estiver resolvido, a linha não entra, mesmo se o campo estiver na lista. A primeira projeção não precisa conter todos os 526 descritores, intervenções ou 415 pares: preservar os totais históricos internamente e registrar exclusões e dependências, sem preencher lacunas com dados inventados. Não usar o manifesto interno como manifesto público. Nenhuma exportação realizada.

| Entidade candidata | Campos candidatos da projeção inicial |
| --- | --- |
| descriptors | descriptor_id, edition, code, component, description_kind, stages_original |
| interventions | activity_id, descriptor_id, status, active |
| reviews | review_id, activity_id, descriptor_id, stage_original, status, active |
| prerequisites | relation_id, base_id, target_id, component_original, base_component, target_component, interdisciplinary, kind, version, status, active |
| curriculum_links | link_id, descriptor_id, component, stage_original, curriculum_code_original, curriculum_version |
| affinities | affinity_id, a_id, b_id, curriculum_code, component_original, kind |
| references | reference_id, title, authors_year, doi_or_url, reading_state |
| evidence | evidence_id, descriptor_id, reference_id, kind, status |

Conservar todos os estados de hipótese e desativação. Se a versão curricular permanecer nula, preservar nulo e registrar lacuna; não inventar versão oficial. Os códigos, IDs e metadados só podem sair após revisão contextual de direitos, proveniência e exposição de vínculos restritos. DOI/URL apenas após confirmar destino público e ausência de credenciais/parâmetros privados; autoria e títulos bibliográficos com atribuição adequada. Não publicar texto integral de artigo, resultados copiados ou notas privadas. IDs derivados de localizadores de fonte ou de itens restritos não são automaticamente seguros por estarem hasheados; revisar sua geração e não liberar IDs que revelem/permitam recuperar material restrito.

As outras sete entidades permanecem fora da primeira projeção: instruments, items, item_positions, curriculum_occurrences, library_curriculum_occurrences, applicability e expansion_queue. Os dois conjuntos de snapshots (source_rows, source_files) ficam exclusivamente no pacote interno. Campos source/latest_source e quaisquer localizadores internos ficam fora. Não publicar descrições textuais oficiais, justificativas integrais, atividades, materiais, rubricas, roteiros ou textos de evidência até revisão de direitos, adequação pedagógica e aprovação do escopo ampliado. Não publicar respostas ou dados de estudantes, pseudonimizados ou não. O índice inicial é uma projeção de catálogo, não uma biblioteca de intervenções operacional.

Para o lote futuro, preparar cadastro de autorização por fonte e versão, com titularidade, evidência documental, natureza do conteúdo, escopo concedido, atribuição pública, decisão, responsável, data e revisão. Separar este cadastro interno dos campos publicáveis; projetar somente atribuições públicas aprovadas, em contrato a revisar. Validar chaves, referências, campos desconhecidos (bloquear por padrão), valores e URLs, estados ativos, coerência dos vínculos, integridade do manifesto e hashes. Quando uma dependência for excluída, bloquear ou revisar dependentes; não deixar órfãos nem promover estados. Inspeção humana de direitos e privacidade obrigatória. Próximo trabalho após aprovação do escopo: implementar projeção isolada somente com fixtures, revisar direitos do lote real, gerar candidato em ambiente restrito para conferência. Aprovação do desenho ou da licença de código não autoriza o envio de dados reais ao GitHub ou BigQuery.

## Decisão C — ambiente de desenvolvimento analítico
Proposta de projeto independente, inicialmente BigQuery Sandbox sem conta de faturamento vinculada, exclusivamente para dados sintéticos, região candidata southamerica-east1 (São Paulo), orçamento pretendido zero. Confirmar titularidade, organização, permissões, disponibilidade regional e condições de acesso antes de criação. Não reutilizar projetos de consumidores ou outras bases. Não migrar jobs/datasets históricos da localização US. A documentação oficial do Sandbox consultada em 11/12/2026 informa limite cumulativo de 10 GiB de armazenamento (não restituído por exclusão), 1 TiB de processamento de consulta por mês e expiração automática de recursos após 60 dias; DML, streaming e outras funções não são suportadas. É ambiente descartável de testes, não fonte canônica nem solução definitiva. Preservar código e fixtures no Git; não vincular faturamento para contornar limitações. Não assumir gratuidade em projeto faturado ou aprovação de região pela instituição.

Após autorização explícita e configuração/verificação do projeto pelo responsável, conferir por metadados identificação, região e condições de acesso; se necessário, interromper antes de qualquer criação de dataset. Planejar consulta sintética mínima, dry run/limite de bytes quando suportado, registrar custo/bytes e verificar separação. Não usar dados reais, contratar capacidade, criar ambiente permanente, divulgar ou integrar. Qualquer ampliação para ambiente institucional com faturamento ou pesquisa real depende de nova aprovação de custo, segurança, retenção, finalidade e condições legais/éticas.

## Decisão D — validação pedagógica externa
A base dos 68 pares está consolidada; ainda faltam originais autorizados (começar pelos 12 cadernos prioritários e respectivos suportes) e revisão independente. As fases A/B v0.40 são materiais de sondagem autoral, não parecer sobre instrumentos oficiais. Obter autorização para indicar revisores e disponibilizar separadamente as fases; preservar devolutivas iniciais, qualificação e divergências; não compartilhar mapa interno de respostas ou usar parecer de IA como revisão humana independente. Autorizar acesso a originais e materiais de revisão separadamente, sem registros de estudantes. Nenhum envio a terceiros realizado. A calibração empírica permanece condicionada a desenho aprovado e autorização institucional.

## Ordem de execução e decisão do responsável
1. Aprovar ou alterar A e confirmar titularidade/escopo de licença do código; manter conteúdo de terceiros e materiais pedagógicos sem nova licença até conferência específica.
2. Aprovar B somente como desenho de projeção e autorizar implementação com fixtures, sem exportação real/publicação.
3. Aprovar C somente como preparação de Sandbox isolado, sem faturamento; identificar/criar projeto na conta/organização autorizada pelo responsável, sem reutilizar projetos existentes. Confirmar ambiente antes de operação. A decisão não autoriza arquitetura definitiva de produção.
4. Resolver D: indicar meios de acesso aos originais, autorizar revisores e posterior pré-teste em atos distintos.
5. Produzir projeção real somente após direitos e autorização de exportação; publicar, integrar, coletar dados reais ou fazer merge apenas mediante autorizações específicas.

Fontes consultadas (11/12/2026):
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- https://choosealicense.com/licenses/apache-2.0/
- https://choosealicense.com/licenses/mit/
- https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br
- https://creativecommons.org/licenses/by/4.0/deed.pt-br
- https://www.planalto.gov.br/ccivil_03/leis/l9610.htm
- https://docs.cloud.google.com/bigquery/docs/sandbox
- https://cloud.google.com/bigquery/pricing

Cinco dos onze marcos originais continuam concluídos. A presente revisão de metadados e código de exportação prepara decisões, não aprova licença, direitos, arquitetura definitiva, exportação ou calibração. Sem novos testes de código, SQL, BigQuery, pareceres ou originais. 415 relações desativadas, 68 no piloto, 347 externas, zero Q aprovadas. Sem merge, publicação, novos recursos ou mudanças em outros projetos.
