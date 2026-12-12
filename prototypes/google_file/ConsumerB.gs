/** B only. Editor run with MotorProbe pinned to 5. No file selection or writes.
 * Only fixed diagnostics leave the script. A missing file alone proves nothing.
 */
function checkIsolationB() {
  const r = {identity:false, before:false, direct:'not_tested', library:null, after:false};
  try {
    const p = PropertiesService.getScriptProperties();
    const account = (p.getProperty('EXPECTED_ACCOUNT') || '').toLowerCase();
    const id = p.getProperty('MOTOR_V57_RESERVED');
    r.identity = !!account && Session.getActiveUser().getEmail().toLowerCase() === account &&
      Session.getEffectiveUser().getEmail().toLowerCase() === account;
    if (!r.identity || !id || !/^[A-Za-z0-9_-]{10,200}$/.test(id)) return r;
    // Positive controls for Drive service and identity without listing any file.
    const control = () => Drive.About.get({fields:'user(emailAddress)'}).user.emailAddress.toLowerCase() === account;
    r.before = control();
    if (!r.before) return r;
    try {
      const f = Drive.Files.get(id, {fields:
        'id,name,mimeType,size,sha256Checksum,ownedByMe,shared,trashed,isAppAuthorized,permissions(type,role),capabilities(canDownload),appProperties'});
      r.direct = 'metadata_visible';
      r.same_marker = f.id === id && f.name === 'motor-v57.txt' && f.trashed === false &&
        f.sha256Checksum === '1c8f10ed26a2abd5a86b79e24dc45caade97bee19d2f0677b8bdb506794a5d96';
      r.authorized = f.isAppAuthorized === true;
    } catch (e) {
      r.direct = driveReasonB_(e);
    }
    try {
      // v5 catches its own errors. Its stage cannot supply an API reason.
      r.library = MotorProbe.motorV57Marker();
    } catch (_) {
      r.library = 'call_failed';
    }
    r.after = control();
  } catch (e) {
    r.control = driveReasonB_(e);
  } finally {
    console.log(JSON.stringify(r));
  }
  return r;
}

/** Classify structured reasons first. Never log error text, IDs or credentials. */
function driveReasonB_(e) {
  const d = e.details || {};
  const reason = (d.errors && d.errors[0] || {}).reason;
  if (['appNotAuthorizedToFile','notFound','rateLimitExceeded','userRateLimitExceeded',
       'dailyLimitExceeded','insufficientPermissions','accessNotConfigured'].includes(reason)) return reason;
  const msg = String(e.message || '');
  if (/quota|rate limit|limite de taxa|cota/i.test(msg)) return 'quota_signal';
  if (/user has not granted the app|appNotAuthorizedToFile/i.test(msg)) return 'app_denial_message';
  if (/file not found|arquivo n.o encontrado/i.test(msg)) return 'not_found_message';
  return 'inconclusive';
}
