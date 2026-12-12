/* Node wire QA against a fixture server started by the Python harness. */
const assert = require('node:assert/strict');
const http = require('node:http');
const {validate} = require('../prototypes/consumer_bridge/client.cjs');
const base = {contrato:'1.0-candidate',edicao:2026,componente:'SYN-LP',etapa:'SYN-6'};
const endpoint = process.env.MOTOR_QA_PORT;
const tokens = [process.env.MOTOR_QA_DGE,process.env.MOTOR_QA_CCA];
const cat = {...base,pagina:1,revisao_biblioteca:null};
const detail = {...base,descritor:'SYN-D00',revisao_biblioteca:'SYN-v11-r1'};
function post(op,req,token) {
  return new Promise((resolve,reject)=>{
    const body=JSON.stringify(req);
    const request=http.request({hostname:'127.0.0.1',port:endpoint,path:'/candidate/v1/'+op,method:'POST',
      headers:{'Content-Type':'application/json','Content-Length':Buffer.byteLength(body),'Authorization':'Bearer '+token},timeout:3000},res=>{
      let raw='';res.setEncoding('utf8');res.on('data',s=>raw+=s);
      res.on('end',()=>{try{resolve([res.statusCode,JSON.parse(raw)]);}catch(e){reject(e);}});
    });request.on('error',reject);request.on('timeout',()=>request.destroy(new Error('timeout')));request.end(body);
  });
}
async function checked(op,req,token){const [code,reply]=await post(op,req,token);return validate(op,req,code,reply);}
async function main(){
  const a=await checked('catalogo',cat,tokens[0]);
  const b=await checked('catalogo',{...cat,pagina:2,revisao_biblioteca:a.revisao_biblioteca},tokens[0]);
  assert.equal(a.resultados.length+b.resultados.length,26);
  const d=await checked('detalhe',detail,tokens[0]);
  assert.deepEqual(d,await checked('detalhe',detail,tokens[1]));
  assert.equal((await checked('detalhe',{...detail,etapa:'SYN-8'},tokens[1])).estado,'acesso_negado');
  assert.equal((await checked('detalhe',{...detail,descritor:'SYN-D99'},tokens[0])).estado,'sem_proposta');
  assert.equal((await checked('detalhe',{...detail,revisao_biblioteca:'SYN-OLD'},tokens[0])).estado,'versao_alterada');
  // Defensive checks on corrupted or context-mismatched replies.
  for(const changed of [{...d,ativar:true},{...d,etapa:'SYN-8'},{...d,revisao_biblioteca:'SYN-OLD'},
      {...d,proveniencia:'private'},{...d,proposta:{...d.proposta,extra:'private'}},{...d,descritor:'SYN-D01'}])
    assert.throws(()=>validate('detalhe',detail,200,changed));
  assert.throws(()=>validate('detalhe',detail,503,d));
  assert.throws(()=>validate('catalogo',cat,200,{...a,resultados:[a.resultados[0],...a.resultados.slice(0,-1)]}));
  assert.throws(()=>validate('catalogo',cat,200,{...a,total:1}));
  assert.throws(()=>validate('catalogo',{...cat,aluno:'SYN-PESSOA'},200,a));
  console.log('PASS: Node/Python wire parity, context, pagination, version and 10 invalid reply/request cases');
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
