# Ensaio de transporte central e alternativas de hospedagem — v0.54

## Escopo
Continuidade da PR #1, base 13274fa8bccbf63a561cd062849fe43013aafc01. O responsável autorizou prosseguir na preparação da camada de consulta central. A arquitetura de produção, autenticação, compartilhamentos, hospedagem, orçamento e integração real continuam a exigir aprovação específica. Não alterar os consumidores, seus laboratórios ou implantação. A revisão v0.53 permanece intacta; não usar o servidor da Oficina local como endpoint remoto.

## Comunicação experimental executada

Implementado tools/central_transport.py, servidor de ensaio HTTP em porta efêmera exclusivamente no loopback IPv4. Reutiliza simulate da v0.53 sem copiar regras pedagógicas. Só atende duas rotas POST de catálogo e detalhe, somente sobre a fixture da v0.53. Sem leitor de biblioteca real, rota de emissão de credencial, operação de escrita, CORS, persistência ou serviço externo. Não publicar o listener, encaminhar porta, nem usar o harness como autenticação de produção.

O executor de teste emite capacidades aleatórias temporárias em memória vinculadas a escopos simulados, nunca derivadas de campos do pedido. Testa expiração e revogação em consultas subsequentes. Não implementa identidade institucional, gestão de contas, segurança entre processos locais, TLS, revogação de conteúdo já entregue ou proteção contra todos os ataques. Rejeita host inesperado, contexto de navegador, cabeçalhos de autorização duplicados, rotas/métodos desconhecidos, corpo acima de 4096 bytes, JSON malformado, chaves duplicadas e constantes não finitas; erros não incluem valores do pedido ou exceções. Respostas com no-store e sem logs de conteúdo/tokens.

| Estado candidato | Código HTTP no ensaio |
| --- | ---: |
| consulta, rascunho_para_revisao_docente, sem_resultados, sem_proposta | 200 |
| consulta_invalida, edicao_nao_suportada | 400 |
| sessao_expirada | 401 |
| acesso_negado | 403 |
| contrato_incompativel, versao_alterada | 409 |
| falha_temporaria | 503 |

Erros de transporte próprios incluem 404, 405, 413 e 415, com envelope de consulta inválida. O contrato de transporte não está homologado. Ausência de proposta não equivale a falha de serviço.

prototypes/consumer_bridge/client.cjs: validação defensiva de respostas no lado consumidor, sem rede ou credenciais. Confere contrato, flags falsas, contexto solicitado, revisão da biblioteca, campos permitidos, paginação, ordem/duplicidade de descritores, texto fictício e consistência de estado/código HTTP. Rejeita respostas incompatíveis sem usá-las no registro local. O módulo foi exercitado em Node, não em Apps Script. Para transporte real, adaptar com API e runtime homologados; validar também identidade, permissões, TLS, limites, revogação, política de logs e semântica de erros. O módulo não salva ações, não implementa formulário ou cache e não é uma biblioteca de produção.

## Evidência de testes

Python 3.13.5, Node 22.16.0, openpyxl 3.1.5 já disponível. Workspace temporário isolado com dependências da v0.53 verificadas pelos Git blob hashes. Nenhuma instalação de dependência ou CI nova.
- python -m unittest discover -s tests -v (workspace focal): 24/24, nove testes novos de transporte e 15 regressões v0.53.
- node --check prototypes/consumer_bridge/client.cjs e node --check tests/consumer_bridge_wire.cjs: aprovados.
- python -m tests.run_consumer_bridge: cliente Node efetuou sete chamadas HTTP ao servidor Python em execução, incluindo duas páginas (25 + 1), mesma proposta no contexto comum, acesso negado, ausência de proposta e revisão divergente. Dez verificações negativas adicionais de requisição/resposta alterada aprovadas. Processo local encerrado após o teste.
- Os testes de transporte conferiram também host/origem, token desconhecido, revogação, expiração, falta de rota de escrita/emissão, respostas sem cache, erro sanitizado, rejeição de corpo excessivo e JSON inválido. Todos os dados eram sintéticos. Não executada a suíte integral histórica, Apps Script real, navegador, BigQuery ou teste de segurança externo.

SHA-256 das fontes testadas:
- tools/central_transport.py: 45d4b493049582c3e6ee92736b42db7a52983069ecab4dbe8e69cefd320d3d31
- prototypes/consumer_bridge/client.cjs: 7cf3e89f91179e0291fa2a735f15c0fafc3ca6d42bb2d0368963c5225550556d
- tests/test_central_transport.py: dd8e1301f36bfce9d20cbc9741b49da2ff67c0a162a475512598b8e39aae1161
- tests/consumer_bridge_wire.cjs: 4820b72c91510ab1c93b062bd3a1822d82d79f6265b30bf665939c7fa172ffb4
- tests/run_consumer_bridge.py: 4a0f14cab50fb4c268d5ad59a6e93ff0ff6037d9a57f45ff227464549fe25a2c

## Alternativas para decisão de hospedagem

A consulta direta à biblioteca não exige BigQuery; preservar a camada analítica separada. A plataforma de consulta precisa servir os backends dos consumidores, não navegadores diretamente. Comparação com documentação oficial consultada em 11/12/2026:

| Alternativa | Vantagem | Condição e limite |
| --- | --- | --- |
| Apps Script central, acesso institucional controlado | Alinha-se à stack dos consumidores, potencialmente sem contratação adicional | Confirmar modo de execução, identidade verificável entre scripts, política do domínio, escopos, limites e latência. Executar como proprietário não identifica automaticamente o solicitante. Não abrir como anônimo. |
| Biblioteca Apps Script versionada + referência privada central | Reaproveitar código e uma fonte de dados canônica, sem servidor Python externo | Exige acesso à biblioteca e versão fixada. Verificar identidade de execução e compartilhamento da fonte; acesso de leitura da biblioteca de código não deve expor conteúdo restrito. Não distribuir cópias de dados ou credenciais aos consumidores. |
| Serviço Python HTTPS autenticado (ex.: Cloud Run) | Reuso direto da implementação Python, fronteira independente, controle do transporte | Requer projeto/identidades, autorização de implantação, autenticação entre serviços, custos e limites; franquia gratuita não garante custo zero. Verificar viabilidade de tokens com audiência e permissões adequadas nos consumidores. |
| Pacote privado imutável por versão, leitura controlada | Pode evitar servidor de consulta dedicado | Conferir direitos de acesso, integridade, atualização e revogação; não colocar pacote em bundle público, nem copiar a fonte para cada escola. |

Recomendação candidata: investigar primeiro execução institucional central em Apps Script, preferindo uma única fonte privada versionada e código compartilhado, por compatibilidade e ausência de contratação adicional pretendida. Não escolher entre web app e biblioteca sem verificar identidade de execução, escopos e acesso real. Não inferir que a aprovação do Sandbox autoriza hospedagem Apps Script, novas implantações, compartilhamentos ou Cloud Run. Se a opção institucional não oferecer identidade e isolamento adequados, avaliar serviço Python autenticado e custo mediante decisão própria. Não contornar autenticação ou mover credenciais para o navegador.

Fontes oficiais:
- https://developers.google.com/apps-script/guides/web
- https://developers.google.com/apps-script/guides/libraries
- https://developers.google.com/apps-script/guides/services/quotas
- https://docs.cloud.google.com/run/docs/authenticating/service-to-service
- https://cloud.google.com/run/pricing

## Próxima ação decisiva
Aprovar investigação da opção institucional e verificar em ambiente autorizado, com dados inteiramente sintéticos, identidade de execução e possibilidade de consulta entre backends. Reutilizar laboratórios existentes e preservar suas versões; não alterar DGE-PRA ou Conselho Ágil enquanto as atualizações atuais estiverem em validação. Se for necessária uma nova implantação central, solicitar autorização específica, não criar por rotina. Somente depois decidir transporte, autorização e contrato definitivos. Manter rascunho docente, ação manual, retorno ao contexto e Motion funcional da Oficina; nenhuma alteração visual nesta rodada. Não transformar 415 relações candidatas em recomendações validadas. Originais, pareceres e Sandbox seguem pendentes da evidência autorizada. Publicação externa adiada. Sem novo original, calibração, Q aprovada, dados de estudantes, criação de recursos, custos, permissões alteradas, merge, implantação ou integração real.
