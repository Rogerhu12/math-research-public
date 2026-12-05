import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, data) {
  function check(ok, message) { if (!ok) throw Error(message); }
  function compare(first, second, recorded, repeated) {
    const absolute = Math.abs(first-second), relative = second === 0 ? null : absolute / Math.abs(second);
    const pass = relative === null ? absolute === 0 : relative <= .02;
    check(recorded.first === first && recorded.second === second && recorded.abs_difference === absolute &&
      recorded.relative_to_second === relative && recorded.passes_2pct === pass &&
      recorded.zero_denominator === (second === 0) && JSON.stringify(recorded) === JSON.stringify(repeated),
      'Original response or comparison changed');
    return {first, second, absolute, relative, pass};
  }
  const m=data.manifest, frame=data.identity, a=data.aggregate;
  const names=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N',
    'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  check(Number(m.run_id) === plan.run_id && m.source_sha === plan.run_head && m.solver_step === 'success' &&
    m.job.args.includes(plan.sources.plan.sha256) && m.outputs['joint_results.json'].sha256 === plan.sources.aggregate.sha256 &&
    m.outputs['joint_identity.json'].sha256 === plan.sources.identity.sha256 && frame.contract === a.contract &&
    frame.h_mm === .8 && frame.joint_frame.old_dimension === 2985 && frame.joint_frame.added_dimension === 24 &&
    frame.physical_dimension === 3009 && frame.fixed_amplitude_directions === 3001 && a.all_five_stationary &&
    !a.deformed_stability_assessed && !Object.keys(a.pending).length, 'Different fixed-half material chart');
  const rows=[],exceptions=[];
  let sourcePass=0,spacePass=0;
  for (const degree of [0,30,45,60,90]) {
    const old=data['old'+degree], joint=data['new'+degree], f=joint.field, summary=a.assessed['H150_h080-a'+degree+'-i12'];
    check(old.h_mm === .8 && old.index === 12 && old.n_coeff === 2985 && old.source_stationarity_both &&
      old.degree === joint.degree && joint.degree === degree && old.control.target_mm === joint.controls.target_mm &&
      joint.parent.point_sha256 === plan.sources['old'+degree].sha256 && joint.parent.field.x_sha256 === old.field.x_sha256 &&
      joint.source_stationarity_pass && !joint.deformation_stability_assessed && !joint.same_original_x &&
      summary.stationary_at_both_rules && summary.x === f.x_sha256 && summary.document_sha256 === plan.sources['new'+degree].sha256 &&
      m.outputs['fields/a'+degree+'/result.json'].sha256 === summary.document_sha256 &&
      m.outputs[f.member].sha256 === f.npz_sha256 && m.outputs[f.member].npy_raw_payload_sha256['x.npy'] === f.x_sha256,
      'Different old or expanded field at '+degree);
    const residuals={};
    for (const tag of ['G3','G5']) {
      const s=joint.source[tag], ar=s.archive, member=m.outputs[ar.file];
      check(s.all_three_stationarity_pass && s.constraint_pose_pass && s.stationarity_gate === .00002 &&
        Math.max(s.projected_inf,s.legacy_L2_retained_projected_inf,s.canonical_fixed_projected_inf) <= s.stationarity_gate &&
        ar.field_sha256 === f.x_sha256 && ar.blocks === (tag === 'G3' ? 328 : 556) && member.sha256 === ar.sha256 &&
        member.npy_raw_payload_sha256['gradient.npy'] === ar.joined_gradient_sha256 &&
        member.npy_raw_payload_sha256['canonical.npy'] === ar.canonical_gradient_sha256, 'Different source at '+degree);
      residuals[tag]={full_inf:s.projected_inf, retained_inf:s.legacy_L2_retained_projected_inf,
        canonical_inf:s.canonical_fixed_projected_inf, archive_sha256:ar.sha256, block_count:ar.blocks};
    }
    const responses={};
    for (const k of names) {
      const source=compare(joint.source.G3[k],joint.source.G5[k],joint.source_rules_observables[k],summary.G3_to_G5[k]);
      const space=compare(old.G5[k],joint.source.G5[k],joint.old_to_new_at_G5[k],summary.old_to_new_G5[k]);
      responses[k]={old_G5:space.first, joint_G3:source.first, joint_G5:source.second, source_abs:source.absolute,
        source_rel:source.relative, source_pass:source.pass, space_abs:space.absolute, space_rel:space.relative, space_pass:space.pass};
      sourcePass += Number(source.pass);
      spacePass += Number(space.pass);
      if (!space.pass) exceptions.push({degree, quantity:k, ...space});
    }
    rows.push({degree, C_mm:old.control.target_mm, old_x:old.field.x_sha256, joint_x:f.x_sha256,
      contract:joint.contract, correction_iterations:f.iteration, residuals, responses});
  }
  return {h_mm:.8, material_dimensions:[2985,3009], fixed_amplitude_directions:3001, run_id:plan.run_id,
    original_artifact:plan.artifact, publication:plan.publication, source_files:plan.sources, rows,
    comparisons:names.length*rows.length, source_passing:sourcePass, space_passing:spacePass, spatial_exceptions:exceptions,
    scope:'Five prescribed half amplitudes only. The 0 degree exterior peak controls the cross-surface maximum. The 90 degree midsurface peak has a separate spatial discrepancy. Near-zero imposed S, its reaction and torque retain their absolute differences. Deformed tangents were not computed.'};
}

const base=dirname(dirname(fileURLToPath(import.meta.url)));
const plan=JSON.parse(readFileSync(join(base,'parameters/H080_five_fixed_half_fields_measured_joint_source_responses_4f20805d.json'),'utf8'));
const data=Object.fromEntries(Object.entries(plan.sources).map(([key,source])=>{
  const path=join(base,source.path);
  const bytes=existsSync(path)?readFileSync(path):execFileSync('git',['-C',base,'show',plan.publication+':./'+source.path],{maxBuffer:100000});
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256) throw Error(source.path);
  return [key,JSON.parse(bytes)];
}));
writeFileSync(join(base,'results/source_receipts/H080_five_fixed_half_fields_measured_joint_source_responses_4f20805d.json'),JSON.stringify(receive(plan,data),null,2)+'\n');
