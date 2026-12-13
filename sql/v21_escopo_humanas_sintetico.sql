-- Synthetic humanities evidence-scope checks. No real item or student records.
WITH cases AS (
 SELECT * FROM UNNEST([
 STRUCT('reconhece_escala' AS caso,'calcular_distancia' AS objetivo,'reconhecimento' AS evidencia,TRUE AS suporte,TRUE AS fonte_revisada,FALSE AS alerta_conteudo,TRUE AS contexto,'COMPLEMENTAR_COM_CALCULO' AS esperado),
 ('calculo_escala','calcular_distancia','calculo',TRUE,TRUE,FALSE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('reconhece_fonte','criticar_fonte','reconhecimento',TRUE,TRUE,FALSE,TRUE,'COMPLEMENTAR_COM_CRITICA_DOCUMENTAL'),
 ('critica_fonte','criticar_fonte','critica_documental',TRUE,TRUE,FALSE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('ordena_eventos','explicar_mudanca','cronologia',TRUE,TRUE,FALSE,TRUE,'COMPLEMENTAR_COM_EXPLICACAO'),
 ('explica_mudanca','explicar_mudanca','explicacao',TRUE,TRUE,FALSE,TRUE,'EVIDENCIA_DESCRITIVA'),
 ('mapa_incompleto','calcular_distancia','calculo',FALSE,TRUE,FALSE,TRUE,'REVISAR_SUPORTE'),
 ('fonte_pendente','criticar_fonte','critica_documental',TRUE,FALSE,FALSE,TRUE,'REVISAR_FONTE'),
 ('alerta_conteudo','explicar_mudanca','explicacao',TRUE,TRUE,TRUE,TRUE,'REVISAR_CONTEUDO'),
 ('alerta_desconhecido','explicar_mudanca','explicacao',TRUE,TRUE,NULL,TRUE,'REVISAR_CONTEUDO'),
 ('contexto_inadequado','criticar_fonte','critica_documental',TRUE,TRUE,FALSE,FALSE,'REVISAR_CONTEXTO'),
 ('posicao_pessoal','inferir_posicao_pessoal','reconhecimento',TRUE,TRUE,FALSE,TRUE,'FORA_DO_ESCOPO'),
 ('tipo_ausente','criticar_fonte',NULL,TRUE,TRUE,FALSE,TRUE,'REVISAR_TIPO')
 ])
), decision AS (
 SELECT *, CASE
 WHEN objetivo='inferir_posicao_pessoal' THEN 'FORA_DO_ESCOPO'
 WHEN suporte IS NOT TRUE THEN 'REVISAR_SUPORTE'
 WHEN fonte_revisada IS NOT TRUE THEN 'REVISAR_FONTE'
 WHEN alerta_conteudo IS NOT FALSE THEN 'REVISAR_CONTEUDO'
 WHEN contexto IS NOT TRUE THEN 'REVISAR_CONTEXTO'
 WHEN objetivo IS NULL OR objetivo NOT IN ('calcular_distancia','criticar_fonte','explicar_mudanca') OR evidencia IS NULL OR evidencia NOT IN ('reconhecimento','calculo','critica_documental','cronologia','explicacao') THEN 'REVISAR_TIPO'
 WHEN objetivo='calcular_distancia' AND evidencia<>'calculo' THEN 'COMPLEMENTAR_COM_CALCULO'
 WHEN objetivo='criticar_fonte' AND evidencia<>'critica_documental' THEN 'COMPLEMENTAR_COM_CRITICA_DOCUMENTAL'
 WHEN objetivo='explicar_mudanca' AND evidencia<>'explicacao' THEN 'COMPLEMENTAR_COM_EXPLICACAO'
 ELSE 'EVIDENCIA_DESCRITIVA' END AS resultado
 FROM cases
)
SELECT caso,resultado,esperado,resultado=esperado AS passou,FALSE AS dominio_comprovado,FALSE AS efeito_causal,FALSE AS aprovado_q,FALSE AS ativar FROM decision ORDER BY caso
