# Motor de consultas candidato para Apps Script — v0.58

## Escopo autorizado

Base f6dd3f36e12c6a5abff220474c3daa02a1de5c81. Em 12/12/2026, após o PASS funcional A/B registrado no comentário 7659861842 da PR #1, o responsável autorizou continuar a preparação do motor de consultas nesta conversa. Escopo: portar a lógica sintética v0.53 para JavaScript compatível em princípio com Apps Script V8 e medir equivalência local. Não é homologação da arquitetura definitiva, autenticação, transporte, concessão de acesso, versão Google, produção ou integração com consumidores. Preservar v1/v5, marcador e laboratórios; não repetir ensaios de infraestrutura válidos. A v0.57 demonstrou acesso funcional por aplicação no contexto testado, não permissão de leitura da biblioteca pedagógica ou isolamento multiusuário.

## Implementação

- prototypes/google_query/Fixture.gs: espelho exclusivamente fictício da fixture v0.53, 30 descritores e 60 contextos, sete campos de proposta; snapshot independente a cada chamada, revisão SYN-v11-r1. Não é uma segunda fonte operacional.
- prototypes/google_query/Query.gs: função interna motorV58Simulate_ para catálogo e detalhe com contrato 1.0-candidate. Conserva ordem de validação, esquema exato, escopos fictícios, negação por padrão, estado de sessão expirada simulado, edição e contexto exatos, revisão obrigatória no detalhe e na continuação, ordenação estável, páginas de 25, projeção mínima e distinção entre ausência e falha temporária. Nunca retorna localizadores, IDs de atividade, dados escolares, identidade ou exceções. Todos os envelopes mantêm requer_revisao_docente=true, aplicar=false, ativar=false e inferencia_relacional=false.
- prototypes/google_query/SelfTest.gs: única função pública nova motorV58SyntheticSelfTest(), sem parâmetros, entradas fixas, retorno de oito indicadores sintéticos. Funções auxiliares têm sufixo _. Nenhum endpoint, serviço Google, Drive, sessão real, configuração, arquivo de manifesto, storage, cache, escrita ou nova permissão. Não disponibilizar como API de autorização. O argumento simulatedSession é uma etiqueta do ensaio, não uma credencial, e os dois escopos fictícios não são papéis reais.
- tests/google_query_parity.cjs: executa as fontes .gs sem alterações em VM Node e reutiliza o validador de respostas v0.54 quando a entrada é aceita por checkRequest. Verifica não mutação do pedido, independência de retorno, falha de fonte sanitizada, rejeição de revisão inconsistente e recuperação.
- tests/test_google_query_parity.py: gera vetores determinísticos, obtém respostas executando simulate do Python v0.53 e compara objetos JSON canônicos com respostas do JavaScript. Cobertura do catálogo e detalhe por contexto, escopos, entradas negativas, campos extras/ausentes, tipos, limites, chaves especiais, caracteres não permitidos e precedência. Não usa arquivo de respostas fabricado.

A paridade é restrita aos vetores JSON e à representação interoperável de inteiros. JavaScript representa números com Number: 2026 e 2026.0 não são distinguíveis após parse, ao contrário do tipo int estrito de Python. Inteiros fora do intervalo seguro também não têm representação exata em JavaScript. A definição de um transporte real deve tratar essas diferenças; não afirmar equivalência para qualquer valor Python, acesso por objetos JavaScript arbitrários ou todas as entradas de rede. A fixture interna é confiável no ensaio; revisão e formato básico são conferidos, mas não há leitor de fonte externa, validação integral de snapshot externo, concessão por linha/campo, política de autorização real ou prova de segurança institucional.

## Evidência local

Python 3.13.5, Node 22.16.0, openpyxl 3.1.5, dependências existentes. Workspace temporário isolado recuperado das fontes anteriores; oito dependências/referências v0.53/v0.54 tiveram seus Git blob hashes conferidos antes da execução. Não reexecutada suíte histórica, não instalado pacote ou criado CI.

Comando:
`python -m unittest discover -s tests -p 'test_google_query_parity.py' -v`

PASS: 2.399/2.399 respostas canônicas idênticas entre Python e JavaScript. 1.808 respostas também aceitas pelo guard de consumo existente (as demais correspondem a pedidos que não passaram checkRequest; não são falhas de resposta). Oito indicadores do autoteste aprovados. Quatro verificações adicionais de resultado independente, falha sanitizada, revisão incorreta e recuperação aprovadas. Estado dos 2.399 vetores: acesso_negado 1532; consulta 12; consulta_invalida 240; contrato_incompativel 32; edicao_nao_suportada 6; rascunho_para_revisao_docente 82; sem_proposta 43; sem_resultados 9; sessao_expirada 425; versao_alterada 18. falha_temporaria exercitada separadamente por injeção. Nenhuma execução Apps Script real, chamada remota ou leitura de arquivo nesta rodada. Não confundir vetores comparados com número de testes unitários independentes ou habilidades reais.

SHA-256 das fontes testadas:
- Fixture.gs: eb9b576e3c4a4d1f9f3850d5e8a5b2fcb804e377cc2b811972567b7c51abecb7
- Query.gs: e8128669545283f0123c9535ff7d0ef1b939087e0296540dbbaf905c51541450
- SelfTest.gs: ebd7ecffbfb06b1f6738b3c1c495fd1be18d39ebcb16a3ce599060028aedf8e4
- tests/google_query_parity.cjs: 6f94910b9d07311738d4b2bbd96ed78ac57cc597e26898f3d588a2300d1488c0
- tests/test_google_query_parity.py: fbe99bd1ec4588e4b5a02784788e8f34967d7424699a4681cd1b10a307470f58

## Próximo marco, sem duplicar ensaios

Preparar a fronteira de fonte canônica: snapshot imutável, projeção explicitamente autorizada, esquema/duplicidade/integridade, revisão e digest, escopo do consumidor estabelecido no servidor, revogação e comportamento de erro sem fallback. Considerar alternativas de acesso: a biblioteca v5 não transfere autorização do Drive; cada aplicação autorizada terá de obter acesso válido à mesma fonte, ou usar camada de serviço independente com autenticação apropriada. Não replicar a base pedagógica em cada escola. Não tratar o parsing de exceção HTTP do marcador como transporte definitivo. Decidir mecanismo real de leitura/transferência, escopos, formatos e hospedagem mediante autorização; direitos de distribuição real continuam adiados, não dispensados.

Quando houver uma versão candidata suficientemente completa, homologar os arquivos .gs no laboratório institucional isolado mediante autorização específica, preservando versões e implantação existentes. Reaproveitar o executor apenas para a etapa Google, com escopos mínimos e dados sintéticos. Verificar identidade nos modos reais, autorização contextual e isolamento entre usuários antes de conectar produtos. Não pedir consentimento Drive ou criar marcador novo para o autoteste puro. Não alterar DGE-PRA nem Conselho Ágil, não chamar o Motor de consulta em produção. Não há nova interface nesta rodada; Motion funcional continua requisito para futuras interfaces. Sem acesso a dados reais, alteração de ACL, recursos, faturamento, Sandbox, ativação das 415 relações, merge ou deploy. Permanecem 6/7 etapas da frente de integração com a qualificação de isolamento funcional do ensaio; cinco de onze marcos originais concluídos.
