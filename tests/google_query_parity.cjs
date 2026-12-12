// Node executes the exact .gs sources in a sandbox, without Google services.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const guard = require('../prototypes/consumer_bridge/client.cjs');
const root = path.join(__dirname,'../prototypes/google_query');
const ctx = vm.createContext({});
for (const name of ['Fixture.gs','Query.gs','SelfTest.gs']) {
  vm.runInContext(fs.readFileSync(path.join(root,name),'utf8'),ctx,{filename:name});
}
const canonical = v => JSON.parse(JSON.stringify(v));
const vectors = JSON.parse(fs.readFileSync(0,'utf8'));
let guarded = 0;
const codes = {acesso_negado:403,sessao_expirada:401,consulta_invalida:400,
  contrato_incompativel:409,versao_alterada:409,edicao_nao_suportada:400,falha_temporaria:503};
const results = vectors.map(({op,request,session}) => {
  const before = JSON.stringify(request);
  const reply = canonical(ctx.motorV58Simulate_(op,request,session));
  assert.equal(JSON.stringify(request),before,'request mutated');
  let valid = true;
  try {guard.checkRequest(op,request);} catch (_) {valid = false;}
  if (valid) {
    guard.validate(op,request,codes[reply.estado] || 200,reply);
    guarded++;
  }
  return reply;
});
const self = canonical(ctx.motorV58SyntheticSelfTest());
assert.equal(self.passed,true);
const req = {contrato:'1.0-candidate',edicao:2026,componente:'SYN-LP',etapa:'SYN-6',
  descritor:'SYN-D00',revisao_biblioteca:'SYN-v11-r1'};
const run = () => ctx.motorV58Simulate_('detalhe',req,'SYN-DGE-PRA');
const baseline = canonical(run());
const changed = run();changed.proposta.titulo = 'SYN-TAMPERED';
assert.deepEqual(canonical(run()),baseline,'result mutation affected fixture');
const source = ctx.motorV58Fixture_;
ctx.motorV58Fixture_ = () => {throw Error('private-source-path');};
let fault = canonical(run());
assert.equal(fault.estado,'falha_temporaria');
assert.ok(!JSON.stringify(fault).includes('private-source-path'));
assert.ok(!('proposta' in fault));
ctx.motorV58Fixture_ = () => ({...source(),revisao:'SYN-OTHER'});
assert.deepEqual(canonical(run()),fault);
ctx.motorV58Fixture_ = source;
assert.deepEqual(canonical(run()),baseline);
process.stdout.write(JSON.stringify({results,guarded,self,extra_checks:4}));
