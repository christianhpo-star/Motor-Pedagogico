/** Minimal identity observation for an authorized synthetic Apps Script lab.
 * This is not an authentication or authorization mechanism. No file access.
 */
function motorV56IdentityProbe() {
  const result = {probe: 'v56-identity', active_present: false,
    effective_present: false, configured: false, active_expected: false,
    effective_expected: false, same_identity: null, verdict: 'inconclusive'};
  try {
    const props = PropertiesService.getScriptProperties();
    const expectedActive = props.getProperty('MOTOR_PROBE_EXPECTED_ACTIVE');
    const expectedEffective = props.getProperty('MOTOR_PROBE_EXPECTED_EFFECTIVE');
    result.configured = Boolean(expectedActive && expectedEffective);
    const active = Session.getActiveUser().getEmail();
    const effective = Session.getEffectiveUser().getEmail();
    result.active_present = Boolean(active);
    result.effective_present = Boolean(effective);
    if (!active || !effective || !result.configured) return result;
    result.same_identity = active.toLowerCase() === effective.toLowerCase();
    result.active_expected = active.toLowerCase() === expectedActive.toLowerCase();
    result.effective_expected = effective.toLowerCase() === expectedEffective.toLowerCase();
    result.verdict = result.active_expected && result.effective_expected
      ? 'identity_observed' : 'unexpected_identity';
  } catch (_) {
    result.verdict = 'inconclusive';
  }
  return result;
}

/** Run from the lab editor; log only the fixed diagnostic envelope. */
function runMotorV56IdentityProbe() {
  const result = motorV56IdentityProbe();
  console.log(JSON.stringify(result));
  return result;
}
