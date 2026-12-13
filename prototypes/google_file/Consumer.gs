/** Editor only. The dependency MotorProbe must be pinned to the experimental version. */
function runMotorV57() {
  try {
    const r = MotorProbe.motorV57Marker();
    console.log(JSON.stringify(r));
    return r;
  } catch (_) {
    console.log('v57_consumer_inconclusive');
  }
}
