# Aprovação inicial e ensaio de projeção — v0.48

## Decisão registrada

Em 11/12/2026, em resposta à consulta final da v0.47, o responsável respondeu afirmativamente à proposta de três decisões iniciais e solicitou encaminhamento ao Antigravity se os documentos fossem necessários. A autorização alcança:

- A: escolha de Apache-2.0 para código próprio com titularidade confirmada. Titularidade, contribuições e delimitação formal ainda precisam de conferência; nenhum LICENSE aplicado. Materiais pedagógicos e conteúdo de terceiros não recebem licença por esta decisão.
- B: desenho da projeção candidata de oito entidades e sua implementação/teste somente com fixtures. Não autoriza exportação real, redistribuição ou publicação.
- C: preparação de ambiente BigQuery Sandbox independente, sem faturamento, preferencialmente São Paulo. O projeto e as condições de acesso/região ainda não estão verificados; não se presume aprovação da arquitetura de produção.
- D: preparar solicitação para recuperar documentos oficiais pelo Antigravity. Não autoriza alteração de permissões, envio a revisores, coleta de dados pessoais ou pareceres fabricados.

O marco original de licenciamento e campos redistribuíveis continua incompleto porque a titularidade e os direitos por fonte ainda não foram confirmados. O marco de infraestrutura permanece incompleto até identificação do ambiente e verificação de região, acesso e ausência de faturamento. Não modificar a contagem histórica de 5/11.

## Implementação isolada

Novo módulo tools/synthetic_projection.py, preservando conversor interno, contratos, esquema de manifesto e dados de origem. FIELDS reproduz a lista candidata de oito entidades v0.47; DISCARD reconhece os campos internos existentes no normalizador sem projetá-los. Sete outras entidades normalizadas e dois snapshots não são projetados. Cada valor permitido fica restrito à convenção fictícia do ensaio, não à gramática de dados reais. O prefixo SYN não comprova origem sintética e não constitui controle de segurança. Não há leitor de arquivos, opção pública, conexão ou escrita de pacote real.

Permissões simuladas ligam a identidade da linha ao SHA-256 de sua serialização completa e ao conjunto exato de campos candidatos. Não são prova de direitos, assinatura ou autorização humana. Ausência de permissão retém a linha; dependentes também ficam retidos, inclusive em cadeia. Permissão desatualizada ou incompleta, entidade/campo desconhecido, duplicata, estado ativo, localizador não fictício, referência órfã ou inconsistência entre revisão e intervenção bloqueiam o ensaio. Versão curricular nula preservada. A saída produz bytes JSONL determinísticos em memória, manifesto com hashes e contagens (scope=synthetic, state=draft) e contagens internas de exclusão. O manifesto não é um ato de publicação. As flags de ativação e publicação permanecem falsas.

## Evidência de execução

Fixture de nove linhas candidatas nas oito entidades, com nove conjuntos deliberadamente excluídos. Com todas as permissões simuladas, nove linhas projetadas em oito arquivos em memória. Retirando a permissão de um descritor e de uma referência, quatro linhas passam; duas são retidas por ausência de permissão e três por dependência (relação, afinidade e evidência). Nenhuma permissão: zero linhas. Teste específico de retenção transitiva exclui intervenção e revisão quando seu descritor é retido. As fontes não são alteradas.

Python 3.13.5, biblioteca padrão. Em diretório temporário isolado:
- python -m unittest discover -s tests -v (somente a suíte focal) — 15/15.
- python -m tools.synthetic_projection — manifesto/contagens reproduzidos.
- SHA-256 tools/synthetic_projection.py: d5f6d94c87f440837ab685faf56dc9323c8ec3cb99a3d15ca311aca5b1866e8c.
- SHA-256 tests/test_synthetic_projection.py: 56c40666b67fffe1d0c2501ada814f6c557ba5c535755bf82373214ac94ad6b9.
- SHA-256 da saída de diagnóstico local result.json: c36311c4b4830e62144b60be5e0f7da435d217850dfa2dc3bc73eedc1828b9a5.

Não foi executada a suíte histórica, integração com arquivos reais do conversor, validação integral de segurança/privacidade, verificação jurídica ou BigQuery. A prova de conceito não implementa o cadastro real de direitos nem o exportador definitivo. Não inferir segurança de dados reais a partir dos testes.

## Encaminhamento documental

Reaberta a fila v0.33 no Drive, arquivo preservado e SHA-256 conferido com o registro histórico. A seleção inicial de 32 páginas de questão abrange 12 cadernos. Preparar handoff privado para Antigravity com a seleção exata, recuperação dos cadernos integrais e seus suportes no painel oficial autorizado, preservação dos originais, manifesto de proveniência e hashes. Não publicar códigos de caderno, localizadores restritos ou enunciados neste documento público. Não repetir as análises v0.29–v0.42. Guardar a evidência de acesso e assinalar documentos ausentes ou cópias não autenticadas; nenhuma autenticação concluída nesta etapa.

Próximas ações: obter documentos pelo ambiente autorizado do responsável; confirmar titularidade e escopo de licença antes de aplicá-la; identificar/configurar projeto Sandbox separado no console e verificar suas condições sem associar faturamento; revisar os direitos dos registros reais antes de discutir exportador definitivo. Mantidos 415 pares desativados (68 no piloto e 347 externos), nenhum Q aprovado, parecer ou aplicação. Sem merge, publicação de dados, recurso novo, faturamento ou integração.
