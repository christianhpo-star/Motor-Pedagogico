/** Synthetic mirror of the v53 fixture only. No real library or file access.
 * Each invocation returns an independent snapshot, with no persistent state.
 */
function motorV58Fixture_() {
  const fields = ['titulo','materiais','retomada','nova_evidencia',
    'criterio_observavel','adaptacao','duracao_estimada'];
  const rows = [];
  for (let i = 0; i < 30; i++) {
    const suffix = String(i).padStart(2,'0');
    for (const etapa of ['SYN-6','SYN-8']) {
      const proposta = {};
      for (const field of fields) proposta[field] = 'SYN-' + field + '-' + suffix;
      rows.push({descritor:'SYN-D'+suffix, componente:i < 26 ? 'SYN-LP' : 'SYN-MAT',
        etapa, proposta});
    }
  }
  return {biblioteca:'v11', revisao:'SYN-v11-r1', rows};
}
