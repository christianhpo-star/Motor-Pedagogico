# Situação — 2026-12-10

## Inicialização e retomada
O responsável criou o repositório público Motor-Pedagogico. A retomada conferiu a revisão main 95caaac5cb2cef6eaf5ae4cdf15e567826e489ac, com AGENTS.md, docs/PROJECT.md e docs/AI_WORKFLOW.md já existentes. O presente lote completa a documentação, política de exclusão e proposta de contrato de migração; não importa dados reais, não publica uma versão da biblioteca e não cria infraestrutura BigQuery.

## Auditoria local dos arquivos de origem
Leitura integral das abas relevantes dos arquivos de trabalho v0.2, v0.3, v0.4 e v0.9, em modo somente leitura. Os arquivos permanecem preservados.

| Conjunto | Registros | Verificação |
| --- | ---: | --- |
| Catálogo v0.2 / v0.9 | 526 | 526 códigos distintos; conjuntos idênticos |
| Biblioteca v0.9 | 475 | IDs e descritores distintos; todos pertencem ao catálogo; nenhuma proposta ativada |
| Fila de expansão | 51 | Complemento exato do catálogo (Arte 22, Educação Física 13, Inglês 16) |
| Revisão por etapa | 1822 | Nenhuma referência órfã ou divergência de código; todas desabilitadas |
| Referências | 44 | IDs distintos; campo DOI/URL preenchido; não implica verificação bibliográfica integral |
| Grafo v0.2 / v0.3 | 415 | Pares distintos, mesmos pares entre versões; sem órfãos; ordenação topológica completa de 526 nós; 0 alertas ativos |
| Instrumentos | 132 | 3484 posições únicas instrumento/posição; 1591 códigos de item; nenhum descritor órfão |
| CRMG v0.2 | 1441 | 1404 chaves lógicas distintas (descritor, componente, etapa de origem, código CRMG); 37 ocorrências adicionais |
| CRMG v0.9 (subconjunto da biblioteca) | 1272 | 1235 chaves lógicas distintas; todas presentes na v0.2; preservar as ocorrências |
| Aplicabilidade v0.3 | 702 | Contagem de linhas |
| Afinidades CRMG v0.2 | 242 | Contagem de linhas |

O resultado confirma integridade estrutural nos critérios explicitados. Não comprova validade psicométrica, direitos de redistribuição, adequação didática nem efetividade em sala. Testes anteriores são sintéticos e não foram reexecutados nesta etapa.

## Próximos marcos
- [x] Confirmar repositório, visibilidade e retomada.
- [x] Reconciliar contagens, códigos, relações e referências dos arquivos de origem.
- [x] Registrar proposta de migração com segregação de dados públicos e restritos.
- [ ] Aprovar licença, escopo de publicação e campos redistribuíveis.
- [ ] Implementar exportador determinístico e validação com dados fictícios.
- [ ] Exportar projeção autorizada, com manifesto, hashes e reconciliação.
- [ ] Completar 51 propostas (Arte, Educação Física, Inglês), priorizando estudos recentes sobre Minas.
- [ ] Revisar referências e as 415 relações candidatas.
- [ ] Aprovar arquitetura, região, permissões e orçamento do BigQuery antes de criar tabelas.
- [ ] Calibrar modelos em ambiente autorizado.
- [ ] Integrar sistemas consumidores mediante contratos e autorização.

O registro de desenvolvimento é público. Nomes de estudantes, gabaritos de aplicação, documentos restritos, planilhas brutas, dados identificáveis, credenciais e identificadores de acesso não devem ser commitados.
