import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function receive(plan, previous, sources) {
  const check=(ok,message)=>{if(!ok) throw Error(message);};
  const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const label=c=>[c.thickness_mm,c.waist,c.lower_pole].join('/');
  const index={H040_soft_sync:'0.4/compliant/synchronous',H080_fixed_free:'0.8/fixed/free_yaw',H060_fixed_free:'0.6/fixed/free_yaw'};
  const cases=previous.cases.slice(), extensions=[];
  const names=['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  check(previous.accepted_case_control_pairs===596 && previous.complete_first_return_paths===2 &&
        cases.length===16 && Object.keys(sources).length===3,'Different previous inventory');
  for (const registered of plan.cases) {
    const key=registered.case, {history,step,physical,completion}=sources[key];
    const target=cases.findIndex(c=>label(c)===index[key]);
    check(target>=0 && extensions.every(e=>e.case!==index[key]),'Missing or repeated fixture '+key);
    const old=cases[target], bounds={...old.absolute_load_bounds};
    const obs=step.actual, [point]=history.added_controls;
    check(history.new_equilibria===0 && history.new_source_integrations===0 &&
          history.previous_count===old.accepted_controls && history.accepted_count===old.accepted_controls+1 &&
          history.added_count===1 && history.added_controls.length===1 && equal(point,history.last_accepted) &&
          point.index===history.previous_count && point.index===step.index && point.theta_deg===step.theta_deg &&
          point.source_predecessor===old.current_endpoint && step.source_predecessor===old.current_endpoint &&
          step.endpoint===point.endpoint && point.x===obs.x_sha256 && point.d===obs.d_sha256 &&
          point.operator===step.operator_identity && point.material_gradient.length===64 &&
          point.selected===step.selected_seed && point.selected==='source_predecessor' &&
          obs.source_rule==='g5t512' && obs.proper_pose && obs.constraint_residual<1e-7 &&
          point.projected_inf===obs.projected_inf && obs.projected_inf<=2e-5 && step.stationary_on_fine_rule &&
          step.sampled_stationary_chain_from_declared_anchor,'Different physical predecessor or field '+key);
    const member='source_step_'+String(step.index).padStart(3,'0')+'.json';
    check(history.originals[member].bytes===registered.step.bytes && history.originals[member].sha256===registered.step.sha256 &&
          point.source_step_sha256===registered.step.sha256 && equal(obs.finger_N,point.observed.finger_N) &&
          ['upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'].every(k=>obs[k]===point.observed[k]),
          'Different original material step or five loads '+key);
    const values=[...obs.finger_N,obs.upper_drive_torque_Nm,obs.lower_drive_torque_Nm,obs.drive_torque_Nm];
    check(values.length===5 && values.every(Number.isFinite),'Invalid measured load');
    for(const [i,name] of names.entries()) {
      const signed=values[i], magnitude=Math.abs(signed), bound=bounds[name];
      if(magnitude>bound.absolute_load) {
        bounds[name]={absolute_load:magnitude,signed_first_value:signed,first_index:point.index,first_angle_deg:point.theta_deg,
          first_endpoint:point.endpoint,sampled_ties:1};
      } else if(magnitude===bound.absolute_load) {
        bounds[name]={...bound,sampled_ties:bound.sampled_ties+1};
      }
    }
    const extension={case:index[key],previous_controls:old.accepted_controls,additional_controls:1,current_controls:history.accepted_count,
      previous_terminal:old.current_endpoint,current_terminal:point.endpoint,source:registered.history.path,
      archive_id:history.archive.archive_id,archive_sha256:history.archive.archive_sha256};
    if(key==='H040_soft_sync') {
      const incoming=history.source.incoming.prior_field;
      check(history.completed_requested_window && history.requested_last_index===point.index && point.index===24 &&
            physical.index===24 && physical.endpoint===point.endpoint && physical.shell_gradient.raw_sha256===point.material_gradient &&
            completion.through===24 && equal(completion.actual_end,step) &&
            incoming.endpoint===old.current_endpoint && incoming.index===23 &&
            history.originals['physical_024.json'].sha256===registered.physical.sha256 &&
            history.originals['prefix_complete.json'].sha256===registered.completion.sha256,
            'Different completed 115 to 120 degree window');
      extension.negative_torque_window={
        previous_index:incoming.index,previous_torque_Nm:incoming.observed.drive_torque_Nm,
        final_index:point.index,final_torque_Nm:obs.drive_torque_Nm,
        sampled_absolute_torque_decreased:Math.abs(obs.drive_torque_Nm)<Math.abs(incoming.observed.drive_torque_Nm)};
    } else {
      const nextIndex=point.index+1;
      const saved=history.pending[nextIndex+'/source_predecessor'];
      const trial=saved.record || saved;
      check(!history.completed_requested_window && (key==='H080_fixed_free'?point.index===15:point.index===21) &&
            Object.entries(history.original_stops).some(([n,v])=>!n.includes('/') && v.type==='TimeoutError') &&
            !trial.completed && trial.index===nextIndex && trial.seed_x===point.x && trial.seed_d===point.d &&
            trial.rule==='g5t512' && saved.actual_material,'Different next fixed-gap candidate '+key);
      extension.pending_index=nextIndex;
    }
    cases[target]={...old,accepted_controls:history.accepted_count,through_outgoing_deg:point.theta_deg,
      absolute_load_bounds:bounds,current_endpoint:point.endpoint};
    extensions.push(extension);
  }
  const maxima={};
  for(const name of names) {
    const absolute_load=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===absolute_load)
      .map(c=>({case:label(c),...c.absolute_load_bounds[name]}))};
    if(name.includes('torque')) check(equal(maxima[name],previous.observed_maxima_across_cases[name]),'Different global torque '+name);
    else check(maxima[name].attained_on.length===1 && maxima[name].attained_on[0].case===index.H080_fixed_free &&
               maxima[name].attained_on[0].first_index===15 && absolute_load>previous.observed_maxima_across_cases[name].absolute_load,
               'Different new sampled finger-force maximum');
  }
  const n=cases.reduce((count,c)=>count+c.accepted_controls,0);
  check(n===599 && extensions.find(e=>e.case===index.H040_soft_sync).negative_torque_window.sampled_absolute_torque_decreased,
        'Different combined count or final torque comparison');
  return {...previous,schema:plan.stem,previous_receipt:plan.previous.path,previous_accepted_case_control_pairs:596,
    accepted_case_control_pairs:n,extensions,observed_maxima_across_cases:maxima,cases};
}

const root=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_599_controls_4f20805d.json'),'utf8'));
function read(item) {
  const raw=fs.readFileSync(path.join(root,item.path));
  if(raw.length!==item.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==item.sha256)
    throw Error('Changed numerical source '+item.path);
  return JSON.parse(raw);
}
const source={};
for(const entry of plan.cases) {
  source[entry.case]={history:read(entry.history),step:read(entry.step)};
  if(entry.physical) source[entry.case].physical=read(entry.physical);
  if(entry.completion) source[entry.case].completion=read(entry.completion);
}
const result=receive(plan,read(plan.previous),source);
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(result)+'\n');
