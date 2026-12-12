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
      // v2 already uploaded the marker. No new reservation or upload on retry.
      out.stage = 'reservation';
      const id = PropertiesService.getScriptProperties().getProperty('MOTOR_V57_RESERVED');
      if (!id || !/^[A-Za-z0-9_-]{10,200}$/.test(id)) return out;
      out.stage = 'metadata';
      const f = Drive.Files.get(id, {fields:
        'id,name,mimeType,size,sha256Checksum,ownedByMe,shared,trashed,isAppAuthorized,permissions(type,role),capabilities(canDownload),appProperties'});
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
      out.checksum = f.sha256Checksum === '1c8f10ed26a2abd5a86b79e24dc45caade97bee19d2f0677b8bdb506794a5d96';
      if (!out.checksum) return out;
      let media;
      try {
        media = Drive.Files.get(id, {alt:'media'});
        out.transport = typeof media === 'string' ? 'text' : 'object';
      } catch (err) {
        // Advanced Drive can wrap a successful plain-text HTTP response.
        // Accept only the complete fixed payload with independent Drive digest.
        // Never serialize the message, even on a mismatch.
        const message = String(err.message || '');
        // Labels vary with the account language. Require a single 200,
        // no other digits in the labels and the exact body after the colon.
        const parts = /^(?:HttpResponseException:\s*)?[^0-9\r\n]{1,80}\b200\b[^0-9\r\n]{1,80}:\s*["']?([A-Z0-9_]+)["']?\.?\s*$/.exec(message);
        out.transport = /\b200\b/.test(message) ? 'http200' : 'exception';
        out.payload_match = message.includes(expected);
        if (!parts || parts[1] !== expected) return out;
        media = parts[1];
      }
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
