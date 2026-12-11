# Migração da biblioteca — proposta v0.1

## Estratégia
Usar GitHub como fonte versionada de conhecimento publicável, mantendo documentos oficiais e arquivos de trabalho no Drive autorizado. BigQuery será a camada analítica, não a origem editorial. Nenhum arquivo de origem será excluído ou alterado por esta migração.

## Fontes canônicas por domínio
| Domínio | Versão de origem | Tratamento |
| --- | --- | --- |
| Descritores | v0.2 e v0.9 | Reconciliar código, componente, etapa e edição; preservar origem e natureza da descrição. Não confundir síntese com transcrição oficial. |
| Instrumentos, itens e posições | v0.2 | Chaves distintas por edição, instrumento e item; guardar mapa completo somente em ambiente autorizado. Não presumir posição = H. |
| Relações e afinidades | v0.2; aplicabilidade v0.3 | Preservar relações dirigidas e afinidades não dirigidas separadamente; hipóteses permanecem desativadas. |
| Intervenções e revisão por etapa | v0.9 | Preservar IDs, redação autoral e status. Revisão é específica à etapa/modalidade. |
| Referências e evidências | v0.9 (inclui v0.7–v0.9) | Metadados bibliográficos e sínteses autorais; verificar URL e método, sem copiar obras. |
| Regras e testes | v0.3, v0.4, v0.9 | Registrar versão, SQL, cenário sintético, saída esperada e executada, limite e custo observado. |

## Evitar perda de proveniência
O catálogo usa códigos de 2026; a chave normalizada deve incluir edição/fonte e escopo, não supor que o código sozinho seja estável entre anos. Os vínculos CRMG têm uma identidade lógica (descritor, componente, etapa, código curricular e versão curricular) e uma ou mais ocorrências documentais. Na auditoria v0.2, 1441 registros produziram 1404 chaves provisórias; na v0.9, 1272 produziram 1235. Essa diferença de 37 ocorrências não deve ser descartada. Distinguir normalização de etapa/modalidade e rótulo de origem. Não colapsar EJA e ensino regular.

## Separação por destino
- GitHub: metadados e links públicos, sínteses e materiais autorais autorizados, hipóteses e código, exemplos sintéticos; nenhum resultado real.
- Drive autorizado: originais, documentação não redistribuível, planilhas completas e fontes com controle de acesso.
- BigQuery institucional autorizado (futuro): tabelas de referência, análises e dados cuja transferência e uso estejam aprovados. Segregar referências de dados educacionais; não tornar datasets públicos por herança do repositório.

## Fases e critérios de aceite
1. Congelar e inventariar fontes; registrar versão e hash no manifesto interno. Auditoria estrutural inicial concluída em docs/STATUS.md.
2. Aprovar contrato, direitos/licença e lista de campos permitidos. Campos desconhecidos devem bloquear exportação pública por padrão.
3. Criar exportador determinístico local; produzir pacote separado do original em UTF-8, com tabelas CSV ou JSONL e manifesto. Não publicar XLSX ou PDF.
4. Verificar chaves, duplicatas, referências, cobertura, preservação de textos autorizados, rastreabilidade e contagens por etapa. Verificar que todas as relações e atividades pendentes estão desativadas.
5. Testar projeção pública com fixtures sintéticas, incluindo campos inesperados, URLs restritas e registros não autorizados. Revisão humana de direitos e privacidade é obrigatória; filtros automáticos não garantem anonimização.
6. Após aprovação específica, criar PR com somente a projeção autorizada. Conferir diff e hashes; não efetuar merge ou publicação de release automaticamente.
7. Após aprovação de custos e ambiente, carregar tabelas de referência no BigQuery e validar equivalência com o pacote. Não carregar dados reais neste marco.

## Critérios de continuidade
As contagens históricas (526 descritores, 475 propostas, 415 relações) são ponto de partida reconciliado, não quotas. Revisões devem preservar IDs e explicar inclusões, exclusões e alterações sem forçar 100% de vínculos.
