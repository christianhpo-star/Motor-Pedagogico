'use strict';
// Executes exact .gs files; real SHA-256 via Node in place of Utilities.
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname,'../prototypes/google_query');
const guard = require('../prototypes/consumer_bridge/client.cjs');
const sha = s => crypto.createHash('sha256').update(s,'utf8').digest('hex');
let digests = 0;
const ctx = vm.createContext({Utilities:{DigestAlgorithm:{SHA_256:'SHA_256'},Charset:{UTF_8:'UTF_8'},
  computeDigest(algorithm,text,charset) {
    assert.equal(algorithm,'SHA_256');assert.equal(charset,'UTF_8');digests++;
    return Array.from(crypto.createHash('sha256').update(text,'utf8').digest(),b=>b>127?b-256:b);
  }}});
for (const name of ['Fixture.gs','Query.gs','SelfTest.gs','Snapshot.gs','SnapshotPin.gs','SnapshotTest.gs']) {
  vm.runInContext(fs.readFileSync(path.join(root,name),'utf8'),ctx,{filename:name});
}
const raw = fs.readFileSync(path.join(root,'snapshot.synthetic.json'),'utf8');
const plain = v => JSON.parse(JSON.stringify(v));
const pin = plain(ctx.motorV59SyntheticPin_());
const serialize = v => ctx.motorV59Canonical_(v);
const repin = (text,changes={}) => ({...pin,bytes:Buffer.byteLength(text,'utf8'),sha256:sha(text),...changes});
const validate = (text=raw,p=pin) => ctx.motorV59ValidateSnapshot_(text,p);
const reject = (text,p=pin) => assert.throws(()=>validate(text,p),/snapshot_invalido/);
const altered = (mutate,changes={}) => {const s=JSON.parse(raw);mutate(s);const text=serialize(s);reject(text,repin(text,changes));};
const a='SYN-DGE-PRA',b='SYN-CONSELHO';
const base={contrato:'1.0-candidate',edicao:2026,componente:'SYN-LP',etapa:'SYN-6'};
const detail={...base,descritor:'SYN-D00',revisao_biblioteca:pin.revisao};
const query = (text=raw,request=detail,session=a,op='detalhe') => plain(ctx.motorV59Query_(op,request,session,text));
const expected = query();
const tests = {
  'file is reproducible and pinned':()=>{assert.equal(ctx.motorV59FixtureText_(),raw);assert.equal(sha(raw),pin.sha256);assert.equal(Buffer.byteLength(raw),pin.bytes);assert.equal(pin.descritores,30);assert.equal(pin.contextos,60);},
  'valid source is immutable throughout':()=>{const s=validate();assert.equal(s.rows.length,60);assert(Object.isFrozen(s)&&Object.isFrozen(s.rows)&&Object.isFrozen(s.rows[0])&&Object.isFrozen(s.rows[0].proposta));assert.throws(()=>{s.rows[0].proposta.titulo='SYN-TAMPERED';},TypeError);},
  'changed bytes cannot reuse trusted pin':()=>reject(raw.replace('SYN-titulo-00','SYN-titulo-XX')),
  'absent and wrong source type':()=>{for(const v of [null,{},[],123])reject(v);},
  'wrong byte count rejected before hashing':()=>{const n=digests;reject(raw,{...pin,bytes:pin.bytes+1});assert.equal(n,digests);},
  'maximum byte bound':()=>reject(raw,{...pin,bytes:2097153}),
  'invalid pin and unknown pin fields':()=>{for(const p of [null,{}, {...pin,sha256:'bad'}, {...pin,contextos:5001},{...pin,extra:true}])reject(raw,p);},
  'malformed JSON even with matching digest':()=>{const text='{"';reject(text,repin(text));},
  'whitespace not canonical':()=>{const text=' '+raw;reject(text,repin(text));},
  'duplicate JSON object key even with matching digest':()=>{const text=raw.replace('"edicao":2026','"edicao":2026,"edicao":2026');assert.equal(JSON.parse(text).edicao,2026);reject(text,repin(text));},
  'noncanonical integer spelling':()=>{const text=raw.replace('"edicao":2026','"edicao":2026.0');reject(text,repin(text));},
  'non-ASCII and BOM':()=>{for(const text of ['\ufeff'+raw,raw.replace('SYN-titulo-00','SYN-titulo-\u00e9')])reject(text,repin(text));},
  'wrong revision and edition':()=>{altered(s=>{s.revisao='SYN-OLD';});altered(s=>{s.edicao=2027;});},
  'unknown root field':()=>altered(s=>{s.source='SYN-PRIVATE';}),
  'extra row and missing row':()=>{altered(s=>{s.rows.push(s.rows[0]);});altered(s=>{s.rows.pop();});},
  'duplicate context even with new counts':()=>altered(s=>{s.rows.splice(1,0,s.rows[0]);},{contextos:61}),
  'unsorted context':()=>altered(s=>{[s.rows[0],s.rows[1]]=[s.rows[1],s.rows[0]];}),
  'component conflict for one descriptor':()=>altered(s=>{s.rows[1].componente='SYN-MAT';}),
  'distinct descriptor count mismatch':()=>reject(raw,{...pin,descritores:29}),
  'extra restricted row field and forbidden activation':()=>{altered(s=>{s.rows[0].origem='SYN-PRIVATE';});altered(s=>{s.rows[0].ativar=true;});},
  'missing or extra proposal fields':()=>{altered(s=>{delete s.rows[0].proposta.titulo;});altered(s=>{s.rows[0].proposta.aluno='SYN-PESSOA';});},
  'non-synthetic or empty text':()=>{for(const v of ['','SYN-','arbitrary',null,true,'SYN-X\n'])altered(s=>{s.rows[0].proposta.titulo=v;});},
  'source error never becomes empty or fixture fallback':()=>{for(const text of [null,'',raw.replace('SYN-titulo-00','SYN-titulo-XX')]){const r=query(text);assert.equal(r.estado,'falha_temporaria');assert(!('proposta' in r));guard.validate('detalhe',detail,503,r);}},
  'denied invalid and stale requests do not access source':()=>{const n=digests;assert.equal(query(null,detail,null).estado,'acesso_negado');assert.equal(query(null,{...detail,nota:10}).estado,'consulta_invalida');assert.equal(query(null,{...detail,revisao_biblioteca:'SYN-OLD'}).estado,'versao_alterada');assert.equal(digests,n);},
  'response mutation does not affect next consultation':()=>{const r=query();r.proposta.titulo='SYN-TAMPERED';assert.deepEqual(query(),expected);},
  'digest service failure is sanitized and recoverable':()=>{const saved=ctx.Utilities.computeDigest;ctx.Utilities.computeDigest=()=>{throw Error('private-digest-detail');};const r=query();assert.equal(r.estado,'falha_temporaria');assert(!JSON.stringify(r).includes('private-digest-detail'));ctx.Utilities.computeDigest=saved;assert.deepEqual(query(),expected);},
  'fixed self-tests v58 and v59':()=>{assert.equal(ctx.motorV58SyntheticSelfTest().passed,true);assert.equal(ctx.motorV59SyntheticSelfTest().passed,true);}
};
for(const [name,test] of Object.entries(tests)){test();console.log('PASS '+name);}
let comparisons=0,guarded=0;
const states={acesso_negado:403,sessao_expirada:401,consulta_invalida:400,contrato_incompativel:409,versao_alterada:409,edicao_nao_suportada:400,falha_temporaria:503};
function compare(op,request,session){
 const old=plain(ctx.motorV58Simulate_(op,request,session));
 const next=query(raw,request,session,op);
 assert.deepEqual(next,old);comparisons++;
 guard.validate(op,request,states[next.estado]||200,next);guarded++;
}
for(const session of [a,b,null,'SYN-EXPIRED'])for(const componente of ['SYN-LP','SYN-MAT'])for(const etapa of ['SYN-6','SYN-8']){
 const request={...base,componente,etapa};
 for(const pagina of [1,2,3])compare('catalogo',{...request,pagina,revisao_biblioteca:pagina===1?null:pin.revisao},session);
 for(let i=0;i<31;i++)compare('detalhe',{...request,descritor:'SYN-D'+String(i).padStart(2,'0'),revisao_biblioteca:pin.revisao},session);
}
console.log(JSON.stringify({checks:Object.keys(tests).length,comparisons,guarded,contexts:pin.contextos,bytes:pin.bytes,sha256:pin.sha256}));
