-- Synthetic protocol only: no real student or assessment data.
WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('plano_completo' AS caso,TRUE AS par_coerente,TRUE AS tarefas_distintas,TRUE AS suportes_distintos,TRUE AS criterio_base,TRUE AS criterio_alvo,TRUE AS acessibilidade_revisada,TRUE AS ordem_revisada,FALSE AS alerta_usado,'ENCAMINHAR_REVISAO' AS esperado),
 ('par_incoerente',FALSE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_VINCULO'),
 ('tarefa_repetida',TRUE,FALSE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_TAREFAS'),
 ('suporte_comum',TRUE,TRUE,FALSE,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_SUPORTES'),
 ('suporte_desconhecido',TRUE,TRUE,NULL,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_SUPORTES'),
 ('criterio_base_ausente',TRUE,TRUE,TRUE,FALSE,TRUE,TRUE,TRUE,FALSE,'REVISAR_CRITERIOS'),
 ('criterio_alvo_nulo',TRUE,TRUE,TRUE,TRUE,NULL,TRUE,TRUE,FALSE,'REVISAR_CRITERIOS'),
 ('acessibilidade_pendente',TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,FALSE,'REVISAR_ACESSIBILIDADE'),
 ('ordem_pendente',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,'REVISAR_ORDEM'),
 ('alerta_usado',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,'ISOLAR_ALERTA'),
 ('alerta_desconhecido',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,NULL,'ISOLAR_ALERTA'),
 ('vinculo_desconhecido',NULL,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_VINCULO')
 ])
), decision AS (
 SELECT *,CASE
 WHEN par_coerente IS NOT TRUE THEN 'REVISAR_VINCULO'
 WHEN alerta_usado IS NOT FALSE THEN 'ISOLAR_ALERTA'
 WHEN tarefas_distintas IS NOT TRUE THEN 'REVISAR_TAREFAS'
 WHEN suportes_distintos IS NOT TRUE THEN 'REVISAR_SUPORTES'
 WHEN criterio_base IS NOT TRUE OR criterio_alvo IS NOT TRUE THEN 'REVISAR_CRITERIOS'
 WHEN acessibilidade_revisada IS NOT TRUE THEN 'REVISAR_ACESSIBILIDADE'
 WHEN ordem_revisada IS NOT TRUE THEN 'REVISAR_ORDEM'
 ELSE 'ENCAMINHAR_REVISAO' END AS resultado
 FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,
 FALSE AS aplicar,FALSE AS independencia_confirmada,FALSE AS aprovado_q,FALSE AS ativar
FROM decision ORDER BY caso
