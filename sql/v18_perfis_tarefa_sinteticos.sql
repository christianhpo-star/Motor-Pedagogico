-- Synthetic task-profile test: never infer mastery or cause from the difference.
WITH fixture AS (
 SELECT * FROM UNNEST([
 STRUCT('perfil_A' AS caso,'direta' AS tipo,100 AS previstos,100 AS validos,80 AS acertos,'PERFIL_CONTRASTANTE' AS esperado),
 ('perfil_A','inversa',100,100,20,'PERFIL_CONTRASTANTE'),
 ('perfil_B','direta',100,100,20,'PERFIL_CONTRASTANTE'),
 ('perfil_B','inversa',100,100,80,'PERFIL_CONTRASTANTE'),
 ('equilibrado','direta',100,100,50,'PERFIL_DESCRITIVO'),
 ('equilibrado','inversa',100,100,50,'PERFIL_DESCRITIVO'),
 ('cobertura_baixa','direta',100,100,80,'COBERTURA_INSUFICIENTE'),
 ('cobertura_baixa','inversa',100,30,6,'COBERTURA_INSUFICIENTE'),
 ('amostra_pequena','direta',10,10,8,'COBERTURA_INSUFICIENTE'),
 ('amostra_pequena','inversa',10,10,2,'COBERTURA_INSUFICIENTE'),
 ('tipo_ausente','direta',100,100,80,'TIPO_AUSENTE'),
 ('duplicado','direta',100,100,80,'REVISAR_DADOS'),
 ('duplicado','direta',100,100,80,'REVISAR_DADOS'),
 ('duplicado','inversa',100,100,20,'REVISAR_DADOS'),
 ('contagem_invalida','direta',100,100,101,'REVISAR_DADOS'),
 ('contagem_invalida','inversa',100,100,20,'REVISAR_DADOS'),
 ('sem_respostas','direta',100,0,0,'COBERTURA_INSUFICIENTE'),
 ('sem_respostas','inversa',100,0,0,'COBERTURA_INSUFICIENTE')
 ])
), measures AS (
 SELECT caso, ANY_VALUE(esperado) esperado, COUNT(*) linhas, COUNT(DISTINCT tipo) tipos,
 COUNTIF(tipo NOT IN ('direta','inversa') OR tipo IS NULL OR previstos IS NULL OR validos IS NULL OR acertos IS NULL OR previstos<=0 OR validos<0 OR validos>previstos OR acertos<0 OR acertos>validos) invalidos,
 COUNTIF(validos<20 OR SAFE_DIVIDE(validos,previstos)<0.8) insuficientes,
 SAFE_DIVIDE(SUM(acertos),SUM(validos)) agregado,
 MAX(IF(tipo='direta',SAFE_DIVIDE(acertos,validos),NULL)) direta,
 MAX(IF(tipo='inversa',SAFE_DIVIDE(acertos,validos),NULL)) inversa
 FROM fixture GROUP BY caso
), decision AS (
 SELECT *, CASE WHEN invalidos>0 OR linhas<>tipos THEN 'REVISAR_DADOS'
 WHEN tipos<>2 THEN 'TIPO_AUSENTE'
 WHEN insuficientes>0 THEN 'COBERTURA_INSUFICIENTE'
 WHEN ABS(direta-inversa)>=0.3 THEN 'PERFIL_CONTRASTANTE'
 ELSE 'PERFIL_DESCRITIVO' END resultado FROM measures
)
SELECT caso,resultado,esperado,resultado=esperado passou,
 IF(resultado IN ('PERFIL_CONTRASTANTE','PERFIL_DESCRITIVO'),ROUND(agregado,3),NULL) agregado,
 IF(resultado IN ('PERFIL_CONTRASTANTE','PERFIL_DESCRITIVO'),ROUND(direta,3),NULL) direta,
 IF(resultado IN ('PERFIL_CONTRASTANTE','PERFIL_DESCRITIVO'),ROUND(inversa,3),NULL) inversa,
 FALSE AS dominio_inferido,FALSE AS efeito_causal,FALSE AS ativar
FROM decision ORDER BY caso
