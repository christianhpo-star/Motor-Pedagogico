/* Candidate response guard for the synthetic inter-product rehearsal.
 * No network, credentials, browser data, or operational record mutation.
 * A future server-side consumer supplies transport and authenticates locally.
 */
const MotorConsumerCandidate = (() => {
  const CONTRACT = '1.0-candidate';
  const PAGE = 25;
  const DRAFT = 'rascunho_para_revisao_docente';
  const BASE = ['contrato','edicao','componente','etapa'];
  const FLAGS = ['aplicar','ativar','inferencia_relacional'];
  const ENVELOPE = ['contrato','estado','requer_revisao_docente',...FLAGS];
  const CONTEXT = ['edicao','componente','etapa','biblioteca','revisao_biblioteca'];
  const FIELDS = ['titulo','materiais','retomada','nova_evidencia','criterio_observavel','adaptacao','duracao_estimada'];
  const ERRORS = Object.freeze({acesso_negado:403,sessao_expirada:401,consulta_invalida:400,
    contrato_incompativel:409,versao_alterada:409,edicao_nao_suportada:400,falha_temporaria:503});
  const exact = (x, keys) => x !== null && typeof x === 'object' && !Array.isArray(x) &&
    Object.keys(x).length === keys.length && keys.every(k => Object.hasOwn(x,k));
  const synthetic = x => typeof x === 'string' && /^SYN-[A-Za-z0-9-]+$/.test(x) && x.length <= 200;
  const proposalText = x => typeof x === 'string' && /^SYN-[A-Za-z0-9_-]+$/.test(x) && x.length <= 200;
  const fail = () => { throw new Error('Resposta candidata incompatível. Preserve o registro local.'); };
  function checkRequest(op, req) {
    const fields = op === 'catalogo' ? ['pagina','revisao_biblioteca'] : op === 'detalhe' ? ['descritor','revisao_biblioteca'] : null;
    if (!fields || !exact(req,[...BASE,...fields]) || req.contrato !== CONTRACT || req.edicao !== 2026 ||
        !synthetic(req.componente) || !synthetic(req.etapa)) fail();
    if (op === 'catalogo') {
      if (!Number.isInteger(req.pagina) || req.pagina < 1 || req.pagina > 1000 ||
          (req.revisao_biblioteca === null ? req.pagina !== 1 : !synthetic(req.revisao_biblioteca))) fail();
    } else if (!synthetic(req.descritor) || !synthetic(req.revisao_biblioteca)) fail();
  }
  function validate(op, req, status, reply) {
    checkRequest(op,req);
    if (!reply || reply.contrato !== CONTRACT || reply.requer_revisao_docente !== true ||
        FLAGS.some(k => reply[k] !== false)) fail();
    const state = reply.estado;
    if (Object.hasOwn(ERRORS,state)) {
      if (status !== ERRORS[state] || !exact(reply,ENVELOPE)) fail();
      return reply;
    }
    if (status !== 200 || reply.edicao !== req.edicao || reply.componente !== req.componente ||
        reply.etapa !== req.etapa || reply.biblioteca !== 'v11' || !synthetic(reply.revisao_biblioteca) ||
        (req.revisao_biblioteca !== null && reply.revisao_biblioteca !== req.revisao_biblioteca)) fail();
    if (op === 'catalogo') {
      if (!['consulta','sem_resultados'].includes(state) ||
          !exact(reply,[...ENVELOPE,...CONTEXT,'pagina','por_pagina','total','resultados']) ||
          reply.pagina !== req.pagina || reply.por_pagina !== PAGE || !Number.isSafeInteger(reply.total) ||
          reply.total < 0 || !Array.isArray(reply.resultados)) fail();
      const expected = Math.max(0,Math.min(PAGE,reply.total-(reply.pagina-1)*PAGE));
      if (reply.resultados.length !== expected || state !== (expected ? 'consulta' : 'sem_resultados')) fail();
      let previous = '';
      for (const r of reply.resultados) {
        if (!exact(r,['descritor','titulo','estado']) || !synthetic(r.descritor) ||
            !proposalText(r.titulo) || r.estado !== DRAFT || r.descritor <= previous) fail();
        previous = r.descritor;
      }
    } else if (state === 'sem_proposta') {
      if (!exact(reply,[...ENVELOPE,...CONTEXT,'proposta']) || reply.proposta !== null) fail();
    } else if (state !== DRAFT || !exact(reply,[...ENVELOPE,...CONTEXT,'descritor','proposta']) ||
        reply.descritor !== req.descritor || !exact(reply.proposta,FIELDS) ||
        FIELDS.some(k => !proposalText(reply.proposta[k]))) fail();
    return reply;
  }
  return Object.freeze({validate,checkRequest});
})();
if (typeof module !== 'undefined') module.exports = MotorConsumerCandidate;
