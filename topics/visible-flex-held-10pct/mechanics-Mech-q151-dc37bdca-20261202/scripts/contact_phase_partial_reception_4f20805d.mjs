/** node scripts/contact_phase_partial_reception_4f20805d.mjs ENGINEERING_ROOT PHASE_G5_PLAN [OUTPUT] */
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';

const [root, config, target] = process.argv.slice(2);
const plan = JSON.parse(readFileSync(config, 'utf8'));
const parent = plan.g3_partial;
const digest = data => createHash('sha256').update(data).digest('hex');
function checked(name, fingerprint) {
  const data = readFileSync(name);
  if (digest(data) !== fingerprint) throw new Error('Artifact member hash differs: ' + name);
  return JSON.parse(data);
}
const runFile = path.join(root, parent.receipt_path);
const run = checked(runFile, parent.receipt_sha256);
if (run.run_id !== parent.run || run.case !== parent.case || run.script_sha256 !== parent.producer_sha256 ||
    run.source_sha !== parent.source_sha || run.solver_step !== 'failure') throw new Error('Different partial producer');
const read = name => checked(path.join(path.dirname(runFile), 'output', name), run.outputs[name].sha256);
const s = read('ritz_summary.json');
const p = read('progress.json');
const error = read('failure_small.json');
if (p.state_sha256 !== parent.state_sha256 || p.x_sha256 !== parent.x_sha256 || p.d_sha256 !== parent.d_sha256 ||
    s.last_field.state_sha256 !== p.state_sha256 || p.rule !== 'g3t256' || !error.trace.includes('L-BFGS-B')) throw new Error('Different stopped iteration');
const receipt = {schema:'q151-h020-soft-out295-F7p5-actual-phase-enrichment-reception-v1',parent,
  registered_physical_indices:{old_shell:825,phase12:[825,837],spring:[837,838]},
  old_field:s.old,unchanged_embedded_field:s.embedded_actual,normalization:s.normalization,
  fixed_angle_sample:s.fixed_material_angle_check,literal_phase_labels:s.literal_phase_labels,
  actual_marker_disk_sensitivity:s.marked_disk.actual_parent_local_sensitivity,
  original_source_design_seconds:s.timing_seconds.source_design,actual_partial_state:p.observed,failure_type:error.type,
  failure_stage:'g3t256 L-BFGS-B predictor time limit before fine stationarity and terminal spectrum',
  interpretation:'At this loaded i59 K16/M8 point the old F15 stationary field has first-order work in the enlarged space. The two hand forces, motion, stability and adjacent physical changes of the stationary F7.5 branch remain unresolved.'};
const content = JSON.stringify(receipt,null,2)+'\n';
if (digest(content) !== plan.first_reception_sha256) throw new Error('Unexpected recovery summary');
if (target) writeFileSync(target, content);
else process.stdout.write(content);
