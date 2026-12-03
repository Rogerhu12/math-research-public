import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';

function reduceZeroArc(receiptText,fieldText,sha,receiptName,fieldName) {
  const receipt=JSON.parse(receiptText);
  const field=JSON.parse(fieldText);
  const signed=receipt.states.zero90;
  if (sha(receiptText)!=='cb7048887a95be9ec39eb6315f74ef3e8869ac2e17c62dfd07d35b8765de842f' ||
      sha(fieldText)!==signed.output_sha256 || !field.two_complete_space_gradient_gates ||
      field.field.x_sha256!==signed.corrected.x_sha256 ||
      field.field.npz_sha256!==signed.corrected.npz_sha256) {
    throw Error('Different signed L2 zero state or absent source equilibrium');
  }
  const limits=[50,130];
  const force=(vector,theta)=>vector[0]*Math.cos(Math.PI*theta/90)+vector[1]*Math.sin(Math.PI*theta/90);
  const rules={};
  for (const name of ['G3','G5']) {
    const v=field[name], F=v.canonical_two_reactions_N;
    const controlNorm=Math.hypot(v.C_mm,v.S_mm);
    if (F.length!==2 || !F.every(Number.isFinite) || !v.stationarity_pass ||
        !(v.projected_l2<v.stationarity_gate && controlNorm<1e-8 && v.pose_error<1e-8 &&
          v.registration_min_eigen_mm2>0 && v.min_area_ratio>0)) throw Error('Zero field fails the common section');
    const phi=Math.atan2(F[1],F[0]);
    const critical=[];
    for (let k=-4;k<=4;k++) {
      const theta=90*(phi+k*Math.PI)/Math.PI;
      if (theta>limits[0] && theta<limits[1]) critical.push(theta);
    }
    const checks=[...limits,...critical].sort((a,b)=>a-b).map(theta=>({
      angle_deg:theta,positive_amplitude_direction_force_N:force(F,theta)
    }));
    const min=Math.min(...checks.map(t=>t.positive_amplitude_direction_force_N));
    if (!(min>1)) throw Error('Stored material force does not have the observed one-newton-plus margin');
    const rays=[0,30,45,60,90,135].map(theta=>({
      angle_deg:theta,force_N:force(F,theta),
      interpretation:theta===45||theta===135?'near_zero_direction_unresolved':
        force(F,theta)<0?'positive_C_has_negative_first_variation':'positive_C_has_positive_first_variation'
    }));
    rules[name]={canonical_force_N:F,common_fixed_section_projected_l2:v.projected_l2,
      KKT_projected_infinity_upper_bound_at_any_satisfied_active_ray:v.projected_l2,
      source_stationarity_gate:v.stationarity_gate,controlled_harmonic_norm_mm:controlNorm,
      stored_zero_at_90_C_S_mm:[v.C_mm,v.S_mm],pose_inf:v.pose_error,
      source_minimum_area_ratio:v.min_area_ratio,registration_min_eigen_mm2:v.registration_min_eigen_mm2,
      total_J:v.total_J,membrane_J:v.membrane_J,bending_J:v.bending_J,
      mid_abs:v.quadrature_mid_abs,exterior_abs:v.quadrature_exterior_abs,interior_abs:v.quadrature_interior_abs,
      tested_endpoints_and_all_interior_force_extrema:checks,
      min_force_on_closed_arc_N:min,orientation_torque_at_exact_common_boundary_Nm:0,
      numerical_torque_magnitude_upper_bound_Nm:2*controlNorm*Math.hypot(...F)/1000,
      representative_rays:rays};
  }
  return {schema:'q151-H060-source-L2-common-zero-KKT-rays-v1',official_run:receipt.run,
    official_job:receipt.job,producer:receipt.source,artifact_id:receipt.archive,
    zip_sha256:receipt.archive_zip_sha256,official_run_receipt_sha256:receipt.receipt_sha256,
    signed_reception:receiptName,reception_sha256:sha(receiptText),source_document:fieldName,
    document_sha256:sha(fieldText),field:field.field,original_grid:[48,128,17,5],
    source_displacement_coordinates:2985,material_frame:'original material rings and six body-frame gauges',
    same_x_constant_zero_candidate_theta_deg:limits,
    covered_five_degree_angles:Array.from({length:17},(_,i)=>50+5*i),rules,
    minimum_two_rule_force_margin_N:Math.min(...Object.values(rules).map(k=>k.min_force_on_closed_arc_N)),
    reasoning:[
      'The common zero fixes both signed material harmonics. Rotating the two rows preserves their null space. The Euclidean two-norm of its projected gradient bounds every component in every orthonormal basis of that space in the same natural metric.',
      'In the phase-only chart at C=0, the additional feasible radial ray is the positive multiple of the two-control natural-metric lift of (cos(2 theta),sin(2 theta)). Its force is the displayed signed dot product. A strictly positive dot product suppresses the active radial component in the KKT residual.',
      'The force on the interval is one sinusoid. Both endpoints and every interior stationary angle were evaluated. The exact common zero has vanishing angular control work.'
    ],local_minimum_or_stability_claimed:false,cycle_history_attached:false,
    physical_bridge_still_required:true,angular_space_convergence_claimed:false,
    new_equilibria:0,new_integrations:0,
    scope:'H150 0.6 mm, measured L2 source stationarity with fixed M5 and 15-degree carriers. The common state is a candidate for each queried azimuth. The data alone do not connect a forward or return trajectory or establish the complete reduced Hessian of this L2 field.'};
}

const [projectRoot, output]=process.argv.slice(2);
if (!projectRoot || !output) throw Error('Usage: node receive_H060_L2_common_zero_arc_4f20805d.mjs PROJECT_ROOT OUTPUT_JSON');
const reception='results/free_shell_H060_three_L1_to_L2_received_4f20805d.json';
const field='results/runs/47084885064/extension-1-source-H060-three-real-L1-parents-to-local-meridian-L2/output/zero90_local_result.json';
const input=name=>readFileSync(resolve(projectRoot,name),'utf8');
const sha=text=>createHash('sha256').update(text).digest('hex');
const result=reduceZeroArc(input(reception),input(field),sha,reception,field);
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
