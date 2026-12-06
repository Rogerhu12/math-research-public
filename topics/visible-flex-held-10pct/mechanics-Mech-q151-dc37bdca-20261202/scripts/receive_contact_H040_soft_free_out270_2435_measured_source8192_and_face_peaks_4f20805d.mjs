import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

export function receive(plan, documents, hash) {
  function check(condition, message) {
    if (!condition) throw new Error(message);
  }
  function equal(a, b) {
    return JSON.stringify(a) === JSON.stringify(b);
  }
  const originals = {};
  for (const [role, source] of Object.entries(plan.inputs)) {
    const bytes = documents[role];
    check(bytes.length === source.bytes && hash(bytes) === source.sha256, 'Different original ' + role);
    originals[role] = JSON.parse(bytes);
  }
  const { manifest, registration, job, terminal, failure, angle, progress } = originals;
  check(manifest.run_id === plan.run && manifest.case === plan.case &&
    manifest.source_sha === plan.source_commit && manifest.solver_step === 'failure' &&
    equal(manifest.job, job) && manifest.script_sha256 === registration.registered_script &&
    job.args[job.args.indexOf('--resume-sha256') + 1] === plan.inputs.registration.sha256,
    'Different 4096 to 8192 source continuation');
  const paths = {terminal:'field/terminal.json', failure:'failure_small.json',
    angle:'angular_summary.json', progress:'field/progress.json'};
  for (const [role, member] of Object.entries(paths)) {
    const found = manifest.outputs[member];
    check(found.bytes === plan.inputs[role].bytes && found.sha256 === plan.inputs[role].sha256,
      'Archive and published ' + member + ' differ');
  }
  const state = terminal.final;
  let chart = progress.model_contract;
  while (chart.physical_parent) chart = chart.physical_parent;
  check(chart.physical === 2439 && chart.allowed_shell === 2433 && chart.spring_coordinates === 2 &&
    terminal.full_allowed === 2435 && terminal.origin.theta_deg === 270 && terminal.origin.index === 54 &&
    terminal.stage === 'accepted source, independent rules and peaks' &&
    terminal.endpoint_sha256 === progress.state_sha256 && progress.state_sha256 === registration.endpoint_sha256 &&
    manifest.outputs[registration.endpoint].sha256 === progress.state_sha256 &&
    'field/' + terminal.endpoint === registration.endpoint && progress.file === terminal.endpoint &&
    equal(state,progress.observed) && progress.x_sha256 === registration.physical_x &&
    progress.d_sha256 === registration.travel && state.x_sha256 === progress.x_sha256 &&
    state.d_sha256 === progress.d_sha256 && state.operator_identity === terminal.operator &&
    angle.initial_4096.operator_identity === state.operator_identity && state.source_rule === 'g5t4096',
    'Different held field, travel, control or actual force');
  function verifyArray(path, array, dimension) {
    check(array.shape.length === 1 && array.shape[0] === dimension &&
      manifest.outputs[path + array.path].sha256 === array.npz_sha256,
      'Different actual array ' + path + array.path);
  }
  const dimensions = {shell_gradient:2439,contact_gradient:2439,contact_travel_gradient:2,
    spring_gradient:2,projected_total:2435};
  for (const [name, dimension] of Object.entries(dimensions)) {
    verifyArray('field/', terminal.gradient_arrays[name], dimension);
  }
  const axes = {};
  for (const name of ['g3t4096','g5t8192']) {
    const source = terminal.source_axes[name];
    const actual = source.actual;
    check(source.stationary && actual.source_rule === name && actual.x_sha256 === progress.x_sha256 &&
      actual.d_sha256 === progress.d_sha256 && actual.operator_identity === terminal.operator && actual.proper_pose &&
      actual.projected_inf < 2e-5 && Object.keys(source.source_difference_at_final).length === 24,
      'Different final-field source ' + name);
    verifyArray('field/independent/' + name + '/', source.shell_gradient, 2439);
    axes[name] = {projected_inf:actual.projected_inf, shell_gradient:source.shell_gradient,
      differences_against_G5_4096:source.source_difference_at_final};
  }
  for (const axis of ['angular','radial']) {
    const sweep = terminal.face[axis];
    check(sweep.passes && sweep.failed.length === 0 && Object.keys(sweep.items).length === 11 &&
      Object.entries(sweep.items).every(([key,row]) => row.within_two_percent &&
        row.fine === terminal.face.envelope[key]), 'Different actual face read ' + axis);
  }
  check(state.proper_pose && state.projected_inf < 2e-5 && equal(terminal.face.grid,[48,512]) &&
    failure.type === 'TimeoutError' && failure.traceback.includes('ctrl.spectrum(high,x,d,guard)') &&
    failure.traceback.includes('fine.stream.tangent(x,self.W)') &&
    !Object.keys(manifest.outputs).some(name => /spectrum/i.test(name)),
    'Different deformation-spectrum stopping stage');
  return {case:plan.site, run:plan.run, job_id:plan.job_id, archive:plan.archive,
    source_manifest_sha256:plan.inputs.manifest.sha256, endpoint_sha256:progress.state_sha256,
    dimensions:{physical:chart.physical,allowed_shell:chart.allowed_shell,spring_coordinates:2,total:2435},
    frame:{A:chart.A,W:chart.W,H0:chart.H0},operator:terminal.operator,
    final_g5t4096:state,gradient_arrays:terminal.gradient_arrays,independent_sources:axes,
    face:terminal.face, spectrum:{stage:'material tangent',classification:null,
      timeout_message:failure.message, published_spectrum:false},
    chronology:{new_accepted_first_return_nodes:0}, new_source_integrals:0};
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
  const plan = JSON.parse(readFileSync(resolve(base,'parameters/contact_H040_soft_free_out270_2435_measured_source8192_and_face_peaks_4f20805d.json')));
  const hash = data => createHash('sha256').update(data).digest('hex');
  const originals = {};
  for (const [name, source] of Object.entries(plan.inputs)) {
    let data;
    try { data = readFileSync(resolve(base,source.path)); } catch (error) {
      if (error.code !== 'ENOENT') throw error;
    }
    if (!data || data.length !== source.bytes || hash(data) !== source.sha256) {
      data = execFileSync('git',['show',source.publication + ':./' + source.path],
        {cwd:base,maxBuffer:100000});
    }
    originals[name] = data;
  }
  process.stdout.write(JSON.stringify(receive(plan,originals,hash),null,2) + '\n');
}
