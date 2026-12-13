# Sonda de viabilidade institucional — v0.55

## Decisão e inventário

Continuidade da PR #1, ec35f9cde6b108eda396a2f0938aaedb136c712a. Em 11/12/2026 o responsável autorizou investigar a viabilidade da camada central no ambiente institucional Google. Não é aprovação de arquitetura definitiva, criação de projeto, nova implantação, aumento de escopos, compartilhamento ou integração real.

Consulta de metadados à pasta institucional e busca de arquivos com MIME application/vnd.google-apps.script e nome pertinente não identificaram um projeto Apps Script do Motor. Não prova inexistência de projeto vinculado a outro arquivo, nome ou conta. Não foi encontrada a entrega dos cadernos na pasta consultada. As ferramentas disponíveis não expõem execução/edição de projetos Apps Script; navegador disponível para leitura de abas, sem controle do editor. Nenhuma sessão escolar foi aberta para extrair dados. Não reutilizar laboratórios em homologação de outros produtos, nem criar recursos automaticamente. A skill externa EDU Development foi lida; cópia .agents/skills/edu-development/SKILL.md não localizada no produto.

## Escolha de investigação, não implantação

Biblioteca Apps Script versionada com referência central privada: investigar primeiro. A documentação de bibliotecas informa que DriveApp e outros serviços têm contexto compartilhado com o script consumidor; a biblioteca não confere privilégio de acesso a arquivos. A solução deve preservar autorização no servidor do consumidor e a identidade efetiva de leitura. Não distribuir dados, segredos ou o arquivo restrito dentro da biblioteca. Versão da biblioteca e revisão da fonte deverão ser verificadas separadamente.

Web app central: executar como implantador não equivale a identificar o solicitante. Session.getActiveUser().getEmail() pode retornar vazio; getEffectiveUser() informa a autoridade de execução. Mesmo domínio não constitui autorização. Uma identidade efetiva do proprietário com leitura positiva não demonstra que o usuário solicitante tem acesso legítimo à fonte. Não usar e-mail enviado pelo cliente, propriedade de contexto declarada no corpo ou token local como comprovação de identidade. Não abrir acesso anônimo.

scripts.run não é a primeira opção: exige executável de API, OAuth com escopos pertinentes e projeto Cloud padrão comum; a documentação informa que não funciona com contas de serviço. Não migrar os consumidores para projeto Cloud compartilhado neste ensaio. Manter BigQuery como camada analítica separada. Se biblioteca e web app não forem adequados, discutir serviço autenticado e custo em decisão própria.

Fontes oficiais consultadas em 11/12/2026:
- https://developers.google.com/apps-script/guides/libraries
- https://developers.google.com/apps-script/guides/web
- https://developers.google.com/apps-script/reference/base/session
- https://developers.google.com/apps-script/api/how-tos/execute
- https://developers.google.com/apps-script/reference/drive/drive-app
- https://developers.google.com/apps-script/guides/services/authorization
- https://developers.google.com/apps-script/concepts/scopes

## Sonda preparada

prototypes/google_probe/IdentityProbe.gs é código experimental de leitura, não biblioteca de autorização ou endpoint. A função motorV55Probe não recebe argumentos, consulta identidades do runtime, compara com contas de teste esperadas configuradas privadamente pelo operador e informa somente estados booleanos, marcador e veredito. Não retorna e-mails, IDs, tokens, dados do arquivo nem mensagem de exceção. Ausência de identidade/configuração ou divergência interrompe a leitura. O modo identity_only não invoca DriveApp em execução; o modo synthetic_marker tenta ler um único arquivo fictício previamente autorizado, com MIME text/plain e tamanho esperado, compara o conteúdo a uma constante ASCII de 26 caracteres (MOTOR_PEDAGOGICO_PROBE_V55, sem quebra de linha). Um erro de leitura não identifica por si só a causa (permissão, escopo, inexistência ou indisponibilidade). Uma leitura positiva não homologa a arquitetura nem autoriza importar a biblioteca real.

Configuração privada, apenas em laboratório sintético disponível e com autorização específica:
- MOTOR_PROBE_EXPECTED_ACTIVE: conta esperada para aquela execução de teste.
- MOTOR_PROBE_EXPECTED_EFFECTIVE: conta sob cuja autoridade se espera executar.
- MOTOR_PROBE_MODE: identity_only ou synthetic_marker.
- MOTOR_PROBE_MARKER_ID: ID de um marcador sintético autorizado, nunca um documento real.

Essas propriedades são configuração de diagnóstico; não constituem uma ACL ou credencial. Mesmo em identity_only, a detecção estática de escopos pode encontrar DriveApp no arquivo. Antes de inserir a fonte no editor, conferir manifesto, escopos e consentimentos; não aumentar escopos nem aceitar consentimento sem autorização. Se não houver escopo de leitura já autorizado, manter a sonda fora do projeto; a parte de identidade poderá ser isolada sem chamadas DriveApp em nova revisão validada. Os escopos candidatos para a sonda são userinfo.email e, para a leitura, drive.readonly; confirmar todos os métodos/manifesto efetivos. Não substituir manifestos existentes. Não adicionar doGet/doPost, acionadores ou funções ao frontend.

## Plano decisivo no Google

Identificar laboratório sintético existente, versão, forma de execução, acesso e projeto associado. Preservar backup e configuração privada. Se não houver laboratório isolado, marcador, contas de teste ou modo de execução já autorizado, parar na inspeção e pedir autorização delimitada para o que faltar; não criar ou alterar por rotina.

Registrar observação de identidade em execução de editor e, se já houver suporte autorizado, chamada pela biblioteca versionada ou pelo backend de laboratório (sem editar produto em homologação). Não presumir que o resultado do editor represente uma chamada entre scripts. Usar uma conta de teste com leitura autorizada e, se disponível sem mudar permissões, outra conta de teste sem acesso ao marcador. Em cada execução conferir identidades esperadas, forma de execução, versão e política de acesso do marcador em registros privados; não publicar valores. Testar conta não reconhecida, identidade vazia (se reproduzível), leitura positiva e leitura não confirmada/negada pelo Google, sem simular como resultado real. Confirmar que uma chamada sem vínculo autorizado é negada também no backend consumidor. Se houver divergência de identidades ou leitura privilegiada sob autoridade do proprietário, reavaliar arquitetura; não considerar resultado aprovado automaticamente. Testar revogação somente se houver autorização específica de mudança/reversão de permissão em laboratório e garantir preservação; sem isso, manter pendente. Comparar escopos, latência, quotas e versão somente no contexto efetivamente disponível. Reportar o que foi executado versus bloqueado.

## Evidência local

Node v22.16.0; executado node tests/google_probe.cjs: 15/15 testes aprovados com dublês de PropertiesService, Session e DriveApp em VM, incluindo identidades vazias/divergentes, identidades distintas esperadas, modo somente identidade, configuração inválida, arquivo de MIME/tamanho/conteúdo diferente, falha sanitizada e ausência de identificadores no retorno. Não executado Apps Script real, leitura Google por essa sonda, chamadas entre backends Google ou teste de permissões institucionais. SHA-256:
- prototypes/google_probe/IdentityProbe.gs: c5d3de0872060d4c76a930be66f8c3c4560e816426cb9d9f2a250dd3d1b98e1d
- tests/google_probe.cjs: a80a11eb3d007f57e151b411bf130d0a1dcc955fcf2776429fefc73a1f2b9654

A entrega é preparatória para execução autorizada no Antigravity; não repetir os testes Python/Node v0.54, não alterar consumidores ou criar serviço. O próximo marco depende de evidência institucional real. Mantidas 415 relações desativadas, origem/pareceres pendentes, Sandbox não configurado e publicação externa adiada. Sem nova licença, dados de estudantes, novos recursos, consentimentos, ampliação de acesso, faturamento, merge, implantação ou integração.
