-- Synthetic coverage and review gate. No real item data.
WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('par_nao_parcial' AS caso,TRUE AS base,TRUE AS alvo,TRUE AS mesmo_caderno,TRUE AS par_nao_parcial,FALSE AS alerta,'REVISAR_RELACAO' AS esperado),
 ('par_com_alerta',TRUE,TRUE,TRUE,TRUE,TRUE,'REVISAR_ALERTA'),
 ('alerta_nulo',TRUE,TRUE,TRUE,TRUE,NULL,'REVISAR_ALERTA'),
 ('apenas_parcial',TRUE,TRUE,TRUE,FALSE,FALSE,'RECUPERAR_SUPORTE'),
 ('par_desconhecido',TRUE,TRUE,TRUE,NULL,FALSE,'RECUPERAR_SUPORTE'),
 ('cadernos_distintos',TRUE,TRUE,FALSE,FALSE,FALSE,'CONTEXTOS_DISTINTOS'),
 ('contexto_nulo',TRUE,TRUE,NULL,FALSE,FALSE,'REVISAR_DADOS'),
 ('somente_base',TRUE,FALSE,FALSE,FALSE,FALSE,'UM_LADO'),
 ('somente_alvo',FALSE,TRUE,FALSE,FALSE,FALSE,'UM_LADO'),
 ('nenhum',FALSE,FALSE,FALSE,FALSE,FALSE,'SEM_COBERTURA'),
 ('base_nula',NULL,TRUE,FALSE,FALSE,FALSE,'REVISAR_DADOS'),
 ('par_incoerente',TRUE,FALSE,TRUE,TRUE,FALSE,'REVISAR_DADOS'),
 ('par_fora_contexto',TRUE,TRUE,FALSE,TRUE,FALSE,'REVISAR_DADOS')
 ])
), decision AS (
 SELECT *, CASE
 WHEN base IS NULL OR alvo IS NULL OR mesmo_caderno IS NULL OR (mesmo_caderno AND NOT(base AND alvo)) OR (par_nao_parcial IS TRUE AND NOT mesmo_caderno) THEN 'REVISAR_DADOS'
 WHEN alerta IS NOT FALSE THEN 'REVISAR_ALERTA'
 WHEN mesmo_caderno AND par_nao_parcial IS TRUE THEN 'REVISAR_RELACAO'
 WHEN mesmo_caderno THEN 'RECUPERAR_SUPORTE'
 WHEN base AND alvo THEN 'CONTEXTOS_DISTINTOS'
 WHEN base OR alvo THEN 'UM_LADO'
 ELSE 'SEM_COBERTURA' END AS resultado
 FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,
 FALSE AS necessario,FALSE AS aprovado_q,FALSE AS ativar FROM decision ORDER BY caso
