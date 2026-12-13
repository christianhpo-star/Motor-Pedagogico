/** Internal synthetic port of v53. Not an institutional authorization API.
 * The session label is a test input, never an identity or credential.
 * Accept JSON-shaped values with interoperable integers. No Google services.
 */
function motorV58Simulate_(operation, request, simulatedSession, snapshotProvider = motorV58Fixture_) {
  const contract = '1.0-candidate', revision = 'SYN-v11-r1', pageSize = 25;
  const draft = 'rascunho_para_revisao_docente';
  const base = ['contrato','edicao','componente','etapa'];
  const respond = (estado, fields = {}) => ({contrato:contract, estado, ...fields,
    requer_revisao_docente:true, aplicar:false, ativar:false, inferencia_relacional:false});
  const exact = (v, keys) => v !== null && typeof v === 'object' && !Array.isArray(v) &&
    Object.keys(v).length === keys.length && keys.every(k => Object.prototype.hasOwnProperty.call(v,k));
  const synthetic = v => typeof v === 'string' && v.length > 4 && v.length <= 200 &&
    v.startsWith('SYN-') && !/[^A-Za-z0-9-]/.test(v);
  if (simulatedSession === 'SYN-EXPIRED') return respond('sessao_expirada');
  if (simulatedSession !== 'SYN-DGE-PRA' && simulatedSession !== 'SYN-CONSELHO') {
    return respond('acesso_negado');
  }
  const fields = operation === 'catalogo' ? ['pagina','revisao_biblioteca'] :
    operation === 'detalhe' ? ['descritor','revisao_biblioteca'] : null;
  if (!fields || !exact(request,base.concat(fields))) return respond('consulta_invalida');
  if (request.contrato !== contract) return respond('contrato_incompativel');
  if (!Number.isSafeInteger(request.edicao) || !synthetic(request.componente) || !synthetic(request.etapa)) {
    return respond('consulta_invalida');
  }
  const {componente, etapa} = request;
  const common = componente === 'SYN-LP' && etapa === 'SYN-6';
  const allowed = common || (simulatedSession === 'SYN-DGE-PRA' ?
    componente === 'SYN-LP' && etapa === 'SYN-8' : componente === 'SYN-MAT' && etapa === 'SYN-8');
  if (!allowed) return respond('acesso_negado');
  if (request.edicao !== 2026) return respond('edicao_nao_suportada');
  if (operation === 'catalogo') {
    if (!Number.isSafeInteger(request.pagina) || request.pagina < 1 || request.pagina > 1000) {
      return respond('consulta_invalida');
    }
    if (request.revisao_biblioteca === null) {
      if (request.pagina !== 1) return respond('consulta_invalida');
    } else if (!synthetic(request.revisao_biblioteca)) return respond('consulta_invalida');
  } else if (!synthetic(request.descritor) || !synthetic(request.revisao_biblioteca)) {
    return respond('consulta_invalida');
  }
  if (request.revisao_biblioteca !== null && request.revisao_biblioteca !== revision) {
    return respond('versao_alterada');
  }
  try {
    // The v59 boundary supplies a validated source; never fall back after its failure.
    const snapshot = snapshotProvider();
    if (snapshot.biblioteca !== 'v11' || snapshot.revisao !== revision || !Array.isArray(snapshot.rows)) {
      return respond('falha_temporaria');
    }
    const context = {edicao:2026, componente, etapa, biblioteca:'v11', revisao_biblioteca:revision};
    // Project only the authorized context before selecting a page or detail.
    const rows = snapshot.rows.filter(r => r.componente === componente && r.etapa === etapa);
    if (operation === 'catalogo') {
      const pagina = request.pagina;
      rows.sort((a,b) => a.descritor < b.descritor ? -1 : a.descritor > b.descritor ? 1 : 0);
      const resultados = rows.slice((pagina-1)*pageSize,pagina*pageSize).map(r =>
        ({descritor:r.descritor, titulo:r.proposta.titulo, estado:draft}));
      return respond(resultados.length ? 'consulta' : 'sem_resultados', {...context,
        pagina, por_pagina:pageSize, total:rows.length, resultados});
    }
    const row = rows.find(r => r.descritor === request.descritor);
    if (!row) return respond('sem_proposta',{...context, proposta:null});
    const proposta = {};
    for (const key of ['titulo','materiais','retomada','nova_evidencia','criterio_observavel',
      'adaptacao','duracao_estimada']) proposta[key] = row.proposta[key];
    return respond(draft,{...context, descritor:row.descritor, proposta});
  } catch (_) {
    return respond('falha_temporaria');
  }
}
