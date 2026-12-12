# Resultado institucional v0.56 e próxima verificação entre scripts

## Evidência recebida e conferida

Em 12/12/2026, o responsável apresentou o resultado PASS da execução pelo editor do laboratório isolado Motor Pedagógico. O comentário [PR #1 — resultado institucional](https://github.com/christianhpo-star/Motor-Pedagogico/pull/1#issuecomment-7644508935) foi reaberto pela integração GitHub e seu conteúdo confere com a devolutiva: execução da função runMotorV56IdentityProbe, revisão dbac2f0356be184723be2e811c84af9e1ef40d27, duração observada de 0,487 s, escopo único userinfo.email e consentimento direto do responsável, conforme registro do executor.

| Verificação | Resultado registrado |
| --- | --- |
| Identidade ativa disponível | PASS |
| Identidade efetiva disponível | PASS |
| Referências de teste configuradas | PASS |
| Identidade ativa e efetiva esperadas | PASS |
| Identidades coincidentes | PASS |
| Escopo exclusivo userinfo.email | PASS |
| Veredito | identity_observed |

Este parecer confirma o registro sanitizado, não uma reexecução independente no Google. Os 0,487 s são uma única medição do editor, não latência representativa de serviço. A sonda não autentica consumidores nem concede autorização. O responsável também relatou implantação versão 1 restrita a Somente eu, não utilizada na execução. Tipo, conteúdo versionado e configuração não foram inspecionados diretamente aqui. Não alterar nem ampliar essa implantação.

O bloqueio de observação da identidade no editor está resolvido. Continuam pendentes: chamada versionada entre projetos, vínculo entre identidade e permissão, acesso à fonte, isolamento entre consumidores e viabilidade no modo de execução real. As 415 relações permanecem desativadas. Não há alteração da biblioteca, homologação de arquitetura ou avanço formal dos marcos integrais (5/11).

## Próximo teste — biblioteca versionada chamada por outro projeto

Reaproveitar a sonda v0.56 intacta. A documentação oficial de [bibliotecas](https://developers.google.com/apps-script/guides/libraries) exige uma versão e acesso ao menos de leitura ao projeto para incluí-lo. Script Properties da biblioteca pertencem ao contexto da própria biblioteca: manter as referências de teste no projeto central, não presumir que as propriedades do chamador são transferidas. A documentação de [Session](https://developers.google.com/apps-script/reference/base/session) distingue usuário ativo de autoridade de execução. Não tratar biblioteca como serviço remoto privilegiado; executar a partir de outro projeto não prova autenticação independente de backends.

Ordem proposta, condicionada à autorização institucional e autorização específica de criação/versionamento:
1. Inspecionar a versão 1 existente, seu tipo e conteúdo sem modificá-la. Reusar apenas se for utilizável como biblioteca, contiver exatamente a fonte v0.56 e mantiver a restrição de acesso e escopo. Se não, obter autorização para uma versão de biblioteca restrita; não reutilizar implantação web de tipo incompatível.
2. Usar um projeto consumidor sintético independente já autorizado ou, se necessário e expressamente aprovado, criar Motor Pedagógico — Consumidor de Teste, sob a mesma conta institucional, sem faturamento, sem dados, sem acesso ao Drive, sem implantação pública e com escopo exclusivo userinfo.email. Não usar DGE-PRA, Conselho Ágil ou seus laboratórios.
3. Incluir a biblioteca pelo ID privado obtido no editor, versão numérica confirmada, modo de desenvolvimento desativado e identificador MotorProbe. Não publicar ID, URLs de implantação, e-mails ou propriedades. Conferir o manifesto efetivo e parar diante de escopo adicional ou necessidade de alteração de compartilhamento; não contornar restrição. Se houver consentimento novo, o responsável deve avaliar e autorizar diretamente.
4. Executar no editor do consumidor a função de teste que chama MotorProbe.motorV56IdentityProbe() e compara localmente os indicadores sanitizados com as identidades obtidas pelo próprio chamador, sem registrar e-mails. A comparação deve usar referências de teste esperadas verificadas privadamente, e distinguir identidade não observada, divergência e erro de chamada. Registrar a versão da biblioteca, modo de execução, igualdade das identidades dentro do contexto observado, escopo e resultado. Não copiar a sonda para o consumidor como substituto da chamada real.
5. Se a chamada da biblioteca funcionar, registrar PASS apenas para reuso entre dois projetos sob a mesma conta naquele modo. Um teste de referência de conta divergente, se autorizado em laboratório, demonstra somente a reação da sonda; não comprova negação de acesso pelo Google. O teste com outra conta e a negação real, bem como a identidade nos modos efetivos dos produtos, ficam separados e condicionados a ambientes autorizados.
6. Em seguida, propor a leitura controlada de marcador fictício v0.55, com autorização e escopo pertinentes, preferindo a menor permissão possível para a alternativa selecionada. Não solicitar acesso a arquivos nesta etapa. Não confundir a leitura da biblioteca de código com acesso à fonte de dados.

Critérios de evidência: comentário sanitizado na PR #1 com checkpoint, versão fixada, tipo de execução, escopos efetivos, chamada real ou bloqueio, estados da identidade no chamador/biblioteca e limites; não registrar dados pessoais, mesmo de teste, ou IDs internos. Não declarar isolamento multiusuário, autorização de dados, integração operacional ou segurança homologada a partir de uma execução pela mesma conta.

## Estado da entrega

Atualização documental, sem alterar código da v0.56, sem reexecutar testes locais, sem nova versão artificial. Não criar recurso, consentir, publicar ou editar o Apps Script por meio desta atualização. Não alterar consumidores, permissões, biblioteca real, Q, grafo, publicação externa, BigQuery, merge ou implantação. O próximo teste real será executado pelo Antigravity mediante autorização delimitada.
