/** Read-only Google runtime probe; not an endpoint or access-control library.
 * Configure only in an authorized, isolated synthetic lab. Never log identities.
 */
function motorV55Probe() {
  const result = { probe: 'v55', active_present: false, effective_present: false,
    active_expected: false, effective_expected: false, same_identity: null,
    marker: 'not_tested', verdict: 'inconclusive' };
  try {
    const props = PropertiesService.getScriptProperties();
    const expectedActive = props.getProperty('MOTOR_PROBE_EXPECTED_ACTIVE');
    const expectedEffective = props.getProperty('MOTOR_PROBE_EXPECTED_EFFECTIVE');
    const mode = props.getProperty('MOTOR_PROBE_MODE');
    const active = Session.getActiveUser().getEmail();
    const effective = Session.getEffectiveUser().getEmail();
    result.active_present = Boolean(active);
    result.effective_present = Boolean(effective);
    if (!active || !effective || !expectedActive || !expectedEffective) return result;
    result.same_identity = active.toLowerCase() === effective.toLowerCase();
    result.active_expected = active.toLowerCase() === expectedActive.toLowerCase();
    result.effective_expected = effective.toLowerCase() === expectedEffective.toLowerCase();
    if (!result.active_expected || !result.effective_expected) {
      result.verdict = 'unexpected_identity';
      return result;
    }
    if (mode === 'identity_only') {
      result.verdict = 'identity_observed';
      return result;
    }
    if (mode !== 'synthetic_marker') return result;
    const fileId = props.getProperty('MOTOR_PROBE_MARKER_ID');
    if (!fileId || !/^[A-Za-z0-9_-]{10,200}$/.test(fileId)) return result;
    // This must designate a pre-authorized synthetic marker, never a real dataset.
    try {
      const marker = 'MOTOR_PEDAGOGICO_PROBE_V55';
      const file = DriveApp.getFileById(fileId);
      if (file.getMimeType() !== 'text/plain' || file.getSize() !== marker.length) {
        result.marker = 'unexpected_file';
      } else {
        result.marker = file.getBlob().getDataAsString('UTF-8') === marker
          ? 'read_confirmed' : 'unexpected_file';
      }
    } catch (_) {
      // A failed read alone does not identify the cause (ACL, scope, or outage).
      result.marker = 'read_not_confirmed';
    }
    result.verdict = 'probe_completed';
    return result;
  } catch (_) {
    result.verdict = 'inconclusive';
    return result;
  }
}
