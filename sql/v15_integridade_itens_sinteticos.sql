WITH fixture AS (
 SELECT * FROM UNNEST([
 STRUCT('reordenado' AS caso,2026 AS edicao,'F01' AS item,'C1' AS caderno,1 AS pos,TRUE AS contexto_completo,FALSE AS ambiguidade,TRUE AS autenticado,'DEDUPLICAR_OCORRENCIAS' AS esperado),
 ('reordenado',2026,'F01','C2',3,TRUE,FALSE,TRUE,'DEDUPLICAR_OCORRENCIAS'),
 ('edicoes_diferentes',2025,'F01','C1',1,TRUE,FALSE,TRUE,'MANTER_EDICOES'),
 ('edicoes_diferentes',2026,'F01','C1',1,TRUE,FALSE,TRUE,'MANTER_EDICOES'),
 ('duplicata',2026,'F01','C1',1,TRUE,FALSE,TRUE,'REVISAR_DUPLICATA'),
 ('duplicata',2026,'F01','C1',1,TRUE,FALSE,TRUE,'REVISAR_DUPLICATA'),
 ('ambiguidade',2026,'F02','C1',1,TRUE,TRUE,TRUE,'REVISAR_ENUNCIADO'),
 ('ambiguidade_nula',2026,'F02','C1',1,TRUE,NULL,TRUE,'REVISAR_ENUNCIADO'),
 ('suporte_ausente',2026,'F03','C1',2,FALSE,FALSE,TRUE,'REVISAR_SUPORTE'),
 ('suporte_nulo',2026,'F03','C1',2,NULL,FALSE,TRUE,'REVISAR_SUPORTE'),
 ('copia_nao_autenticada',2026,'F04','C1',4,TRUE,FALSE,FALSE,'AUTENTICACAO_PENDENTE'),
 ('completo',2026,'F05','C1',5,TRUE,FALSE,TRUE,'REVISAO_ESPECIALIZADA')
 ])
), counts AS (
 SELECT caso,ANY_VALUE(esperado) esperado,COUNT(*) ocorrencias,
 COUNT(DISTINCT TO_JSON_STRING(STRUCT(edicao,item))) itens,
 COUNT(DISTINCT TO_JSON_STRING(STRUCT(edicao,item,caderno,pos))) ocorrencias_distintas,
 COUNTIF(contexto_completo IS NOT TRUE) suporte_pendente,
 COUNTIF(ambiguidade IS NOT FALSE) ambiguo,
 COUNTIF(autenticado IS NOT TRUE) autenticacao_pendente
 FROM fixture GROUP BY caso
), decision AS (
 SELECT *, CASE WHEN ocorrencias<>ocorrencias_distintas THEN 'REVISAR_DUPLICATA'
 WHEN suporte_pendente>0 THEN 'REVISAR_SUPORTE'
 WHEN ambiguo>0 THEN 'REVISAR_ENUNCIADO'
 WHEN autenticacao_pendente>0 THEN 'AUTENTICACAO_PENDENTE'
 WHEN itens<ocorrencias_distintas THEN 'DEDUPLICAR_OCORRENCIAS'
 WHEN itens>1 THEN 'MANTER_EDICOES'
 ELSE 'REVISAO_ESPECIALIZADA' END AS resultado FROM counts
)
SELECT caso,itens,ocorrencias,resultado,esperado,resultado=esperado AS passou,
 FALSE AS aprovado_q,FALSE AS ativar
FROM decision ORDER BY caso
