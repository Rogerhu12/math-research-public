import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';

function analyze(stages) {
  const records = stages.map(stage => stage.zero_harmonics);
  if (stages.length !== 2 || stages[0].rule_order !== 3 || stages[1].rule_order !== 5 ||
      stages.some(s => !s.complete || s.case !== 'zero90' || !s.stationarity.stationarity_pass ||
        s.fixed_section_classification !== 'positive_on_full_tangent' || s.tangent_dimension !== 568 ||
        s.generalized.near_zero || s.generalized.negative || s.generalized.lambda_min <= 1e-7 ||
        Math.hypot(...s.zero_harmonics.canonical_C_S_mm) >= 1e-8 ||
        s.stationarity.pose_error >= 1e-8 || s.stationarity.projected_l2 >= s.stationarity.stationarity_gate) ||
      stages[0].x_sha256 !== stages[1].x_sha256 || stages[0].corrected_npz_sha256 !== stages[1].corrected_npz_sha256) {
    throw new Error('The two complete source rules must use the same registered, positive, stationary zero-amplitude field');
  }
  const round = x => Number(x.toPrecision(14));
  const F = records.map(z => z.canonical_reaction_N);
  const reduced = records.map(z => z.relaxed_force_N);
  const difference = pair => Math.hypot(...pair[0].map((v,i) => v - pair[1][i]));
  const radialDiscrepancy = Math.max(difference(F), difference(reduced));
  const correction = records.map((z,i) => {
    const bounds = ['0','45'].map((angle,index) => {
      const ray = z.rays[angle];
      if (ray.direction_C_S[index] !== 1 || ray.direction_C_S[1-index] !== 0 ||
          ray.finite_section_force_error_bound_N < 0 || ray.force_dot_roundoff_estimate_N < 0 ||
          Math.abs(F[i][index] - reduced[i][index]) >
            ray.finite_section_force_error_bound_N + ray.force_dot_roundoff_estimate_N) {
        throw new Error('The two signed coordinate-axis corrections are inconsistent');
      }
      return ray.finite_section_force_error_bound_N + ray.force_dot_roundoff_estimate_N;
    });
    return Math.hypot(...bounds);
  });
  const safety = radialDiscrepancy + Math.max(...correction) +
    16 * Number.EPSILON * Math.max(...F.map(f=>Math.hypot(...f)));
  function extrema(f,a,b) {
    const start = Math.atan2(f[1],f[0]) * 90 / Math.PI;
    const candidates = [a,b];
    for (let j=Math.ceil((a-start)/90);j<=Math.floor((b-start)/90);j++) candidates.push(start+90*j);
    const values = candidates.map(d => f[0]*Math.cos(d*Math.PI/90) + f[1]*Math.sin(d*Math.PI/90));
    return [Math.min(...values),Math.max(...values)];
  }
  const intervals = [[0,42.5],[47.5,132.5],[50,130],[137.5,180],[45,45],[135,135]].map(([a,b]) => {
    const perRule=F.map(f=>extrema(f,a,b));
    const lower=Math.min(...perRule.map(x=>x[0]))-safety;
    const upper=Math.max(...perRule.map(x=>x[1]))+safety;
    return {alpha_deg:[a,b],rule_extrema_N:perRule.map(row=>row.map(round)),
      observed_lower_N:round(lower),observed_upper_N:round(upper),
      status:lower>0?'positive_unilateral_KKT_margin_entire_arc':upper<0?'feasible_descent_entire_arc':'first_variation_unresolved'};
  });
  return {schema:'q151-K17-zero-field-entire-angle-arc-4f20805d-v1',x_sha256:stages[0].x_sha256,
    parent_npz_sha256:stages[0].corrected_npz_sha256,canonical_reactions_N:F,relaxed_forces_N:reduced,
    adjacent_rule_force_discrepancy_N:round(radialDiscrepancy),basis_error_bounds_N:correction.map(round),
    uniform_observed_allowance_N:round(safety),
    projected_double_fixed_L2_by_rule:stages.map(s=>s.stationarity.projected_l2),
    fixed_section_lambda_min:stages.map(s=>s.generalized.lambda_min),tangent_dimension:568,
    intervals,equilibrium_solves:0,new_source_integrals:0,
    history_reaches_common_zero_field_certified:false,displacement_space_qualification:false,
    scope:'For this one stationary signed field, the two-harmonic zero section is independent of alpha. Its double-fixed tangent has positive complete Hessian and invariant projected L2 norm. The two canonical lifts give the unilateral slope, whose exact trigonometric extremes bound entire arcs at the two numerical source rules. Which loading histories reach this field still requires branch evidence.'};
}

const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const inputs=[
  {
    "path": "results/runs/47054153314/extension-1-source-H060-K17-zero90-well30-complete-tangents/output/zero90-G3/spectrum.json",
    "sha256": "1a8956a52f8d8aeab6ef08a0193a21437ca54ab502faf77f04fac0953de36bdc"
  },
  {
    "path": "results/runs/47054153314/extension-1-source-H060-K17-zero90-well30-complete-tangents/output/zero90-G5/spectrum.json",
    "sha256": "40803371df97f67e4c47720429a8dfc13e9b1e051e69acfaf5d810a379f37136"
  }
];
const stages=inputs.map(item=>{
  const buf=fs.readFileSync(path.join(base,item.path));
  if(crypto.createHash('sha256').update(buf).digest('hex')!==item.sha256) throw new Error('Different full source tangent '+item.path);
  return JSON.parse(buf.toString('utf8'));
});
const output=JSON.stringify({...analyze(stages),inputs},null,2)+'\n';
if(process.argv.length===3) fs.writeFileSync(process.argv[2],output);
else if(process.argv.length===2) process.stdout.write(output);
else throw new Error('Expected zero arguments or one output filename');
