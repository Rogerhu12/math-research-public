import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createHash } from 'node:crypto';

export function receive(plan,documents) {
  const {manifest,measured,summary,previous}=Object.fromEntries(Object.entries(plan.sources).map(([role,s])=>[role,documents[s.path]]));
  const check=(yes,message)=>{ if (!yes) throw new Error(message); };
  check(manifest.solver_step==='success' && manifest.source_recovery==='success','Source recovery');
  for (const [member,role] of [['H6_polar.json','measured'],['actual_two_archive_results.json','summary']]) {
    const entry=manifest.outputs[member], source=plan.sources[role];
    check(entry.bytes===source.bytes && entry.sha256===source.sha256,'Source output '+member);
  }
  check(summary.H6_polar.source_sha256===plan.sources.measured.sha256,'Summary');
  for (const key of ['run_id','job_id','archive_id','archive_bytes','archive_sha256']) {
    check(measured.producer[key]===previous.archive[key],'Original release '+key);
  }
  const p=previous.polar_release, field=measured.accepted_field, sp=measured.spectrum, orbit=sp.two_sphere_axis_orbit;
  check(p.original_x_sha256===field.x_sha256 && p.original_pose_sha256===field.extra_sha256 &&
        p.operator===field.operator_identity && p.detailed_progress.sha256===measured.signed_progress.sha256 &&
        p.detailed_progress.bytes===measured.signed_progress.bytes && previous.loading_index===9 && previous.loading_angle_deg===45,'Same signed released field');
  check(p.C_over_C0===field.C_over_C0 && p.potential_J===field.total_potential_J &&
        p.projected_inf===sp.stationary_projected_inf && p.finger_N.every((n,i)=>n===field.finger_N[i]),'Field observables');
  check(measured.actual_source_axes.angular_probe.stationary && measured.actual_source_axes.radial_probe.stationary &&
        sp.dimension===p.allowed_coordinates && sp.dimension===sp.shell_coordinates+sp.pose_coordinates+sp.finger_coordinates &&
        sp.classification===p.spectrum && sp.smallest===measured.first_eight[0] &&
        sp.smallest>=-sp.tolerance && measured.last>sp.tolerance && orbit.negative_modes_below_minus_tolerance===0 &&
        orbit.modes_inside_numerical_zero_band===sp.dimension-1 && measured.new_source_integrals===0 && measured.new_equilibria===0,'Full finite tangent record');
  return {schema:'q151-h060-out45-released-pose-measured-spectrum-v1',sources:plan.sources,
    geometry:'H150',thickness_mm:previous.thickness_mm,fixture:previous.fixture,loading_index:previous.loading_index,
    loading_angle_deg:previous.loading_angle_deg,held_parent:previous.held_parent,
    original_producer:measured.producer,chosen:measured.chosen,signed_progress:measured.signed_progress,
    released_state:{x_sha256:field.x_sha256,pose_sha256:field.extra_sha256,operator:field.operator_identity,
      pose_rotation_rad:field.pose_rotation_rad,C_over_C0:field.C_over_C0,amplitude_ratio:field.amplitude_ratio,
      potential_J:field.total_potential_J,projected_inf:field.projected_inf,finger_N:field.finger_N,
      angular_and_radial:Object.fromEntries(Object.entries(measured.actual_source_axes).map(([key,s])=>[key,{rule:s.rule,stationary:s.stationary,projected_inf:s.projected_inf}]))},
    measured_tangent:sp,first_eight:measured.first_eight,last:measured.last,all_eigenvalues_sha256:measured.all_eigenvalues_sha256,
    measured_mode:measured.measured_mode,new_equilibria:0,new_source_integrals:0};
}

const [root, params, output]=process.argv.slice(2);
const plan=JSON.parse(readFileSync(params,'utf8')), documents={};
for (const s of Object.values(plan.sources)) {
  const raw=readFileSync(resolve(root,s.path));
  if (raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw new Error('Different source '+s.path);
  documents[s.path]=JSON.parse(raw);
}
writeFileSync(output,JSON.stringify(receive(plan,documents),null,2)+'\n');
