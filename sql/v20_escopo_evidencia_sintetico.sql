-- Synthetic evidence-scope checks; no real student data.
WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('formula_fornecida' AS caso,'elaborar' AS objetivo,'fornecida' AS condicao,'textual' AS evidencia,TRUE AS suporte_ok,FALSE AS ambiguidade,TRUE AS criterio_ok,'COMPLEMENTAR_COM_TAREFA_AUTONOMA' AS esperado),
 ('conceito_fornecido','elaborar','fornecida','textual',TRUE,FALSE,TRUE,'COMPLEMENTAR_COM_TAREFA_AUTONOMA'),
 ('condicao_desconhecida','elaborar',NULL,'textual',TRUE,FALSE,TRUE,'REVISAR_CONDICAO'),
 ('regras_reconhecidas','reconhecer','fornecida','textual',TRUE,FALSE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('gesto_em_foto','executar','nao_fornecida','visual',TRUE,FALSE,TRUE,'COMPLEMENTAR_COM_PRATICA_ACESSIVEL'),
 ('producao_observada','executar','nao_fornecida','producao',TRUE,FALSE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('elaboracao_autonoma','elaborar','nao_fornecida','producao',TRUE,FALSE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('suporte_ausente','reconhecer','fornecida','visual',FALSE,FALSE,TRUE,'REVISAR_SUPORTE'),
 ('foto_ambigua','reconhecer','nao_fornecida','visual',TRUE,TRUE,TRUE,'REVISAR_ITEM'),
 ('ambiguidade_nula','reconhecer','fornecida','textual',TRUE,NULL,TRUE,'REVISAR_ITEM'),
 ('indicador_saude','diagnosticar','fornecida','indicador',TRUE,FALSE,TRUE,'FORA_DO_ESCOPO'),
 ('criterio_pendente','executar','nao_fornecida','producao',TRUE,FALSE,FALSE,'REVISAR_CRITERIO')
 ])
), decision AS (
 SELECT *,CASE
 WHEN objetivo='diagnosticar' THEN 'FORA_DO_ESCOPO'
 WHEN suporte_ok IS NOT TRUE THEN 'REVISAR_SUPORTE'
 WHEN ambiguidade IS NOT FALSE THEN 'REVISAR_ITEM'
 WHEN criterio_ok IS NOT TRUE THEN 'REVISAR_CRITERIO'
 WHEN objetivo IS NULL OR objetivo NOT IN ('elaborar','reconhecer','executar') OR condicao IS NULL OR condicao NOT IN ('fornecida','nao_fornecida') OR evidencia IS NULL OR evidencia NOT IN ('textual','visual','producao') THEN 'REVISAR_CONDICAO'
 WHEN objetivo='elaborar' AND condicao='fornecida' THEN 'COMPLEMENTAR_COM_TAREFA_AUTONOMA'
 WHEN objetivo='executar' AND evidencia<>'producao' THEN 'COMPLEMENTAR_COM_PRATICA_ACESSIVEL'
 ELSE 'EVIDENCIA_DESCRITIVA' END AS resultado
 FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,FALSE AS dominio_comprovado,FALSE AS diagnostico_clinico,FALSE AS aprovado_q,FALSE AS ativar FROM decision ORDER BY caso
