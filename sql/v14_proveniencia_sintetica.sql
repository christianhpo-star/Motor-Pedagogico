WITH fixture AS (
 SELECT * FROM UNNEST([
 STRUCT('copia_coincidente' AS caso,'externa' AS fonte,TRUE AS documento_disponivel,TRUE AS codigo_ok,TRUE AS posicao_ok,TRUE AS edicao_ok,TRUE AS contexto_ok,FALSE AS versao_autenticada,TRUE AS visual_ok,'COINCIDENCIA_PRELIMINAR' AS esperado),
 ('codigo_divergente','externa',TRUE,FALSE,TRUE,TRUE,TRUE,FALSE,TRUE,'REVISAR_IDENTIDADE'),
 ('posicao_divergente','externa',TRUE,TRUE,FALSE,TRUE,TRUE,FALSE,TRUE,'REVISAR_IDENTIDADE'),
 ('edicao_divergente','externa',TRUE,TRUE,TRUE,FALSE,TRUE,FALSE,TRUE,'REVISAR_IDENTIDADE'),
 ('contexto_distinto','externa',TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,TRUE,'REVISAR_CONTEXTO'),
 ('pdf_indisponivel','externa',FALSE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,'LOCALIZAR_DOCUMENTO'),
 ('visual_pendente','externa',TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,'REVISAO_VISUAL_PENDENTE'),
 ('fonte_nao_informada',NULL,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,'REVISAR_FONTE'),
 ('oficial_nao_autenticada','oficial',TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,'COINCIDENCIA_PRELIMINAR'),
 ('oficial_autenticada','oficial',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,'IDENTIDADE_CONFIRMADA'),
 ('copia_autenticada','externa',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,'IDENTIDADE_CONFIRMADA'),
 ('codigo_nulo','externa',TRUE,NULL,TRUE,TRUE,TRUE,FALSE,TRUE,'REVISAR_IDENTIDADE')
 ])
), decision AS (
 SELECT *,CASE
 WHEN fonte IS NULL OR fonte NOT IN ('oficial','externa') THEN 'REVISAR_FONTE'
 WHEN documento_disponivel IS NOT TRUE THEN 'LOCALIZAR_DOCUMENTO'
 WHEN codigo_ok IS NOT TRUE OR posicao_ok IS NOT TRUE OR edicao_ok IS NOT TRUE THEN 'REVISAR_IDENTIDADE'
 WHEN contexto_ok IS NOT TRUE THEN 'REVISAR_CONTEXTO'
 WHEN visual_ok IS NOT TRUE THEN 'REVISAO_VISUAL_PENDENTE'
 WHEN versao_autenticada IS NOT TRUE THEN 'COINCIDENCIA_PRELIMINAR'
 ELSE 'IDENTIDADE_CONFIRMADA' END AS resultado
 FROM fixture
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,
 FALSE AS publicar, FALSE AS aprovado_q, FALSE AS ativar
FROM decision ORDER BY caso
