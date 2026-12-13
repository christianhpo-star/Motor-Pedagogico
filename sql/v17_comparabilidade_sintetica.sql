WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('mesmo_codigo_sem_autenticacao' AS caso,TRUE AS codigo_comum,FALSE AS versao_ok,TRUE AS suporte_ok,TRUE AS contexto_ok,TRUE AS dados_autorizados,TRUE AS dif_avaliado,TRUE AS invariancia_sustentada,TRUE AS escala_validada,'REVISAR_VERSAO' AS esperado),
 ('codigo_distinto',FALSE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,'SEM_ITEM_COMUM'),
 ('suporte_modificado',TRUE,TRUE,FALSE,TRUE,TRUE,TRUE,TRUE,TRUE,'REVISAR_SUPORTE'),
 ('etapas_nao_comparaveis',TRUE,TRUE,TRUE,FALSE,TRUE,TRUE,TRUE,TRUE,'REVISAR_CONTEXTO'),
 ('sem_dados_autorizados',TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,TRUE,TRUE,'ACESSO_BLOQUEADO'),
 ('dif_pendente',TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,TRUE,'AVALIAR_DIF'),
 ('invariancia_nao_sustentada',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,TRUE,'REVISAR_INVARIANCIA'),
 ('invariancia_nula',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,NULL,TRUE,'REVISAR_INVARIANCIA'),
 ('escala_pendente',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,'VALIDAR_ESCALA'),
 ('candidato_revisao',TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,TRUE,'CANDIDATO_A_REVISAO'),
 ('acesso_nulo',TRUE,TRUE,TRUE,TRUE,NULL,TRUE,TRUE,TRUE,'ACESSO_BLOQUEADO')
 ])
), decision AS (
 SELECT *,CASE
 WHEN dados_autorizados IS NOT TRUE THEN 'ACESSO_BLOQUEADO'
 WHEN codigo_comum IS NOT TRUE THEN 'SEM_ITEM_COMUM'
 WHEN versao_ok IS NOT TRUE THEN 'REVISAR_VERSAO'
 WHEN suporte_ok IS NOT TRUE THEN 'REVISAR_SUPORTE'
 WHEN contexto_ok IS NOT TRUE THEN 'REVISAR_CONTEXTO'
 WHEN dif_avaliado IS NOT TRUE THEN 'AVALIAR_DIF'
 WHEN invariancia_sustentada IS NOT TRUE THEN 'REVISAR_INVARIANCIA'
 WHEN escala_validada IS NOT TRUE THEN 'VALIDAR_ESCALA'
 ELSE 'CANDIDATO_A_REVISAO' END AS resultado
 FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,FALSE AS comparar_crescimento,FALSE AS aprovado_q,FALSE AS ativar FROM decision ORDER BY caso
