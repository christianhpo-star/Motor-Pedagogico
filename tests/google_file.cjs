const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const src = fs.readFileSync('prototypes/google_file/Marker.gs','utf8');
const consumer = fs.readFileSync('prototypes/google_file/Consumer.gs','utf8');
const id = 'synthetic_00001';
let saved=null, creates=0, reads=0, busy=false, same=true, ambiguous=true;
let body='MOTOR_PEDAGOGICO_PROBE_V55';
const owner={type:'user',role:'owner'};
const file={id,name:'motor-v57.txt',appProperties:{motor:'v57'},mimeType:'text/plain',
 size:'26',ownedByMe:true,shared:false,trashed:false,isAppAuthorized:true,
 permissions:[owner],capabilities:{canDownload:true}};
file.sha256Checksum=require('node:crypto').createHash('sha256').update(body).digest('hex');
const calls=[];
const Files={
 generateIds:()=>({ids:[id]}),
 create(meta,blob,opts){
   creates++;
   calls.push([saved,meta.id,'parents' in meta,opts.ignoreDefaultVisibility,blob.getBytes().length]);
   if(ambiguous) throw Error('private detail');
   return {id};
 },
 get(key,opts){
   calls.push(key);
   if(!opts.alt) return file;
   reads++;
   return body;
 }
};
const ctx=vm.createContext({Drive:{Files},Utilities:{newBlob:s=>({getBytes:()=>Array.from(Buffer.from(s))})},
 motorV56IdentityProbe:()=>({same_identity:same,verdict:'identity_observed'}),
 LockService:{getScriptLock:()=>({tryLock:()=>!busy,releaseLock(){}})},
 PropertiesService:{getScriptProperties:()=>({getProperty:()=>saved,setProperty:(k,v)=>{saved=v;}})}});
vm.runInContext(src,ctx);
const run=ctx.motorV57Marker;
assert.equal(run().stage,'reservation');
assert.equal(creates,0);
saved=id;
const digest=file.sha256Checksum;
file.sha256Checksum='bad';
assert.equal(run().checksum,false);
assert.equal(reads,0);
file.sha256Checksum=digest;
const get=Files.get;
let message;
Files.get=(key,opts)=>{
 if(!opts.alt || !message) return get(key,opts);
 assert.equal(key,id);
 throw new Error(message);
};
for(const msg of ['Response Code: 403. Message: '+body,'Response Code: 200. Message: '+body+'X','private detail']){
 message=msg;
 const r=run();
 assert.equal(r.marker,'read_not_confirmed');
 assert.ok(!JSON.stringify(r).includes(msg));
}
message='Response Code: 200. Message: '+body;
assert.equal(run().marker,'read_confirmed');
message='Código de resposta: 200. Mensagem: '+body;
assert.equal(run().marker,'read_confirmed');
message='Erro 403 com 200. Mensagem: '+body;
assert.equal(run().marker,'read_not_confirmed');
message='Código de resposta: 200. Mensagem: '+body+'.';
assert.equal(run().marker,'read_confirmed');
message='Response Code: 200. Message: '+body+'X.';
assert.equal(run().marker,'read_not_confirmed');
message=null;
assert.equal(run().marker,'read_confirmed');
assert.equal(creates,0);
console.log('PASS v57 read-only retry and strict HTTP envelope');
