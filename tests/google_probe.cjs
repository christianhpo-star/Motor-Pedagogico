// Node VM test doubles only: does not execute Google's runtime or authorize access.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname,'../prototypes/google_probe/IdentityProbe.gs'),'utf8');
const marker = 'MOTOR_PEDAGOGICO_PROBE_V55';
const base = {MOTOR_PROBE_EXPECTED_ACTIVE:'tester@example.invalid',
  MOTOR_PROBE_EXPECTED_EFFECTIVE:'tester@example.invalid', MOTOR_PROBE_MODE:'synthetic_marker',
  MOTOR_PROBE_MARKER_ID:'synthetic_marker_55'};
function run(options = {}) {
  const p = {...base,...options.props};
  let reads = 0, blobs = 0;
  const c = vm.createContext({
    PropertiesService:{getScriptProperties:()=>({getProperty:k=>p[k]??null})},
    Session:{getActiveUser:()=>({getEmail:()=>options.active??base.MOTOR_PROBE_EXPECTED_ACTIVE}),
      getEffectiveUser:()=>({getEmail:()=>options.effective??base.MOTOR_PROBE_EXPECTED_EFFECTIVE})},
    DriveApp:{getFileById(id){reads++;assert.equal(id,base.MOTOR_PROBE_MARKER_ID);
      if(options.fail) throw Error('restricted synthetic detail');
      return {getMimeType:()=>options.mime??'text/plain',getSize:()=>options.size??marker.length,
        getBlob:()=>{blobs++;return {getDataAsString:()=>options.content??marker};}};
    }}
  });
  const result = vm.runInContext(source+'\nmotorV55Probe()',c);
  return {result:JSON.parse(JSON.stringify(result)),reads,blobs};
}
const tests = {
  'exact expected identity and marker':()=>{const r=run();assert.equal(r.result.marker,'read_confirmed');assert.equal(r.result.same_identity,true);assert.equal(r.reads,1);},
  'unknown active identity no read':()=>{const r=run({active:''});assert.equal(r.result.verdict,'inconclusive');assert.equal(r.reads,0);},
  'unknown effective identity no read':()=>{const r=run({effective:''});assert.equal(r.result.verdict,'inconclusive');assert.equal(r.reads,0);},
  'unexpected active identity no read':()=>{const r=run({active:'other@example.invalid'});assert.equal(r.result.verdict,'unexpected_identity');assert.equal(r.reads,0);},
  'unexpected effective identity no read':()=>{const r=run({effective:'other@example.invalid'});assert.equal(r.result.verdict,'unexpected_identity');assert.equal(r.reads,0);},
  'distinct expected identities not conflated':()=>{const r=run({effective:'owner@example.invalid',props:{MOTOR_PROBE_EXPECTED_EFFECTIVE:'owner@example.invalid'}});assert.equal(r.result.same_identity,false);assert.equal(r.result.marker,'read_confirmed');},
  'identity only no drive access':()=>{const r=run({props:{MOTOR_PROBE_MODE:'identity_only'}});assert.equal(r.result.verdict,'identity_observed');assert.equal(r.reads,0);},
  'missing config no read':()=>{const r=run({props:{MOTOR_PROBE_EXPECTED_ACTIVE:null}});assert.equal(r.reads,0);},
  'unexpected mode no read':()=>{assert.equal(run({props:{MOTOR_PROBE_MODE:'other'}}).reads,0);},
  'invalid marker id no read':()=>{assert.equal(run({props:{MOTOR_PROBE_MARKER_ID:'https://example.invalid'}}).reads,0);},
  'wrong type no blob read':()=>{const r=run({mime:'application/pdf'});assert.equal(r.result.marker,'unexpected_file');assert.equal(r.blobs,0);},
  'wrong size no blob read':()=>{const r=run({size:3000});assert.equal(r.result.marker,'unexpected_file');assert.equal(r.blobs,0);},
  'wrong marker not accepted':()=>{assert.equal(run({content:'different'}).result.marker,'unexpected_file');},
  'read failure sanitized':()=>{const r=run({fail:true});assert.equal(r.result.marker,'read_not_confirmed');assert(!JSON.stringify(r.result).includes('restricted'));},
  'result has no account or file identifier':()=>{const s=JSON.stringify(run().result);assert(!s.includes('@'));assert(!s.includes(base.MOTOR_PROBE_MARKER_ID));}
};
let count=0;
for(const [name,test] of Object.entries(tests)){test();count++;console.log('PASS '+name);}
console.log(`${count}/${Object.keys(tests).length} passed (Node mocks, not Apps Script)`);
