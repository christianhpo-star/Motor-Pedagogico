# Oficina de recomposição: consulta local — v0.52

## Consolidação
A entrega local v0.52, preparada no turno anterior em continuidade à v0.51, ainda não estava na PR #1. Reaberto o pacote de fontes e comparados os sete arquivos com os respectivos Git blob hashes; correspondência integral. Esta consolidação registra exatamente aquela versão testada, sem novos testes nesta etapa e sem promover o protótipo a ambiente de produção.

## Execução local autorizada
A demonstração com seis exemplos fictícios continua disponível em prototypes/recomposicao/index.html. Para o modo de consulta, em estação autorizada com Python 3.10+ e openpyxl já disponíveis, executar na raiz:

```sh
python -m tools.local_workshop --library "CAMINHO/MG_Biblioteca_Intervencoes_v11.xlsx"
```

Abrir o endereço local impresso no terminal; por padrão 127.0.0.1:8765. Ctrl+C encerra. A biblioteca não é distribuída no repositório. Usar apenas arquivo cujo acesso institucional esteja autorizado. O servidor experimental vincula-se exclusivamente a loopback, não deve ser encaminhado para rede/Internet, túnel ou proxy. Qualquer processo local capaz de acessar o listener pode obter o token da página: não é autenticação individual, autorização institucional ou isolamento multiusuário.

tools/local_workshop.py reaproveita Library e discover, expõe duas consultas POST locais v1 (catalog e detail) com campos estritos. Confere host, origem e token por processo, rejeita rotas/métodos não previstos, limita corpo, aplica no-store e CSP; não oferece gravação ou acesso a arquivos arbitrários. Retorna somente projeção explícita dos rascunhos, sem localizadores de origem. O transporte local_transport.js não envia os ajustes ao servidor. O catálogo é carregado em memória; filtro e paginação são da interface, não paginação do servidor. Identidade de consulta e de plano por descritor, componente e etapa; edição fixa 2026 e biblioteca v11. Sem inferência relacional, aplicação, aprovação ou ativação.

## Interação
Mantidas a composição e diretrizes Motion da v0.51. Carregamento e recuperação de falhas vinculados à consulta efetiva, cancelamento/descarte de respostas obsoletas, foco e retorno, seleção exata, ajustes separados por etapa, plano em memória perdido ao recarregar. A lista em tela ampla tem altura controlada, com paginação; adaptação a telas estreitas. Consulta de padrões Contrapelo v0.51 na mesma revisão de descoberta 2193d09d21d286690e57a3a5807cae8a17286ccc; v0.52 examinou progressiveRegion, contentSwap e filterReflow como referências conceituais. Nenhum ativo ou biblioteca de marca foi adotado.

## Evidência anterior preservada
Relatório da rodada v0.52: 13 testes novos de acesso e consulta e 16 de regressão focais aprovados; 1990 consultas de detalhe realizadas pelo servidor HTTP local com a biblioteca v0.11, sem alterar o XLSX. QA Chromium em 1440, 320, 390 e 768 px, com dados fictícios e ponte de teste para o backend HTTP efetivamente executado: falha e recuperação, paginação, troca rápida, descarte de respostas tardias, estados de acesso negado, ajustes preservados, foco e reduced motion. A navegação direta HTTP do navegador e a aplicação efetiva da CSP não foram verificadas pelo harness (restrição do ambiente). A ponte e injeção de falhas pertencem somente a tests/browser/qa_local_workshop.py. Não declarar teste E2E direto, homologação de segurança ou conformidade WCAG. Os sete blobs consolidados são os mesmos do pacote de fontes registrado. Não repetir testes já válidos sem mudança no escopo.

## Limites e próximo passo
A consulta local está separada do contrato de consumo institucional. Preparar contrato mínimo versionado, identidade autenticada e autorização no backend do futuro ambiente, escopo de dados, revisão docente, tratamento de indisponibilidade e isolamento entre consumidores. A integração não deve transmitir registros de estudantes nem copiar a biblioteca para cada produto. Nenhum acesso novo, serviço externo, persistência, distribuição real, alteração de grafo ou Q, aprovação de atividade, integração, merge ou implantação. Originais e Sandbox permanecem pendentes. Publicação externa adiada.
