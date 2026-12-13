-- Synthetic review-state checks; no real assessment or student data.
WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('conceptual_only' AS caso,TRUE AS descritores_conferidos,FALSE AS suporte_integral,FALSE AS fonte_autenticada,FALSE AS parecer_independente,FALSE AS calibracao,TRUE AS alerta_isolado,FALSE AS sobreposicao,'REVISAO_CONCEITUAL' AS esperado),
 ('documento_parcial',TRUE,NULL,FALSE,FALSE,FALSE,TRUE,FALSE,'REVISAO_CONCEITUAL'),
 ('sem_descritor',FALSE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_VINCULO'),
 ('descritor_nulo',NULL,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'REVISAR_VINCULO'),
 ('alerta_pendente',TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,'ISOLAR_ALERTA'),
 ('alerta_nulo',TRUE,TRUE,TRUE,TRUE,TRUE,NULL,FALSE,'ISOLAR_ALERTA'),
 ('sobreposicao',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,'REVISAR_SOBREPOSICAO'),
 ('sobreposicao_desconhecida',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,NULL,'REVISAR_SOBREPOSICAO'),
 ('sem_autenticacao',TRUE,TRUE,FALSE,TRUE,TRUE,TRUE,FALSE,'AUTENTICAR_FONTE'),
 ('sem_parecer',TRUE,TRUE,TRUE,FALSE,TRUE,TRUE,FALSE,'REVISAR_COM_ESPECIALISTAS'),
 ('sem_calibracao',TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,FALSE,'PLANEJAR_CALIBRACAO'),
 ('completo_hipotetico',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'ENCAMINHAR_DECISAO')
 ])
), decision AS (
 SELECT *,CASE
 WHEN descritores_conferidos IS NOT TRUE THEN 'REVISAR_VINCULO'
 WHEN alerta_isolado IS NOT TRUE THEN 'ISOLAR_ALERTA'
 WHEN sobreposicao IS NOT FALSE THEN 'REVISAR_SOBREPOSICAO'
 WHEN suporte_integral IS NOT TRUE THEN 'REVISAO_CONCEITUAL'
 WHEN fonte_autenticada IS NOT TRUE THEN 'AUTENTICAR_FONTE'
 WHEN parecer_independente IS NOT TRUE THEN 'REVISAR_COM_ESPECIALISTAS'
 WHEN calibracao IS NOT TRUE THEN 'PLANEJAR_CALIBRACAO'
 ELSE 'ENCAMINHAR_DECISAO' END AS resultado FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,FALSE AS aprovado_q,FALSE AS ativar FROM decision ORDER BY caso
