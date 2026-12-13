# Fonte canônica candidata — v0.59

## Escopo

Base f281195ba3afffeb4314761ea146fb32c32a9774. Em 12/12/2026 o responsável autorizou continuar a preparação local do Motor. O lote concretiza a próxima etapa da v0.58: fonte sintética congelada, integridade e ingestão validada em memória, sem escolha de armazenamento, concessão de acesso ou implantação. Não consultar, exportar ou distribuir a biblioteca pedagógica real. Preservar os ensaios institucionais v1/v5, marcador e consumidores A/B. Não criar recursos, serviços faturáveis ou projetos.

## Contrato de snapshot experimental

prototypes/google_query/snapshot.synthetic.json contém exatamente 19.779 bytes ASCII (subconjunto de UTF-8), sem BOM ou quebra de linha. Reproduzível a partir de Fixture.gs v0.58 por motorV59FixtureText_. 30 descritores inventados e 60 contextos, sete campos de cada proposta. Schema 1.0-synthetic, edição 2026, biblioteca v11, revisão SYN-v11-r1. Esses valores são de ensaio, não catálogo curricular real ou versão da biblioteca restrita. Ordenação por chave descritor/etapa. JSON canônico com chaves dos objetos ordenadas, sem espaços de formatação, números inteiros; ordem de arrays preservada. Não adotar como padrão universal de JSON ou formato de textos reais.

SnapshotPin.gs: pin independente fixado no código de ensaio com schema, edição, biblioteca, revisão, contagens, bytes e SHA-256. SHA-256 esperado: 7e129e84779f330236458ee0241293b3e3f352836d022acd1d8a7210ae8a2673. Nenhuma aceitação de digest ou revisão autoafirmados pelo arquivo ou pelo corpo de consulta. Hash verifica igualdade com bytes esperados, não autenticidade independente, direitos, qualidade pedagógica ou autorização. O pin deve vir de configuração confiável estabelecida fora da entrada, com governança e revisão própria antes de uso real. Quem controla o código/pin pode modificá-lo; Object.freeze não protege contra edição de fonte ou comprometimento do runtime.

Snapshot.gs:
- Confere formato do pin, limites experimentais de 2 MiB/5.000 contextos (não são quotas Google nem limites dimensionados para produção), tamanho e bytes ASCII, digest SHA-256 antes de parse.
- Rejeita JSON inválido, chaves duplicadas e representação não canônica por comparação integral com serialização determinística depois do parse e da validação de esquema.
- Exige campos exatos na raiz, linha e proposta; contagens, revisão, edição, valores SYN, chaves únicas em ordem e componente consistente por descritor. Não aceita campos de origem, estudantes, ativação ou permissões. Propostas têm sete campos; não pressupõe equivalência real entre etapas. Não infere integridade de uma fonte real a partir de contagens do ensaio.
- Congela snapshot, array, linhas e propostas para impedir mutação acidental em memória. Não há persistência, cache, leitura de Drive ou autenticação. Usa Utilities.computeDigest com SHA_256 e UTF_8 conforme https://developers.google.com/apps-script/reference/utilities/utilities e https://developers.google.com/apps-script/reference/utilities . No Node, dublê de Utilities chama SHA-256 real de node:crypto e converte bytes assinados; Apps Script real não executado.
- motorV59Query_ chama motorV58Simulate_ com provedor interno obrigatório que valida o texto contra o pin fixo. Query.gs recebeu apenas parâmetro opcional de provedor (default da versão anterior preservado) e troca da chamada direta da fixture. Na rota v0.59 não há fallback para fixture quando fonte ausente, inválida ou indisponível. Negação por padrão, contrato, contexto e revisão são verificados antes de consultar o provedor; falha retorna falha_temporaria sem proposta, não sem_proposta/sem_resultados. Ainda são escopos simulados, não autenticação. O autoteste público motorV59SyntheticSelfTest usa entradas fixas; não expõe pin configurável, conteúdo real, argumentos de autorização, endpoint ou novo manifesto. O arquivo JSON é referência de ensaio; no autoteste .gs os bytes são reproduzidos da fixture existente e verificados contra o pin. Não carregar JSON de forma implícita no Apps Script.

## Evidência local

Node 22.16.0, Python 3.13.5 e dependências existentes. Workspace temporário a partir dos arquivos recuperados; doze blobs de referência anteriores conferidos no Git (incluindo Query.gs antes da adaptação). Testes:
- node tests/google_snapshot.cjs: 27 grupos de verificações aprovados, incluindo integridade, contagem, duplicidade mesmo com digest recalculado para o teste, conflito de componente, campos extras, tipo e formato, imutabilidade, ausência/falha sem fallback, negação/versão sem acesso à fonte, recuperação e autotestes v58/v59.
- 544 comparações de respostas v59 com v58 (catálogo de três páginas, todos os 30 códigos fictícios e um desconhecido, quatro sessões e quatro contextos); 544/544 iguais e aceitas pelo guard v54. O autoteste v59 contém oito indicadores.
- Regressão necessária pela alteração de Query.gs: python -m unittest discover -s tests -p 'test_google_query_parity.py' -v. 2.399/2.399 vetores iguais ao Python v53, 1.808 respostas verificadas pelo guard, oito indicadores v58 e quatro verificações adicionais. Não repetidos ensaios Google v55/v56/v57 ou suíte histórica completa.

SHA-256 das seis fontes testadas:
- Query.gs: 771de4117ddcf5d60daadcd1b839a623e605af7718b1363862866690223a654e
- Snapshot.gs: 9f09a10cc67bb5ba610f922473d58900290c135d10b0fd3b463dacf5c5a27e00
- SnapshotPin.gs: fc45285dc088a4692ca50c2c62e401efb842bd0bd5c7d69a6a21d3239ccccd72
- SnapshotTest.gs: 4880bca4016bb64886aa83bab23ca58f110d24098f24d67cc35ae3292c862cc3
- snapshot.synthetic.json: 7e129e84779f330236458ee0241293b3e3f352836d022acd1d8a7210ae8a2673
- tests/google_snapshot.cjs: eb3a8de94392eaf007190ef34447a463706c608d7a5cdbe5a0e1f4bb28e486f6

## Limites e próxima decisão

A fonte validada é inteiramente fictícia. ASCII, valores SYN e limites de tamanho são escolhas deliberadas deste ensaio; a futura fonte portuguesa real exige definição de encoding/canonicalização, projeção permitida, revisão e validação de conteúdo próprias. Nenhum conversor da biblioteca real foi executado. A concessão por consumidor/usuário, contexto, linha/campo, expiração/revogação, identidade nos modos reais e proteção do pin continuam pendentes. O isolamento v57 é funcional apenas no cenário B-A-B observado. Não reutilizar a exceção textual HTTP do marcador como contrato de download de produção.

Próxima v0.60 candidata: separar concessão contextual explícita do corpo da consulta, testar política sintética de negação, expiração e revogação sem presumir credenciais ou aceitar papéis declarados pelo navegador; planejar configuração de identidade estabelecida no servidor. Depois, homologar v58-v60 em laboratório Google isolado somente com autorização específica. Manter arquivo canônico real único e privado, sem replicação escolar. Nenhuma alteração em DGE-PRA ou Conselho Ágil, recursos, permissões, dados escolares, ativação das 415 relações, Sandbox, merge, release ou deploy. Sem mudança dos cinco de onze marcos originais ou seis de sete etapas da frente de integração.
