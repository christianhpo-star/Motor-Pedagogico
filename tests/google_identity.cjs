// Local Node VM doubles, not evidence of institutional authorization.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '../prototypes/google_identity');
const source = fs.readFileSync(path.join(root, 'IdentityOnly.gs'), 'utf8');
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'appsscript.json'), 'utf8'));
const active = 'tester@example.invalid';
const other = 'other@example.invalid';
function run(options = {}) {
  const props = {MOTOR_PROBE_EXPECTED_ACTIVE: active,
    MOTOR_PROBE_EXPECTED_EFFECTIVE: active, ...options.props};
  const logs = [];
  const context = vm.createContext({
    PropertiesService: {getScriptProperties: () => ({getProperty: k => props[k] ?? null})},
    Session: {getActiveUser: () => ({getEmail: () => {
      if (options.fail) throw Error('private diagnostic');
      return options.active ?? active;
    }}), getEffectiveUser: () => ({getEmail: () => options.effective ?? active})},
    console: {log: value => logs.push(value)}
  });
  const result = JSON.parse(JSON.stringify(vm.runInContext(source + '\nrunMotorV56IdentityProbe()', context)));
  assert.equal(logs.length, 1);
  assert.deepEqual(JSON.parse(logs[0]), result);
  assert(!logs[0].includes('@'));
  assert(!logs[0].includes('private diagnostic'));
  return result;
}
const tests = {
  'minimal manifest': () => assert.deepEqual(manifest.oauthScopes, ['https://www.googleapis.com/auth/userinfo.email']),
  'no data or network services': () => assert(!/\b(DriveApp|SpreadsheetApp|UrlFetchApp|ScriptApp|doGet|doPost)\b/.test(source)),
  'expected identity': () => {const r = run(); assert.equal(r.verdict, 'identity_observed'); assert.equal(r.same_identity, true);},
  'distinct expected identities': () => {const r = run({effective: other, props: {MOTOR_PROBE_EXPECTED_EFFECTIVE: other}}); assert.equal(r.verdict, 'identity_observed'); assert.equal(r.same_identity, false);},
  'unexpected identity': () => assert.equal(run({active: other}).verdict, 'unexpected_identity'),
  'empty active identity': () => assert.equal(run({active: ''}).verdict, 'inconclusive'),
  'empty effective identity': () => assert.equal(run({effective: ''}).verdict, 'inconclusive'),
  'missing expected identity': () => assert.equal(run({props: {MOTOR_PROBE_EXPECTED_ACTIVE: null}}).configured, false),
  'sanitized runtime failure': () => assert.equal(run({fail: true}).verdict, 'inconclusive')
};
for (const [name, test] of Object.entries(tests)) {test(); console.log('PASS ' + name);}
console.log(`${Object.keys(tests).length}/${Object.keys(tests).length} passed (Node mocks, not Apps Script)`);
