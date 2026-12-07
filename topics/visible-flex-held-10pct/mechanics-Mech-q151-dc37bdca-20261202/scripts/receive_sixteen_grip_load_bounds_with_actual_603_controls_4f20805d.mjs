import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function receive(plan, base, previous, prior, current, manifest) {
  function check(ok, message) { if (!ok) throw Error(message); }
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const label=c=>[c.thickness_mm,c.waist,c.lower_pole].join('/');
  const keys=['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  const measures=['plus_open_N','minus_open_N','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'];
  const isHash=s=>typeof s==='string' && /^[0-9a-f]{64}$/.test(s);
  const endpoint=s=>typeof s==='string' && /^path_objects\/[0-9a-f]{64}\.npz$/.test(s);
  function extrema(cases) {
    return Object.fromEntries(keys.map(name=>{
      const magnitude=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
      const matches=cases.filter(c=>c.absolute_load_bounds[name].absolute_load===magnitude)
        .map(c=>({case:label(c),...c.absolute_load_bounds[name]}));
      return [name,{absolute_load:magnitude,attained_on:matches,total_sampled_ties:matches.reduce((n,c)=>n+c.sampled_ties,0)}];
    }));
  }
  function loads(row) {
    const obs=row.observed;
    check(Array.isArray(obs.finger_N) && obs.finger_N.length===2,'Different number of measured fingers');
    const v=[...obs.finger_N,obs.upper_drive_torque_Nm,obs.lower_drive_torque_Nm,obs.drive_torque_Nm];
    check(v.every(Number.isFinite),'Nonfinite load measurement');
    return v;
  }
  check(base.accepted_case_control_pairs===599 && base.cases.length===16 && new Set(base.cases.map(label)).size===16 &&
    previous.previous_receipt===plan.base.path && previous.previous_accepted_case_control_pairs===599 &&
    previous.accepted_case_control_pairs===600 && label(previous.updated_case)==='0.8/fixed/free_yaw',
    'Different source inventory');
  const cases=base.cases.map(c=>label(c)===label(previous.updated_case)?previous.updated_case:c);
  check(cases.reduce((n,c)=>n+c.accepted_controls,0)===600 && same(extrema(cases),previous.observed_maxima_across_cases),
    'Measured 600-point peak inventory changed');
  const position=cases.findIndex(c=>label(c)==='0.6/fixed/free_yaw');
  const old=cases[position], initial=current.previous_105, parent=prior.last_accepted;
  check(old.accepted_controls===22 && old.current_endpoint===parent.endpoint && prior.accepted_count===22 &&
    prior.source.model===current.physical_model && same(prior.source.coordinates,current.coordinates) &&
    current.coordinates.shell===4131 && current.coordinates.allowed_shell===4125 && current.coordinates.polar_gauge_rows===6 &&
    current.coordinates.equatorial_finger_travel===0 && current.coordinates.material_rule==='g5t512' &&
    same(current.measured_105,[plan.prior.path,plan.prior.sha256]) && initial.index===parent.index && parent.index===21 &&
    Object.keys(parent).every(k=>same(initial[k],parent[k])),'Different 105-degree parent or material chart');
  const member=manifest.outputs[plan.current.path.split('/').pop()];
  check(manifest.run_id===plan.readback_run_id && manifest.source_sha===plan.readback_source &&
    manifest.script_sha256===plan.reader_sha256 && member.bytes===plan.current.bytes && member.sha256===plan.current.sha256 &&
    current.archive.archive_id===plan.physical_archive_id && current.archive.archive_sha256===plan.physical_archive_sha256 &&
    current.new_equilibria===0 && current.new_integrations===0 && current.completed_through_120===true &&
    current.accepted_count===25 && current.added_count===3 && current.added_controls.length===3,
    'Different physical archive or accepted window');
  const points=current.added_controls, window=[initial,...points], bounds={...old.absolute_load_bounds};
  const fields=[];
  for (let i=0;i<points.length;i++) {
    const r=points[i], before=window[i], axes=r.additional_field_readbacks, v=loads(r);
    check(r.index===22+i && Math.abs(r.theta_deg-5*r.index)<1e-10 && r.source_predecessor===before.endpoint &&
      endpoint(r.endpoint) && r.selected==='source_predecessor' && [r.x,r.d,r.operator,r.material_gradient,r.source_step_sha256].every(isHash) &&
      r.d===parent.d && r.source_rule==='g5t512' && r.proper_pose===true && Number.isFinite(r.constraint_residual) &&
      r.constraint_residual<1e-7 && Number.isFinite(r.projected_inf) && r.projected_inf<=2e-5,
      'Changed accepted parent, field or stationarity');
    check(axes.complete.member==='path_objects/'+axes.complete.sha256+'.json' && isHash(axes.complete.sha256) && axes.complete.bytes>0,
      'Unidentified surface and material comparison');
    for (const [axis,rule] of [['radial_probe','g3t512'],['angular_probe','g5t256']]) {
      const q=axes.sources[axis];
      check(q.rule===rule && q.stationary===true && Number.isFinite(q.projected_inf) && q.projected_inf<=2e-5 &&
        isHash(q.shell_gradient_sha256) && isHash(q.projected_gradient_sha256),'Different measured independent material source');
    }
    for (const [j,name] of keys.entries()) {
      const a=Math.abs(v[j]), prev=bounds[name];
      if (a>prev.absolute_load) bounds[name]={absolute_load:a,signed_first_value:v[j],first_index:r.index,
        first_angle_deg:r.theta_deg,first_endpoint:r.endpoint,sampled_ties:1};
      else if (a===prev.absolute_load) bounds[name]={...prev,sampled_ties:prev.sampled_ties+1};
    }
    fields.push({index:r.index,angle_deg:r.theta_deg,endpoint:r.endpoint,x:r.x,d:r.d,operator:r.operator,
      source_step_sha256:r.source_step_sha256,material_gradient:r.material_gradient,loads:Object.fromEntries(keys.map((k,j)=>[k,v[j]])),
      amplitude_ratio:r.amplitude_ratio,primary_residual:r.projected_inf,constraint_residual:r.constraint_residual,
      independent_sources:axes.sources,full_surface_and_material_member:axes.complete});
  }
  const end=points[points.length-1];
  check(current.last_accepted_index===end.index && current.last_accepted_endpoint===end.endpoint,'Changed last accepted state');
  for (const [j,name] of measures.entries()) {
    const vs=window.map(r=>loads(r)[j]);
    check(same(vs,current.same_outgoing_window[name].values),'Different measured signed load sequence');
  }
  const updated={...old,accepted_controls:25,through_outgoing_deg:end.theta_deg,current_endpoint:end.endpoint,absolute_load_bounds:bounds};
  cases[position]=updated;
  const count=cases.reduce((n,c)=>n+c.accepted_controls,0), maxima=extrema(cases);
  check(count===603 && same(maxima,previous.observed_maxima_across_cases) &&
    bounds.lower_torque_Nm.sampled_ties===old.absolute_load_bounds.lower_torque_Nm.sampled_ties+3 &&
    keys.filter(k=>k!=='lower_torque_Nm').every(k=>same(bounds[k],old.absolute_load_bounds[k])),
    'Different 603-point load or tie inventory');
  const opposing=Math.abs(end.observed.drive_torque_Nm), positive=bounds.total_torque_Nm.signed_first_value;
  return {schema:plan.stem,previous_receipt:plan.previous.path,underlying_full_inventory:plan.base.path,
    previous_accepted_case_control_pairs:600,accepted_case_control_pairs:count,complete_first_return_paths:previous.complete_first_return_paths,
    coverage:previous.coverage,current_source:plan.current.path,physical_archive:current.archive,
    case_control_counts:Object.fromEntries(cases.map(c=>[label(c),c.accepted_controls])),
    accepted_outgoing_controls:fields,updated_case:updated,observed_maxima_across_cases:maxima,
    opposing_total_torque:{positive_angle_deg:bounds.total_torque_Nm.first_angle_deg,positive_Nm:positive,
      negative_angle_deg:end.theta_deg,negative_Nm:end.observed.drive_torque_Nm,
      difference_in_magnitudes_Nm:positive-opposing,relative_to_positive:(positive-opposing)/positive,
      absolute_torque_increasing_through_120:window.slice(1).every((r,i)=>Math.abs(r.observed.drive_torque_Nm)>Math.abs(window[i].observed.drive_torque_Nm))},
    comparison_scope:'The three source residuals refer to the same accepted field. The original per-quantity comparisons and surface grids are identified by full_surface_and_material_member at each control.'};
}

const root=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json'),'utf8'));
function read(spec) {
  const bytes=fs.readFileSync(path.join(root,spec.path));
  if (bytes.length!==spec.bytes || crypto.createHash('sha256').update(bytes).digest('hex')!==spec.sha256)
    throw Error('Different numerical source '+spec.path);
  return JSON.parse(bytes);
}
const result=receive(plan,read(plan.base),read(plan.previous),read(plan.prior),read(plan.current),read(plan.manifest));
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(result)+'\n');
