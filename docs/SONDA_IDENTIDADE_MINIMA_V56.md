# Verificação mínima de identidade — v0.56

## Escopo e motivo

Continuidade da PR #1 na revisão 06daba7714f0e49085d01bc9479059afc881de44. Branch e documentação conferidas; não há devolutiva institucional registrada nos comentários consultados da PR. Não inferir que o Antigravity não executou trabalho em outro ambiente. Sem ferramenta de execução Apps Script neste contexto. A autorização anterior é para investigação, não criação de laboratório, ampliação de consentimento ou implantação.

A v0.55 combina chamadas de identidade e DriveApp na mesma fonte. Mesmo usando identity_only, a análise estática de código pode detectar a necessidade de escopos de Drive. Para reduzir a dependência inicial, preparar uma alternativa isolada sem serviços de arquivos ou rede. A v0.55 permanece preservada e seus testes não são repetidos. Documentação oficial consultada: https://developers.google.com/apps-script/reference/base/session e https://developers.google.com/apps-script/concepts/scopes . As duas identidades podem ser distintas; a disponibilidade de e-mail depende do contexto e das políticas de segurança.

## Arquivos e comportamento

- prototypes/google_identity/IdentityOnly.gs: observação de identidade ativa/efetiva; comparação com configuração de teste privada, retorno de campos fixos e função runMotorV56IdentityProbe que registra somente o envelope de diagnóstico, sem e-mail ou identificador.
- prototypes/google_identity/appsscript.json: manifesto candidato para projeto isolado, V8, escopo explícito userinfo.email apenas. Não substituir manifesto existente, instalar, implantar ou copiar em projetos consumidores. Não contém DriveApp, SpreadsheetApp, UrlFetchApp, ScriptApp, doGet/doPost, acionadores ou escrita de dados.
- tests/google_identity.cjs: dublês do runtime Google em Node.

Configurar privadamente MOTOR_PROBE_EXPECTED_ACTIVE e MOTOR_PROBE_EXPECTED_EFFECTIVE somente com contas de teste autorizadas, em propriedades de um script isolado. Propriedades podem ser acessadas por editores autorizados; não inserir segredos. A configuração não é uma ACL. Resultado identity_observed confirma apenas correspondência observada naquela execução; unexpected_identity indica divergência e inconclusive indica ausência de configuração/identidade ou falha. Não usar a sonda para conceder acesso ou autorizar consumo. Não publicar e-mails, IDs de projeto ou logs brutos.

## Evidências reais

Executado node tests/google_identity.cjs, Node 22.16.0, em workspace local isolado: 9/9 testes aprovados. Conferência do manifesto mínimo, ausência de serviços de dados/rede, identidades iguais e distintas esperadas, identidade inesperada, identidades vazias, configuração incompleta e sanitização de falha. Nenhum teste no Google real, nenhum consentimento, autenticação, autorização institucional ou segurança de implantação verificados.
SHA-256:
- IdentityOnly.gs: d87d5d1efda022d9625e07e34affd41ab6a9b0096573fe8c4c4457d67a56c0d3
- appsscript.json: b4c367c4ac95e96cf693b8e44852d760654f9fe8f4de0b1555a6ec8f17b2de48
- tests/google_identity.cjs: a2a1d46323da1d0b4598ed4690601f5326d9056f085b195a75c81faac5bec506

## Próxima execução, sem nova rodada de simulações

Antigravity: identificar laboratório isolado previamente autorizado. Conferir manifesto e escopos efetivos antes de copiar os dois arquivos; não substituir configuração existente. Se não houver laboratório, pedir autorização específica para criar um projeto de teste isolado sem faturamento, com somente userinfo.email, sem implantação pública. Se houver consentimento novo, o responsável deve avaliar e aceitar diretamente se autorizado. Não aceitar escopos adicionais. Executar runMotorV56IdentityProbe no editor, guardar o envelope sanitizado e registrar modo de execução e revisão, sem identificadores privados no Git. Não tratar execução de editor como evidência da chamada entre backends. Se já houver biblioteca de teste e consumidor isolado autorizados, observar a identidade também nessa chamada, sem alterar DGE-PRA ou Conselho Ágil. A leitura do marcador sintético pela v0.55 continua um teste separado, condicionado a autorização e escopo existente.

Critério de avanço: obter evidência institucional da identidade e, posteriormente, da autorização de leitura e isolamento do contexto entre consumidores. Se a identidade não for verificável, não expor biblioteca real; discutir transporte alternativo. Não criar novo protocolo, nova simulação ou nova versão apenas para reenumerar a pendência. Originais e Sandbox seguem pendentes, sem nova busca repetitiva. Nenhuma integração real, merge, deploy, dados escolares, ativação ou mudança de permissões.
