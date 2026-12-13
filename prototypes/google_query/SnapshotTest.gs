/** Public fixed-input test only; no snapshot, pin or identity from callers. */
function motorV59SyntheticSelfTest() {
  const raw = motorV59FixtureText_();
  const pin = motorV59SyntheticPin_();
  const req = {contrato:'1.0-candidate',edicao:2026,componente:'SYN-LP',etapa:'SYN-6',
    descritor:'SYN-D00',revisao_biblioteca:'SYN-v11-r1'};
  const run = (text,session='SYN-DGE-PRA') => motorV59Query_('detalhe',req,session,text);
  const good = run(raw);
  const bad = run(raw.replace('SYN-titulo-00','SYN-titulo-XX'));
  const checks = {
    digest:motorV59Digest_(raw) === pin.sha256,
    frozen:Object.isFrozen(motorV59ValidateSnapshot_(raw,pin).rows[0].proposta),
    valid:good.estado === 'rascunho_para_revisao_docente' && good.proposta.titulo === 'SYN-titulo-00',
    corrupted:bad.estado === 'falha_temporaria' && !('proposta' in bad),
    missing:run(null).estado === 'falha_temporaria',
    denied:run(raw,null).estado === 'acesso_negado',
    recovery:JSON.stringify(run(raw)) === JSON.stringify(good),
    draft_only:good.requer_revisao_docente === true && good.aplicar === false &&
      good.ativar === false && good.inferencia_relacional === false
  };
  return {probe:'v59-synthetic',passed:Object.values(checks).every(Boolean),checks};
}
