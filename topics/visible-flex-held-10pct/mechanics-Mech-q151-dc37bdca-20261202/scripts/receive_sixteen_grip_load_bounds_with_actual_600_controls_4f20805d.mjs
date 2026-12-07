import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function receive(plan, previous, prior, current, manifest) {
  const require = (value, message) => { if (!value) throw Error(message); };
  const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  const label = c => [c.thickness_mm, c.waist, c.lower_pole].join('/');
  const target = '0.8/fixed/free_yaw';
  const loadNames = ['plus_open_N', 'minus_open_N', 'upper_torque_Nm', 'lower_torque_Nm', 'total_torque_Nm'];
  const finitePair = v => Array.isArray(v) && v.length === 2 && v.every(Number.isFinite);
  const sameMeasurements = (a,b) => a.index===b.index && a.theta_deg===b.theta_deg &&
    ['endpoint','x','d','operator','material_gradient','source_step_sha256'].every(k=>a[k]===b[k]) &&
    same(a.observed.finger_N,b.observed.finger_N) &&
    ['upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'].every(k=>a.observed[k]===b.observed[k]);
  require(previous.cases.length===16 && previous.accepted_case_control_pairs===599 &&
    previous.cases.reduce((n,c)=>n+c.accepted_controls,0)===599 &&
    previous.complete_first_return_paths===2,'Different previous load inventory');
  const index=previous.cases.findIndex(c=>label(c)===target), old=previous.cases[index];
  const low=prior.source.incoming.previous_endpoint, mid=prior.last_accepted;
  require(old && old.accepted_controls===16 && old.through_outgoing_deg===75 &&
    prior.accepted_count===16 && prior.added_count===1 && low.index===14 && mid.index===15 &&
    mid.endpoint===old.current_endpoint && mid.source_predecessor===low.endpoint &&
    current.incoming_archive_id===prior.archive.archive_id &&
    current.incoming_pointer.sha256===prior.source.pointer.sha256 &&
    current.incoming_80.record.state===prior.pending['16/source_predecessor'].record.state &&
    current.incoming_80.actual_material.raw_gradient===prior.pending['16/source_predecessor'].actual_material.raw_gradient &&
    sameMeasurements(current.incoming_75,mid),'Different previous field or saved search');
  const member=manifest.outputs[plan.current.path.split('/').pop()];
  require(manifest.run_id===plan.readback_run_id && manifest.source_sha===plan.readback_source &&
    manifest.script_sha256===plan.reader[1] && member.bytes===plan.current.bytes &&
    member.sha256===plan.current.sha256,'Different signed 80-degree readback');
  const point=current.accepted_80;
  require(current.stage==='80 degrees accepted' && current.accepted_count===17 && point &&
    current.new_integrations===0 && current.new_equilibria===0 &&
    current.archive.archive_id===plan.physical_archive_id && current.archive.archive_sha256===plan.physical_archive_sha256 &&
    point.index===16 && Math.abs(point.theta_deg-80)<1e-10 && point.source_predecessor===old.current_endpoint &&
    /^[a-f0-9]{64}$/.test(point.source_step_sha256) && /^[a-f0-9]{64}$/.test(point.material_gradient) &&
    typeof point.selected==='string' && point.selected.length && point.projected_inf<=2e-5 &&
    point.constraint_residual<1e-7 && /^path_objects\/[0-9a-f]{64}\.npz$/.test(point.endpoint),
    '80-degree control has not been received as a stationary successor');
  const obs=point.observed;
  const samples=[low,mid,point].map(s=>s.observed.finger_N);
  require(samples.every(finitePair) && same(current.force_comparison_at_75.finger_N,samples) &&
    same(current.force_comparison_at_75.angles_deg,[70,75,80]),'Different 70, 75 or 80 degree finger loads');
  const loads=[...obs.finger_N,obs.upper_drive_torque_Nm,obs.lower_drive_torque_Nm,obs.drive_torque_Nm];
  require(loads.every(Number.isFinite),'Nonfinite measured force or drive moment');
  const bounds={...old.absolute_load_bounds};
  for (const [k,name] of loadNames.entries()) {
    const signed=loads[k], magnitude=Math.abs(signed), previousPeak=bounds[name];
    if (magnitude>previousPeak.absolute_load) {
      bounds[name]={absolute_load:magnitude,signed_first_value:signed,first_index:point.index,
        first_angle_deg:point.theta_deg,first_endpoint:point.endpoint,sampled_ties:1};
    } else if (magnitude===previousPeak.absolute_load) {
      bounds[name]={...previousPeak,sampled_ties:previousPeak.sampled_ties+1};
    }
  }
  const updated={...old,accepted_controls:17,through_outgoing_deg:point.theta_deg,
    current_endpoint:point.endpoint,absolute_load_bounds:bounds};
  const cases=previous.cases.slice();cases[index]=updated;
  const total=cases.reduce((n,c)=>n+c.accepted_controls,0);
  require(total===600,'Different combined control count');
  const maxima={};
  for (const name of loadNames) {
    const peak=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load:peak,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===peak)
      .map(c=>({case:label(c),...c.absolute_load_bounds[name]}))};
  }
  const perFinger=samples[1].map((value,k)=>({finger:loadNames[k],signed_N:samples.map(f=>f[k]),
    change_75_to_80_N:samples[2][k]-value,
    sampled_75_abs_ge_both:Math.abs(value)>=Math.max(Math.abs(samples[0][k]),Math.abs(samples[2][k]))}));
  const complete=cases.filter(c=>c.accepted_controls===145 && c.last_leg==='return' && c.last_control_deg===0);
  const prefixes=cases.filter(c=>!complete.includes(c));
  require(complete.length===previous.complete_first_return_paths &&
    prefixes.every(c=>!c.last_leg && Math.abs(c.through_outgoing_deg-5*(c.accepted_controls-1))<1e-10),
    'Different chronological coverage');
  for (const peak of Object.values(maxima))
    peak.total_sampled_ties=peak.attained_on.reduce((n,c)=>n+c.sampled_ties,0);
  return {schema:plan.stem,previous_receipt:plan.previous.path,previous_accepted_case_control_pairs:599,
    accepted_case_control_pairs:total,complete_first_return_paths:previous.complete_first_return_paths,
    coverage:{complete_first_return_cases:complete.map(label),outgoing_prefix_count:prefixes.length,
      updated_case_leg:'outgoing',scope:'Only the first chronological path from natural A is counted. Local unloading and release branches have separate records.'},
    current_source:plan.current.path,physical_archive:current.archive,accepted_80_source_step_sha256:point.source_step_sha256,
    accepted_80_field:{x_sha256:point.x,material_gradient_sha256:point.material_gradient,projected_inf:point.projected_inf,
      constraint_residual:point.constraint_residual,amplitude_ratio:point.amplitude_ratio,
      membrane_J:point.membrane_J,bending_J:point.bending_J,total_potential_J:point.total_potential_J},
    accepted_80_five_signed_loads:Object.fromEntries(loadNames.map((n,i)=>[n,loads[i]])),
    sampled_finger_forces:{angles_deg:[70,75,80],per_finger:perFinger},
    updated_case:updated,observed_maxima_across_cases:maxima};
}

const root=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_600_controls_4f20805d.json'),'utf8'));
function read(spec) {
  const b=fs.readFileSync(path.join(root,spec.path));
  if(b.length!==spec.bytes || crypto.createHash('sha256').update(b).digest('hex')!==spec.sha256)
    throw Error('Different original numerical document '+spec.path);
  return JSON.parse(b);
}
const result=receive(plan,read(plan.previous),read(plan.prior),read(plan.current),read(plan.manifest));
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(result)+'\n');
