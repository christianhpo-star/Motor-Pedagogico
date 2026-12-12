/** Experimental v57. No caller-supplied file, identity or destination.
 * The library owns the lock and durable reservation across invocations.
 * Never clear the reservation on errors, including an ambiguous upload.
 */
function motorV57Marker() {
  const out = {probe:'v57', identity:false, private_owner:false,
    app_authorized:false, marker:'not_tested', stage:'identity'};
  try {
    const who = motorV56IdentityProbe();
    if (who.verdict !== 'identity_observed' || who.same_identity !== true) return out;
    out.identity = true;
    out.stage = 'lock';
    const lock = LockService.getScriptLock();
    if (!lock.tryLock(5000)) return out;
    try {
      const expected = 'MOTOR_PEDAGOGICO_PROBE_V55';
      const id = reserveMarker57_(expected, out);
      out.stage = 'metadata';
      const f = Drive.Files.get(id, {fields:
        'id,name,mimeType,size,ownedByMe,shared,trashed,isAppAuthorized,permissions(type,role),capabilities(canDownload),appProperties'});
      if (f.id !== id || f.name !== 'motor-v57.txt' || f.trashed !== false ||
          !f.appProperties || f.appProperties.motor !== 'v57') return out;
      out.stage = 'privacy';
      const acl = f.permissions;
      if (f.ownedByMe !== true || f.shared !== false || !Array.isArray(acl) ||
          acl.length !== 1 || acl[0].type !== 'user' || acl[0].role !== 'owner') return out;
      out.private_owner = true;
      out.stage = 'authorization';
      if (f.isAppAuthorized !== true || !f.capabilities || f.capabilities.canDownload !== true) return out;
      out.app_authorized = true;
      out.stage = 'integrity';
      if (f.mimeType !== 'text/plain' || String(f.size) !== String(expected.length)) {
        out.marker = 'unexpected_file';
        return out;
      }
      out.stage = 'download';
      out.marker = 'read_not_confirmed';
      const media = Drive.Files.get(id, {alt:'media'});
      const bytes = typeof media === 'string' ? Utilities.newBlob(media).getBytes() : media.getBytes();
      const ok = bytes.length === expected.length &&
        bytes.every((b,i) => b === expected.charCodeAt(i));
      out.marker = ok ? 'read_confirmed' : 'unexpected_file';
      out.stage = 'completed';
    } finally {
      lock.releaseLock();
    }
  } catch (_) {
    // Return only the fixed stage. A failure does not establish ACL denial.
  }
  return out;
}

/** Called under the library lock. Existing reservations permit GET only.
 * No parents means My Drive root. Suppress domain default visibility.
 */
function reserveMarker57_(expected, out) {
  out.stage = 'reservation';
  const props = PropertiesService.getScriptProperties();
  const key = 'MOTOR_V57_RESERVED';
  const saved = props.getProperty(key);
  const id = saved === null ? Drive.Files.generateIds({count:1,space:'drive'}).ids[0] : saved;
  if (typeof id !== 'string' || !/^[A-Za-z0-9_-]{10,200}$/.test(id)) throw Error();
  if (saved === null) {
    props.setProperty(key,id);
    if (props.getProperty(key) !== id) throw Error();
    out.stage = 'create';
    const file = Drive.Files.create({id:id,name:'motor-v57.txt',mimeType:'text/plain',
      appProperties:{motor:'v57'}}, Utilities.newBlob(expected,'text/plain','motor-v57.txt'),
      {ignoreDefaultVisibility:true,fields:'id'});
    if (file.id !== id) throw Error();
  }
  return id;
}
