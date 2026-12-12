/** Only public entry point in this candidate. Editor-only, fixed synthetic inputs.
 * Never use this function as a production health or authorization check.
 */
function motorV58SyntheticSelfTest() {
  const a = 'SYN-DGE-PRA', b = 'SYN-CONSELHO';
  const req = {contrato:'1.0-candidate', edicao:2026, componente:'SYN-LP', etapa:'SYN-6'};
  const page = (n,revision,session) => motorV58Simulate_('catalogo',
    {...req,pagina:n,revisao_biblioteca:revision},session);
  const detail = (session,changes={}) => motorV58Simulate_('detalhe',
    {...req,descritor:'SYN-D00',revisao_biblioteca:'SYN-v11-r1',...changes},session);
  const p1 = page(1,null,a), p2 = page(2,'SYN-v11-r1',a);
  const d1 = detail(a), d2 = detail(b);
  const checks = {
    fixture_contexts:motorV58Fixture_().rows.length === 60,
    pagination:p1.estado === 'consulta' && p1.total === 26 && p1.resultados.length === 25 &&
      p2.estado === 'consulta' && p2.total === 26 && p2.resultados.length === 1,
    common_scope:d1.estado === 'rascunho_para_revisao_docente' && JSON.stringify(d1) === JSON.stringify(d2),
    forbidden_scope:detail(b,{etapa:'SYN-8'}).estado === 'acesso_negado',
    default_deny:detail(null).estado === 'acesso_negado',
    stale_revision:detail(a,{revisao_biblioteca:'SYN-OLD'}).estado === 'versao_alterada',
    extra_field:detail(a,{sessao:a}).estado === 'consulta_invalida',
    draft_only:d1.requer_revisao_docente === true && d1.aplicar === false &&
      d1.ativar === false && d1.inferencia_relacional === false
  };
  return {probe:'v58-synthetic', passed:Object.values(checks).every(Boolean), checks};
}
