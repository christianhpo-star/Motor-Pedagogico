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
same=false; assert.equal(run().stage,'identity');
same=true; busy=true; assert.equal(run().stage,'lock');
busy=false; assert.equal(run().stage,'create');
assert.deepEqual(calls,[[id,id,false,true,26]]);
ambiguous=false;
file.permissions.push({type:'domain',role:'reader'});
assert.equal(run().stage,'privacy');
file.permissions=[owner]; file.isAppAuthorized=false;
assert.equal(run().stage,'authorization');
file.isAppAuthorized=true; file.size='27';
assert.equal(run().marker,'unexpected_file');
assert.equal(reads,0);
file.size='26'; body=body.replace('55','54');
assert.equal(run().marker,'unexpected_file');
body=body.replace('54','55');
let log;
const r=vm.runInNewContext(consumer+'\nrunMotorV57()',{MotorProbe:ctx,console:{log:s=>{log=s;}}});
assert.equal(r.marker,'read_confirmed');
assert.ok(!log.includes(id));
assert.equal(creates,1);
assert.ok(calls.slice(1).every(k=>k===id));
console.log('PASS v57 synthetic guards and consumer');
