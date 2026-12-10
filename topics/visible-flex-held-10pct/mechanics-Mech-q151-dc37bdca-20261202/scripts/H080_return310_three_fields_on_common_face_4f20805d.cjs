// Run from this mechanics directory: node scripts/H080_return310_three_fields_on_common_face_4f20805d.cjs
'use strict';
const fs = require('node:fs'), crypto = require('node:crypto');
const inputs = [
  [
    "results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H080_sync310/return310_common_face_peak_half_radius_comparison.json",
    "078e631264ccf26f2d0b1df7f3c93b5343e9cd46b7ee3071b9946fd1edf67a7d"
  ],
  [
    "results/runs/48602904283/extension-1-H080-return310-load-accepted-endpoint-before-original-g5t4096/output/actual_H080_return310_step15_same_field_in_original_directions.json",
    "7618fcbc1859a92b768e34922087ec6d37b2c2f9919eefed1d573f10f9ab226a"
  ]
];
function compare310(old, step) {
  const requireIt = (ok, name) => { if (!ok) throw new Error(name); };
  const [A, B, C] = [old.original_source, old.current, step.observation];
  requireIt(old.allowed_dimensions.join() === '3596,3599' &&
     old.physical_dimensions.join() === '3603,3606' &&
     old.old_face.grid.join() === '96,512' && old.current_face.grid.join() === '96,512' &&
     A.source_rule === 'g5t2048' && B.source_rule === 'g5t2048' &&
     step.mode === 'g5t4096' && C.source_rule === step.mode, 'Unexpected source rules');
  requireIt(step.complete && step.accepted === 15 && step.retained_field_verified &&
     step.point.join() === [C.x_sha256, C.d_sha256].join() &&
     step.original_3599_inf === C.projected_inf && step.stationary_on_this_rule &&
     A.x_sha256 === old.source.x && A.operator_identity === old.source.previous_operator &&
     B.operator_identity === old.operator && C.operator_identity !== B.operator_identity &&
     new Set([A,B,C].map(x => x.x_sha256)).size === 3, 'Different field or operator');
  const fields = [A,B,C].map(x => ({
    source: x.source_rule, projected_inf:x.projected_inf, constraint:x.constraint_residual,
    proper_pose:x.proper_pose, inside_residual_gates: x.proper_pose === true &&
        x.projected_inf <= 2e-5 && x.constraint_residual < 1e-7
  }));
  requireIt(fields.every(x => x.inside_residual_gates), 'Residual or control');
  const face = a => {
    const y = {...a.envelope};
    requireIt(Object.keys(y).length === 11, 'Expected eleven envelope outputs');
    for (const key of ['middle','exterior','interior']) {
      for (const side of ['min','max']) {
        const s = key + '_' + side;
        y[s] = a.coordinates[s].strain;
      }
      requireIt(Math.max(Math.abs(y[key+'_min']),Math.abs(y[key+'_max'])) ===
                y[key+'_max_abs_strain'], 'Signed and absolute peak disagree: '+key);
    }
    return y;
  };
  const [a,b,c,d] = [old.old_face, old.current_face,
                           step.faces['96x512'], step.faces['48x512']].map(face);
  function pair(x,y) {
    const relative_pct = {};
    for (const k of Object.keys(y)) {
      requireIt(Number.isFinite(x[k]) && Number.isFinite(y[k]) && Math.abs(y[k]) > 1e-12,
          'Undefined nonzero reference: '+k);
      relative_pct[k] = 100 * Math.abs((x[k]-y[k])/y[k]);
    }
    const maximum_pct = Math.max(...Object.values(relative_pct));
    return {relative_pct,maximum_pct,within_2_pct:maximum_pct <= 2};
  }
  return {fields, only_face_grid_C:pair(d,c), same_2048_displacement_A_to_B:pair(a,b),
          same_dimension_changed_field_B_to_C:pair(b,c), mixed_A_to_C:pair(a,c),
          endpoint_C_replay_identical:step.replay_identical,
          endpoint_C_passes_this_source:step.passes_this_source,
          independent_sources_evaluated_here:false,
          new_equilibrium_solves:0};
}
const fields = inputs.map(([path, expected]) => {
  const buf = fs.readFileSync(path);
  if (crypto.createHash('sha256').update(buf).digest('hex') !== expected)
    throw new Error('Unexpected source: '+path);
  return JSON.parse(buf.toString('utf8'));
});
const result={inputs, ...compare310(...fields)};
process.stdout.write(JSON.stringify(result,null,2)+'\n');
