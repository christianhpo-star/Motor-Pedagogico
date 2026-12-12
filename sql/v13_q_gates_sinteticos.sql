WITH fixture AS (
 SELECT * FROM UNNEST([
 STRUCT('consenso_1' AS caso,TRUE AS acesso,TRUE AS enunciado,TRUE AS escopo,TRUE AS atributo,TRUE AS alternativas, 'R1' AS revisor_a,'R2' AS revisor_b,'requerido' AS voto_a,'requerido' AS voto_b,'PROPOSTA_Q_1' AS esperado),
 ('consenso_0',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R2','nao_requerido','nao_requerido','PROPOSTA_Q_0'),
 ('apenas_metadados',TRUE,FALSE,TRUE,TRUE,TRUE,'R1','R2','requerido','requerido','REVISAR_ENUNCIADO'),
 ('acesso_negado',FALSE,TRUE,TRUE,TRUE,TRUE,'R1','R2','requerido','requerido','ACESSO_BLOQUEADO'),
 ('escopo_incompativel',TRUE,TRUE,FALSE,TRUE,TRUE,'R1','R2','requerido','requerido','REVISAR_ESCOPO'),
 ('atributo_desconhecido',TRUE,TRUE,TRUE,FALSE,TRUE,'R1','R2','requerido','requerido','REVISAR_ATRIBUTO'),
 ('alternativas_pendentes',TRUE,TRUE,TRUE,TRUE,FALSE,'R1','R2','requerido','requerido','REVISAR_CAMINHOS'),
 ('revisor_repetido',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R1','requerido','requerido','REVISAO_INDEPENDENTE_PENDENTE'),
 ('revisor_ausente',TRUE,TRUE,TRUE,TRUE,TRUE,'R1',NULL,'requerido',NULL,'REVISAO_INDEPENDENTE_PENDENTE'),
 ('voto_ausente',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R2','requerido',NULL,'REVISAO_INCOMPLETA'),
 ('voto_invalido',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R2','requerido','sim','VOTO_INVALIDO'),
 ('divergencia',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R2','requerido','nao_requerido','ADJUDICACAO_PENDENTE'),
 ('condicional',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R2','condicional','condicional','REVISAR_MODELO_DE_CAMINHOS'),
 ('desconhecido',TRUE,TRUE,TRUE,TRUE,TRUE,'R1','R2','desconhecido','desconhecido','EVIDENCIA_INSUFICIENTE'),
 ('acesso_nulo',NULL,TRUE,TRUE,TRUE,TRUE,'R1','R2','requerido','requerido','ACESSO_BLOQUEADO')
 ])
), gates AS (
 SELECT *, CASE
 WHEN acesso IS NOT TRUE THEN 'ACESSO_BLOQUEADO'
 WHEN enunciado IS NOT TRUE THEN 'REVISAR_ENUNCIADO'
 WHEN escopo IS NOT TRUE THEN 'REVISAR_ESCOPO'
 WHEN atributo IS NOT TRUE THEN 'REVISAR_ATRIBUTO'
 WHEN alternativas IS NOT TRUE THEN 'REVISAR_CAMINHOS'
 WHEN NULLIF(TRIM(revisor_a),'') IS NULL OR NULLIF(TRIM(revisor_b),'') IS NULL OR TRIM(revisor_a)=TRIM(revisor_b) THEN 'REVISAO_INDEPENDENTE_PENDENTE'
 WHEN voto_a IS NULL OR voto_b IS NULL THEN 'REVISAO_INCOMPLETA'
 WHEN voto_a NOT IN ('requerido','nao_requerido','condicional','desconhecido') OR voto_b NOT IN ('requerido','nao_requerido','condicional','desconhecido') THEN 'VOTO_INVALIDO'
 WHEN voto_a<>voto_b THEN 'ADJUDICACAO_PENDENTE'
 WHEN voto_a='condicional' THEN 'REVISAR_MODELO_DE_CAMINHOS'
 WHEN voto_a='desconhecido' THEN 'EVIDENCIA_INSUFICIENTE'
 WHEN voto_a='requerido' THEN 'PROPOSTA_Q_1'
 ELSE 'PROPOSTA_Q_0' END AS resultado FROM fixture
)
SELECT caso, resultado, esperado, resultado=esperado AS passou,
 CASE resultado WHEN 'PROPOSTA_Q_1' THEN 1 WHEN 'PROPOSTA_Q_0' THEN 0 ELSE NULL END AS q_candidato,
 FALSE AS aprovado, FALSE AS ativar
FROM gates ORDER BY caso
