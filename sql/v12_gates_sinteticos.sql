WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('ok_descritivo' AS caso,'operacional' AS tipo,TRUE AS fonte_ok,TRUE AS enunciado_revisado,TRUE AS especialista,TRUE AS dados_validos,TRUE AS acesso_autorizado,2 AS itens_base,2 AS itens_alvo,2 AS conjuntos,100 AS n,TRUE AS comparavel,TRUE AS replicacao,'ANALISE_DESCRITIVA' AS esperado),
 ('apoio_conceitual','apoio',TRUE,TRUE,TRUE,TRUE,TRUE,2,2,2,100,TRUE,TRUE,'APOIO_PEDAGOGICO'),
 ('progressao','progressao',TRUE,TRUE,TRUE,TRUE,TRUE,2,2,2,100,TRUE,TRUE,'APOIO_PEDAGOGICO'),
 ('fonte_divergente','operacional',FALSE,TRUE,TRUE,TRUE,TRUE,2,2,2,100,TRUE,TRUE,'REVISAR_FONTE'),
 ('sem_enunciado','operacional',TRUE,FALSE,TRUE,TRUE,TRUE,2,2,2,100,TRUE,TRUE,'REVISAR_ITENS'),
 ('sem_parecer','operacional',TRUE,TRUE,FALSE,TRUE,TRUE,2,2,2,100,TRUE,TRUE,'REVISAO_DOCENTE_PENDENTE'),
 ('sem_dados','operacional',TRUE,TRUE,TRUE,FALSE,TRUE,2,2,2,100,TRUE,TRUE,'REVISAR_DADOS'),
 ('acesso_negado','operacional',TRUE,TRUE,TRUE,TRUE,FALSE,2,2,2,100,TRUE,TRUE,'ACESSO_BLOQUEADO'),
 ('alvo_unico','operacional',TRUE,TRUE,TRUE,TRUE,TRUE,2,1,2,100,TRUE,TRUE,'COBERTURA_INSUFICIENTE'),
 ('reordenado','operacional',TRUE,TRUE,TRUE,TRUE,TRUE,2,2,1,100,TRUE,TRUE,'SEM_CONJUNTO_ADICIONAL'),
 ('amostra_pequena','operacional',TRUE,TRUE,TRUE,TRUE,TRUE,2,2,2,10,TRUE,TRUE,'AMOSTRA_INSUFICIENTE'),
 ('nao_comparavel','operacional',TRUE,TRUE,TRUE,TRUE,TRUE,2,2,2,100,FALSE,TRUE,'COMPARABILIDADE_PENDENTE'),
 ('sem_replicacao','operacional',TRUE,TRUE,TRUE,TRUE,TRUE,2,2,2,100,TRUE,FALSE,'REPLICACAO_PENDENTE')
 ])
), decision AS (
 SELECT *, CASE WHEN NOT acesso_autorizado THEN 'ACESSO_BLOQUEADO'
 WHEN NOT fonte_ok THEN 'REVISAR_FONTE'
 WHEN tipo IN ('apoio','progressao') THEN 'APOIO_PEDAGOGICO'
 WHEN NOT enunciado_revisado THEN 'REVISAR_ITENS'
 WHEN NOT especialista THEN 'REVISAO_DOCENTE_PENDENTE'
 WHEN NOT dados_validos THEN 'REVISAR_DADOS'
 WHEN itens_base<2 OR itens_alvo<2 THEN 'COBERTURA_INSUFICIENTE'
 WHEN conjuntos<2 THEN 'SEM_CONJUNTO_ADICIONAL'
 WHEN n<20 THEN 'AMOSTRA_INSUFICIENTE'
 WHEN NOT comparavel THEN 'COMPARABILIDADE_PENDENTE'
 WHEN NOT replicacao THEN 'REPLICACAO_PENDENTE'
 ELSE 'ANALISE_DESCRITIVA' END AS resultado
 FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,FALSE AS ativar FROM decision ORDER BY caso
