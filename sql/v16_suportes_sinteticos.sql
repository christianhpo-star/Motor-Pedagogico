WITH fixture AS (
 SELECT * FROM UNNEST([
 STRUCT('mesmo_suporte' AS caso,'I1' AS item,'S1' AS suporte,TRUE AS completo,'REVISAR_COBERTURA' AS esperado),
 ('mesmo_suporte','I2','S1',TRUE,'REVISAR_COBERTURA'),
 ('suportes_distintos','I1','S1',TRUE,'COBERTURA_DESCRITIVA'),
 ('suportes_distintos','I2','S2',TRUE,'COBERTURA_DESCRITIVA'),
 ('suporte_ausente','I1',NULL,TRUE,'REVISAR_SUPORTE'),
 ('suporte_ausente','I2','S2',TRUE,'REVISAR_SUPORTE'),
 ('suporte_vazio','I1',' ',TRUE,'REVISAR_SUPORTE'),
 ('leitura_parcial','I1','S1',FALSE,'REVISAR_LEITURA'),
 ('leitura_parcial','I2','S2',TRUE,'REVISAR_LEITURA'),
 ('leitura_nula','I1','S1',NULL,'REVISAR_LEITURA'),
 ('duplicado','I1','S1',TRUE,'REVISAR_IDENTIDADE'),
 ('duplicado','I1','S1',TRUE,'REVISAR_IDENTIDADE'),
 ('suporte_conflitante','I1','S1',TRUE,'REVISAR_IDENTIDADE'),
 ('suporte_conflitante','I1','S2',TRUE,'REVISAR_IDENTIDADE'),
 ('item_unico','I1','S1',TRUE,'REVISAR_COBERTURA')
 ])
), metrics AS (
 SELECT caso, ANY_VALUE(esperado) esperado, COUNT(*) ocorrencias,
 COUNT(DISTINCT item) itens, COUNT(DISTINCT NULLIF(TRIM(suporte),'')) suportes,
 COUNTIF(NULLIF(TRIM(suporte),'') IS NULL) suporte_pendente,
 COUNTIF(completo IS NOT TRUE) leitura_pendente
 FROM fixture GROUP BY caso
), result AS (
 SELECT *,CASE WHEN ocorrencias<>itens THEN 'REVISAR_IDENTIDADE'
 WHEN suporte_pendente>0 THEN 'REVISAR_SUPORTE'
 WHEN leitura_pendente>0 THEN 'REVISAR_LEITURA'
 WHEN suportes<2 THEN 'REVISAR_COBERTURA'
 ELSE 'COBERTURA_DESCRITIVA' END AS resultado
 FROM metrics
)
SELECT caso,itens,suportes,resultado,esperado,resultado=esperado passou,
 FALSE AS independencia_confirmada,FALSE AS aprovado_q,FALSE AS ativar
FROM result ORDER BY caso
