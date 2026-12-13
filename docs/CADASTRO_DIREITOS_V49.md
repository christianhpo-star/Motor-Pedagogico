# Cadastro de revisão de direitos — v0.49

## Escopo e fontes

Continuidade da PR #1 na revisão a9b28780030e59f12a6ef0e5de7e3d2c28a59996. A aprovação v0.48 permanece delimitada: Apache-2.0 condicionada à titularidade; implementação da projeção somente sintética; preparação de Sandbox isolado sem faturamento. Esta rodada realiza inventário interno de proveniência e direitos pendentes, não uma exportação real da projeção, decisão jurídica ou autorização de publicação.

Foram reabertos no Drive os três arquivos de trabalho que alimentam as oito entidades candidatas: v0.2, v0.3 e v0.11. A v0.4 não foi encontrada na pasta consultada; não é utilizada pelas oito entidades na normalização inspecionada. Não declarar reexecução do conversor integral, que exige a v0.4 e demais tabelas. As três fontes são planilhas de trabalho do projeto, não cadernos originais autenticados. SHA-256 calculados nesta aquisição e conferidos após leitura, sem reivindicar comparação com um hash histórico ausente:

| Fonte | SHA-256 |
| --- | --- |
| MG_Coerencia_Pedagogica_v02.xlsx | 48f85b6f9b1a00a4026d22d7ea654da6f82dd576ffd8b10ed42e6a94e6e67285 |
| MG_Motor_Coerencia_v03.xlsx | 11c023a044315c3d84a918759b0e3590390e07c462be4f377e601cab952da805 |
| MG_Biblioteca_Intervencoes_v11.xlsx | 20808a5d4a2012417d16f90bca0a8292c4465b3f175e44dc5a661882174162d3 |

## Inventário interno

Conferidas as regras de identidade e vínculos de tools/normalize.py, tools/common.py e lista de campos de tools/synthetic_projection.py na revisão acima. Auditoria direcionada independente em Python/openpyxl, somente leitura, sem executar o conversor completo ou modificar seus contratos.

| Entidade candidata | Registros | Grupos de revisão |
| --- | ---: | ---: |
| descriptors | 526 | 1 |
| interventions | 526 | 5 |
| reviews | 1990 | 1 |
| prerequisites | 415 | 1 |
| curriculum_links | 1404 | 1 |
| affinities | 242 | 1 |
| references | 55 | 1 |
| evidence | 3670 | 8 |
| Total | 8828 | 19 |

Grupos organizados por entidade, versão/aba primária e, quando pertinente, tipo de evidência. As 1441 ocorrências curriculares de cada uma das versões v0.2 e v0.11 permanecem referenciadas; 1404 chaves lógicas, 37 ocorrências adicionais por versão. Não reduzir as ocorrências nem confundir os vínculos do índice científico com estudos independentes.

Cada ficha registra identidade candidata derivada da regra do normalizador, campos candidatos por grupo, localizadores de origem internos (versão, aba, linha), hash de cabeçalhos e valores da linha fonte, hash dos arquivos de origem, revisão do código, fingerprint de proveniência e dependências. A ficha de grupo contém campos de titularidade, base de redistribuição, evidência, atribuição pública, revisor, data e decisão, em branco/pendente. As fichas individuais têm decisão e autorização em branco, direitos confirmados, publicação autorizada e ativação falsas. Fingerprint de proveniência não é hash da linha normalizada integral, assinatura, prova de autoria ou autorização. Eventual autorização real deverá ser vinculada à projeção exata, proveniência e revisão pertinente, com conferência humana de direitos e privacidade. Agrupar o trabalho não concede permissão em bloco.

## Conferências executadas

Reabertura integral das abas selecionadas, reset das dimensões, identificação dos cabeçalhos, rejeição de fórmulas e erros nas linhas selecionadas, preservação dos arquivos, unicidade das identidades e fingerprints, igualdade dos conjuntos de descritores entre v0.2 e v0.11, cobertura das 526 intervenções, correspondência das revisões, igualdade dos 415 pares entre v0.2 e v0.3 e manutenção dos estados desativados, correspondência das multiplicidades das chaves curriculares entre v0.2 e v0.11, referências dos vínculos científicos e ausência de dependências órfãs no cadastro. Reabertura do JSON e reconciliação de 8828 fichas, 19 grupos e contagens. Não houve verificação jurídica, leitura integral das 55 referências, teste de segurança/privacidade, nova execução da suíte histórica ou consulta SQL.

Arquivo interno MG_Cadastro_Direitos_v49.json, 6981106 bytes, SHA-256 6f973a21a08f1394bee216da5ff95e1a72f7e0efe4a884ecb0021afa0f061c55, salvo no Drive institucional. Tamanho e hash conferidos após upload; metadados indicaram shared=false, sem alteração ou auditoria integral de permissões. Não versionar o arquivo ou localizadores internos no Git público. Zero registros com direitos confirmados, zero publicação autorizada e zero ativados.

## Situação dos bloqueios e próximas decisões

- Na listagem da pasta institucional nesta rodada não foi encontrado retorno da recuperação documental solicitada na v0.48. Não inferir inexistência de documentos em outras pastas ou conclusão do Antigravity.
- A listagem de metadados do BigQuery retornou os mesmos cinco projetos acessíveis, sem projeto identificado como Motor Pedagógico. Não acessar datasets de outros produtos, não criar recurso ou vincular faturamento. O conector não oferece criação de projeto; o responsável precisa identificar/configurar projeto independente no console e confirmar região, conta e ausência de faturamento.
- Priorizar revisão das 19 unidades de trabalho, começando pelos metadados de referência bibliográfica, catálogo e identificadores/vínculos curriculares. Esta ordem é proposta operacional, não declaração de que esses dados são redistribuíveis. Materiais de terceiros, autoria institucional, IDs derivados de localizadores e condições de uso precisam de avaliação específica. Confirmar titularidade do código antes de aplicar Apache-2.0. A decisão de cada fonte/grupo deve ser comprovada e eventuais exceções individuais registradas; não habilitar automaticamente as demais linhas.
- Manter a investigação pedagógica bloqueada na obtenção dos originais e pareceres independentes. Não repetir simulações ou triagens já concluídas sem pergunta nova.

Cinco de onze marcos originais concluídos. A escolha condicional de licença, o desenho da projeção e a preparação de Sandbox já foram aprovados na v0.48, mas os respectivos marcos integrais ainda não foram satisfeitos. Sem licença aplicada, exportação pública, dados reais de estudantes, novos recursos, custos, SQL, aprovação Q, ativação de relações, merge, publicação de dados ou integração com outros projetos.
