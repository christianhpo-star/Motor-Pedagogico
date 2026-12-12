'use strict';
// Loaded only by the explicit loopback server. Nothing persisted or sent off host.
(() => {
  const meta = document.querySelector('meta[name="motor-local-token"]');
  if (!meta || !meta.content) throw new Error('Sessão local indisponível.');
  const token = meta.content;
  meta.remove();
  async function request(route, body, signal) {
    const controller = new AbortController();
    const cancel = () => controller.abort();
    if (signal?.aborted) cancel();
    else signal?.addEventListener('abort',cancel,{once:true});
    let timedOut=false;
    const deadline=setTimeout(()=>{timedOut=true;controller.abort();},12000);
    try {
      const response = await fetch('/local/v1/' + route, {
        method:'POST', cache:'no-store', credentials:'same-origin', redirect:'error', signal:controller.signal,
        headers:{'Content-Type':'application/json','X-Motor-Session':token}, body:JSON.stringify(body)
      });
      if (!response.ok) {
        const error = new Error(response.status===403?'Sessão local encerrada ou acesso negado.':'Não foi possível consultar a biblioteca.');
        error.denied = response.status===403;
        throw error;
      }
      const data = await response.json();
      if (data.aplicar!==false || data.ativar!==false || data.inferencia_relacional!==false || data.biblioteca!=='v11' || data.edicao!==2026)
        throw new Error('Resposta incompatível com o contrato local.');
      return data;
    } catch(error) {
      if (timedOut) throw new Error('Tempo limite da consulta local.');
      throw error;
    } finally {
      clearTimeout(deadline); signal?.removeEventListener('abort',cancel);
    }
  }
  window.motorLocal = Object.freeze({
    async catalog(signal) {
      const data = await request('catalog',{edicao:2026},signal);
      if (!Array.isArray(data.resultados)) throw new Error('Catálogo inválido.');
      const result = data.resultados.map(row => {
        if (row.estado!=='rascunho_para_revisao_docente' || !['descritor','componente','etapa','titulo'].every(k=>typeof row[k]==='string' && row[k].trim())) throw new Error('Registro incompatível.');
        return {id:JSON.stringify([row.descritor,row.componente,row.etapa]),code:row.descritor,component:row.componente,stage:row.etapa,title:row.titulo};
      });
      if (new Set(result.map(x=>x.id)).size!==result.length) throw new Error('Contexto duplicado.');
      return result;
    },
    async detail(item,signal) {
      const data = await request('detail',{edicao:2026,descritor:item.code,componente:item.component,etapa:item.stage},signal);
      if (data.descritor!==item.code || data.componente!==item.component || data.etapa!==item.stage || data.requer_revisao_docente!==true || data.estado!=='rascunho_para_revisao_docente' || !data.proposta) throw new Error('Proposta indisponível neste contexto.');
      const p = data.proposta;
      if (p.titulo!==item.title || !['retomada','materiais','adaptacao','nova_evidencia','criterio_observavel','duracao_estimada'].every(k=>typeof p[k]==='string' && p[k].trim())) throw new Error('Proposta incompleta ou divergente.');
      return {...item,duration:p.duracao_estimada,action:p.retomada,materials:p.materiais,adaptation:p.adaptacao,transfer:p.nova_evidencia,criterion:p.criterio_observavel};
    }
  });
})();
