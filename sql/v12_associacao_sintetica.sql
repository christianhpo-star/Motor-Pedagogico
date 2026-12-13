WITH fixture AS (
 SELECT * FROM UNNEST([
 STRUCT('associacao_positiva' AS scenario,'A' AS stratum,80 AS n00,20 AS n01,20 AS n10,80 AS n11,TRUE AS valid),
 ('associacao_inversa','A',20,80,80,20,TRUE),
 ('confundimento','A',128,32,32,8,TRUE),
 ('confundimento','B',8,32,32,128,TRUE),
 ('amostra_pequena','A',3,2,1,4,TRUE),
 ('sem_variacao','A',0,0,20,80,TRUE),
 ('dados_invalidos','A',80,20,20,80,FALSE)
 ])
), pooled AS (
 SELECT scenario, SUM(n00) n00,SUM(n01) n01,SUM(n10) n10,SUM(n11) n11,LOGICAL_AND(valid) valid
 FROM fixture GROUP BY scenario
), strata AS (
 SELECT scenario, COUNT(*) strata_n,
 LOGICAL_AND(n00+n01>=20 AND n10+n11>=20 AND valid) sufficient,
 AVG(SAFE_DIVIDE(n11,n10+n11)-SAFE_DIVIDE(n01,n00+n01)) mean_delta
 FROM fixture GROUP BY scenario
), m AS (
 SELECT p.*,s.strata_n,s.sufficient,s.mean_delta,
 SAFE_DIVIDE(n11,n10+n11)-SAFE_DIVIDE(n01,n00+n01) pooled_delta,
 SAFE_DIVIDE(n01,n00+n01) target_success_without_base_observed
 FROM pooled p JOIN strata s USING(scenario)
), decisions AS (
 SELECT *, CASE WHEN NOT valid THEN 'REVISAR_DADOS'
 WHEN NOT sufficient THEN 'EVIDENCIA_INSUFICIENTE'
 WHEN strata_n>1 AND ABS(pooled_delta-mean_delta)>0.20 THEN 'SENSIVEL_A_ESTRATIFICACAO'
 ELSE 'ASSOCIACAO_DESCRITIVA' END status
 FROM m
)
SELECT scenario, n00+n01+n10+n11 n,ROUND(pooled_delta,3) delta_agregado,
 ROUND(mean_delta,3) delta_medio_estratos,ROUND(target_success_without_base_observed,3) acertos_alvo_sem_base_observada,
 status, status=CASE scenario WHEN 'dados_invalidos' THEN 'REVISAR_DADOS' WHEN 'amostra_pequena' THEN 'EVIDENCIA_INSUFICIENTE' WHEN 'sem_variacao' THEN 'EVIDENCIA_INSUFICIENTE' WHEN 'confundimento' THEN 'SENSIVEL_A_ESTRATIFICACAO' ELSE 'ASSOCIACAO_DESCRITIVA' END passou,
 FALSE AS ativar_relacao
FROM decisions ORDER BY scenario
