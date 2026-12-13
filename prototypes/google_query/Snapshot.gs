/** Candidate v59 canonical synthetic snapshot boundary; not authorization.
 * Text must be the exact canonical ASCII JSON bytes from the pinned source.
 * The pin is trusted server configuration, never a value supplied by a client.
 * No file access, deployment, network, or persistent state.
 */
function motorV59Canonical_(value) {
  if (Array.isArray(value)) return '[' + value.map(motorV59Canonical_).join(',') + ']';
  if (value !== null && typeof value === 'object') {
    return '{' + Object.keys(value).sort().map(k => JSON.stringify(k) + ':' +
      motorV59Canonical_(value[k])).join(',') + '}';
  }
  return JSON.stringify(value);
}

/** Utilities is a scope-free digest service; Node tests use actual SHA-256. */
function motorV59Digest_(text) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, text,
    Utilities.Charset.UTF_8).map(b => (b & 255).toString(16).padStart(2,'0')).join('');
}

function motorV59FixtureText_() {
  const source = motorV58Fixture_();
  return motorV59Canonical_({schema:'1.0-synthetic', edicao:2026,
    biblioteca:source.biblioteca, revisao:source.revisao, rows:source.rows});
}

/** Validate the whole source before handing an immutable copy to the engine.
 * The exact pin binds revision, edition, counts and bytes independently.
 * Reject unknown fields, noncanonical JSON (including duplicate object keys),
 * non-synthetic strings, inconsistent descriptor components and duplicate contexts.
 */
function motorV59ValidateSnapshot_(raw, pin) {
  const fail = () => {throw new Error('snapshot_invalido');};
  const exact = (v, keys) => v !== null && typeof v === 'object' && !Array.isArray(v) &&
    Object.keys(v).length === keys.length && keys.every(k => Object.prototype.hasOwnProperty.call(v,k));
  const label = v => typeof v === 'string' && v.length > 4 && v.length <= 200 &&
    v.startsWith('SYN-') && !/[^A-Za-z0-9-]/.test(v);
  const draft = v => typeof v === 'string' && v.length > 4 && v.length <= 200 &&
    v.startsWith('SYN-') && !/[^A-Za-z0-9_-]/.test(v);
  const count = v => Number.isSafeInteger(v) && v > 0 && v <= 5000;
  if (!exact(pin,['schema','edicao','biblioteca','revisao','bytes','sha256','descritores','contextos']) ||
      pin.schema !== '1.0-synthetic' || pin.edicao !== 2026 || pin.biblioteca !== 'v11' ||
      !label(pin.revisao) || !count(pin.descritores) || !count(pin.contextos) ||
      pin.descritores > pin.contextos || !Number.isSafeInteger(pin.bytes) ||
      pin.bytes <= 0 || pin.bytes > 2097152 || typeof pin.sha256 !== 'string' ||
      pin.sha256.length !== 64 || /[^0-9a-f]/.test(pin.sha256)) fail();
  if (typeof raw !== 'string' || raw.length !== pin.bytes || /[^\x20-\x7e]/.test(raw) ||
      motorV59Digest_(raw) !== pin.sha256) fail();
  let source;
  try {source = JSON.parse(raw);} catch (_) {fail();}
  if (!exact(source,['schema','edicao','biblioteca','revisao','rows']) ||
      source.schema !== pin.schema || source.edicao !== pin.edicao ||
      source.biblioteca !== pin.biblioteca || source.revisao !== pin.revisao ||
      !Array.isArray(source.rows) || source.rows.length !== pin.contextos) fail();
  const fields = ['titulo','materiais','retomada','nova_evidencia','criterio_observavel',
    'adaptacao','duracao_estimada'];
  const components = new Map();
  let previous = '';
  for (const row of source.rows) {
    if (!exact(row,['descritor','componente','etapa','proposta']) ||
        !label(row.descritor) || !label(row.componente) || !label(row.etapa) ||
        !exact(row.proposta,fields) || !fields.every(k => draft(row.proposta[k]))) fail();
    const key = row.descritor + '/' + row.etapa;
    if (key <= previous) fail();
    previous = key;
    if (components.has(row.descritor) && components.get(row.descritor) !== row.componente) fail();
    components.set(row.descritor,row.componente);
    Object.freeze(row.proposta);
    Object.freeze(row);
  }
  if (components.size !== pin.descritores || motorV59Canonical_(source) !== raw) fail();
  Object.freeze(source.rows);
  return Object.freeze(source);
}

/** Fixed-source rehearsal. Never accept the pin from a request or fall back
 * to the generated fixture if the supplied source is absent or corrupted.
 * v58's simulated labels still are not credentials or real grants.
 */
function motorV59Query_(operation, request, simulatedSession, raw) {
  return motorV58Simulate_(operation,request,simulatedSession,
    () => motorV59ValidateSnapshot_(raw,motorV59SyntheticPin_()));
}
