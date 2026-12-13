# Chamada institucional entre projetos — PASS e próximo teste de leitura

## Evidência conferida

Em 12/12/2026, reaberto e conferido o [comentário sanitizado da PR #1](https://github.com/christianhpo-star/Motor-Pedagogico/pull/1#issuecomment-7644651776). Checkpoint 545b04391c4d58c60fd9315418051ebde5044fb7. Conforme registro do executor, compareMotorIdentity() executou pelo editor do consumidor isolado e chamou MotorProbe.motorV56IdentityProbe() na biblioteca institucional versão numérica 1, modo de desenvolvimento desativado. Fonte IdentityOnly.gs conferida com a v0.56. Ambos os projetos usaram somente userinfo.email; consentimento do consumidor concedido diretamente pelo responsável. A implantação web privada existente não participou da chamada e foi preservada.

| Indicador | Consumidor | Biblioteca |
| --- | --- | --- |
| Referência de teste configurada | PASS | PASS |
| Identidade ativa presente e esperada | PASS | PASS |
| Identidade efetiva presente e esperada | PASS | PASS |
| Identidades coincidentes | PASS | PASS |
| Escopo exclusivo userinfo.email | PASS | PASS |
| Veredito geral | identity_observed | identity_observed |

Resultado: demonstrado o reuso de código fixado em versão entre dois projetos, pela mesma conta institucional, em execução pelo editor. Conferência do registro, não reexecução independente do Apps Script. A leitura da biblioteca de código não equivale à leitura de dados. Não há autenticação independente entre backends demonstrada, isolamento multiusuário, teste de outra conta, autorização de leitura ou validação dos modos operacionais dos produtos. A arquitetura de biblioteca versionada ganha sustentação como candidata, não aprovação de implantação.

## Próximo teste: leitura de um único marcador sintético

Reaproveitar prototypes/google_probe/IdentityProbe.gs (v0.55, blob bcd60068282113fd87d27345ea9156fd9762018d), testes locais já registrados em docs/SONDA_GOOGLE_V55.md. Nenhuma modificação na versão 1 aprovada ou reexecução dos ensaios anteriores. Criar apenas nova versão experimental restrita ou laboratório de leitura segregado, se especificamente autorizado; preservar versão 1, implantação web privada, fontes e configuração existentes. O teste entre projetos e a leitura direta pelo editor devem ser distinguidos.

A sonda chama DriveApp.getFileById, verifica MIME e tamanho e compara conteúdo. Para esse método, a documentação oficial aceita drive.readonly ou drive. Não solicitar drive de leitura/escrita. Importante: drive.readonly é escopo restrito e permite leitura de todos os arquivos que a identidade efetiva pode ler, não apenas do marcador. Um ID fixado no código limita o comportamento desta sonda, não o privilégio OAuth. Preferir conta de teste institucional autorizada com acesso efetivamente limitado a material fictício; não conceder escopo amplo em conta com dados escolares sem avaliação institucional específica. Se não houver conta/ambiente adequado, registrar bloqueio. A alternativa drive.file limita acesso por arquivo mediante mecanismos de seleção/concessão, mas permite operações de escrita nos arquivos concedidos e exigiria adaptação da sonda/API; não alegar compatibilidade direta com DriveApp.getFileById nem introduzir essa arquitetura sem decisão.

Referências verificadas:
- https://developers.google.com/apps-script/reference/drive/drive-app#getfilebyidid
- https://developers.google.com/apps-script/reference/drive/file
- https://developers.google.com/workspace/drive/api/guides/api-specific-auth

Procedimento proposto, condicionado a autorização específica:
1. Confirmar conta e laboratório de leitura adequados. Preservar o laboratório/consumidor de identidade e a versão 1. Se necessário, autorizar uma versão adicional de biblioteca e um ambiente consumidor de leitura segregado; não alterar projetos escolares. Conferir dependências e escopos antes de salvar/executar. Sem serviço faturável, nova implantação pública ou ampliação de compartilhamento. O manifesto de leitura candidato contém somente userinfo.email e drive.readonly; verificar o manifesto efetivo e consentimento real antes de executar. Não substituir manifestos existentes por rotina.
2. Criar ou localizar um único arquivo TXT fictício autorizado, conteúdo ASCII exato MOTOR_PEDAGOGICO_PROBE_V55, 26 bytes, sem BOM ou quebra de linha, MIME text/plain. Criar/upload manualmente mediante autorização, sem conceder escopo de escrita à sonda. Manter ID e acesso em configuração privada, sem IDs reais no repositório; não usar a biblioteca real ou arquivos escolares.
3. Configurar privadamente no projeto que contém a sonda MOTOR_PROBE_EXPECTED_ACTIVE, MOTOR_PROBE_EXPECTED_EFFECTIVE, MOTOR_PROBE_MODE=synthetic_marker e MOTOR_PROBE_MARKER_ID. Se utilizada como biblioteca, conferir propriedades no contexto próprio da biblioteca. Fixar versão numérica e desativar modo de desenvolvimento. Não aceitar IDs ou identidades arbitrários enviados pelo consumidor. Registrar apenas o resultado fixo sanitizado.
4. Responsável autorizado avalia a tela de consentimento. Não aceitar outros escopos ou utilizar conta diferente como atalho. Executar motorV55Probe diretamente e, se permitido e configurado, pela biblioteca versionada a partir do consumidor de leitura. A função retorna o envelope de diagnóstico; um invólucro de teste deve registrar exclusivamente esse envelope, sem parâmetros, exceções ou identidades.
5. Critério positivo: active_present, effective_present, active_expected e effective_expected verdadeiros; same_identity conforme esperado; marker=read_confirmed e verdict=probe_completed. O último veredito sozinho não implica leitura bem-sucedida. Identidade inesperada deve manter marker=not_tested; esse caso demonstra bloqueio pela sonda, não negação de acesso pelo Drive. Não confundir erro de leitura com negação comprovada.
6. Teste negativo de autorização: somente se houver segunda conta de teste já autorizada a executar o código, mas sem permissão de leitura do marcador, e referências de identidade ajustadas em contexto de teste separado. Verificar privadamente o estado de acesso ao marcador; nenhuma alteração de ACL sem autorização. Registrar read_not_confirmed com causa não determinada pela sonda; se o Google confirmar a negação, documentar a evidência sanitizada. Se a conta ou configuração não estiver disponível, marcar NÃO EXECUTADO. Não fazer testes com arquivos reais ou desconhecidos. Revogação fica pendente de aprovação específica.
7. Registrar na PR #1 checkpoint de código, versão, modo de execução, escopos efetivos, caso positivo/negativo, indicadores, resultado e limites. Não publicar e-mails, IDs, tokens, links de Drive, consentimentos brutos ou credenciais. Preservar todos os registros anteriores. O êxito com marcador não autoriza carregar dados reais, compartilhar a biblioteca ou integrar produtos.

## Limites

Esta rodada é documental. Sem alteração da sonda, novo teste local, criação de arquivo, recurso, implantação, escopo ou consentimento. Sem decisão final de arquitetura. Sem integração real, alteração de DGE-PRA ou Conselho Ágil, acesso à biblioteca, dados escolares, Sandbox, merge, deploy ou ativação de relações. O teste de leitura e o isolamento entre consumidores ainda são dependências distintas. Cinco de onze marcos originais concluídos; o progresso desta frente não muda artificialmente os marcos.
