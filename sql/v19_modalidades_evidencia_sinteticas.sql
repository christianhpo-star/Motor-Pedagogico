-- Synthetic checks: evidence modality is contextual, never proof of mastery.
WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('resposta_textual_pratica' AS caso,'pratica' AS objetivo,'textual' AS evidencia,TRUE AS leitura_completa,TRUE AS contexto_ok,TRUE AS criterio_revisado,'COMPLEMENTAR_COM_OBSERVACAO' AS esperado),
 ('texto_declarativo','declarativo','textual',TRUE,TRUE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('imagem_percepcao','percepcao','visual',TRUE,TRUE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('execucao_observada','pratica','observacao',TRUE,TRUE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('transferencia_inedita','transferencia','tarefa_inedita',TRUE,TRUE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('transferencia_repetida','transferencia','textual',TRUE,TRUE,TRUE,'COMPLEMENTAR_COM_NOVA_TAREFA'),
 ('suporte_parcial','percepcao','visual',FALSE,TRUE,TRUE,'REVISAR_SUPORTE'),
 ('suporte_nulo','percepcao','visual',NULL,TRUE,TRUE,'REVISAR_SUPORTE'),
 ('contexto_inadequado','pratica','observacao',TRUE,FALSE,TRUE,'REVISAR_CONTEXTO'),
 ('criterio_pendente','pratica','observacao',TRUE,TRUE,FALSE,'REVISAR_CRITERIO'),
 ('tipo_desconhecido','declarativo',NULL,TRUE,TRUE,TRUE,'REVISAR_TIPO'),
 ('percepcao_so_texto','percepcao','textual',TRUE,TRUE,TRUE,'COMPLEMENTAR_COM_PERCEPCAO')
 ])
), decision AS (
 SELECT *,CASE
 WHEN leitura_completa IS NOT TRUE THEN 'REVISAR_SUPORTE'
 WHEN contexto_ok IS NOT TRUE THEN 'REVISAR_CONTEXTO'
 WHEN criterio_revisado IS NOT TRUE THEN 'REVISAR_CRITERIO'
 WHEN objetivo IS NULL OR objetivo NOT IN ('declarativo','percepcao','pratica','transferencia') OR evidencia IS NULL OR evidencia NOT IN ('textual','visual','observacao','tarefa_inedita') THEN 'REVISAR_TIPO'
 WHEN objetivo='pratica' AND evidencia<>'observacao' THEN 'COMPLEMENTAR_COM_OBSERVACAO'
 WHEN objetivo='transferencia' AND evidencia<>'tarefa_inedita' THEN 'COMPLEMENTAR_COM_NOVA_TAREFA'
 WHEN objetivo='percepcao' AND evidencia NOT IN ('visual','observacao') THEN 'COMPLEMENTAR_COM_PERCEPCAO'
 ELSE 'EVIDENCIA_DESCRITIVA' END AS resultado FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,FALSE AS dominio_comprovado,FALSE AS aprovado_q,FALSE AS ativar FROM decision ORDER BY caso
