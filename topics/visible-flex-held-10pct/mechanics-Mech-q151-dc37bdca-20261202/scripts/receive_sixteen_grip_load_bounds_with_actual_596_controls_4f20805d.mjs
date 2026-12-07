import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function receive(plan, {previous, response, step, physical, prefix, independent90}) {
  const check = (ok, message) => { if (!ok) throw Error(message); };
  const equal = (a,b) => JSON.stringify(a) === JSON.stringify(b);
  const cases = previous.cases.map(c => ({...c}));
  const label = c => [c.thickness_mm,c.waist,c.lower_pole].join('/');
  const row = cases.find(c=>label(c)==='0.2/fixed/free_yaw');
  const bounds = {...row.absolute_load_bounds};
  const prior = response.original_85;
  const [next] = response.added_controls;
  const obs = step.actual;
  check(previous.accepted_case_control_pairs===595 && cases.length===16 && row.accepted_controls===18 &&
        row.through_outgoing_deg===85 && prior.index===17 && prior.endpoint===row.current_endpoint &&
        response.current_path_controls===19 && response.added_controls.length===1 && equal(next,response.last_accepted) &&
        next.index===18 && next.theta_deg===90 && next.source_predecessor===prior.endpoint &&
        response.new_equilibria===0 && response.new_source_integrations===0, 'Different chronological incumbent or count');
  const trial = response.actual_90_candidates['18/source_predecessor'].record;
  check(equal(response.model.fixture,[.2,'fixed','free']) && response.model.spring_coordinates===0 &&
        trial.completed && trial.seed_x===prior.x && trial.seed_d===prior.d && trial.x_sha256===next.x &&
        'path_objects/'+trial.state===next.endpoint && next.selected===step.selected_seed &&
        next.selected==='source_predecessor' && next.source_step_sha256===plan.sources.step.sha256 &&
        next.material_gradient===physical.shell_gradient.raw_sha256 && next.operator===obs.operator_identity &&
        physical.model===response.physical_model_sha256 && physical.endpoint===step.endpoint &&
        step.endpoint===next.endpoint && obs.x_sha256===next.x && obs.d_sha256===next.d &&
        Object.keys(obs).every(k=>['projected_inf','projected_l2'].includes(k)
          ? Math.abs(obs[k]-physical.actual[k])<=1e-14 : equal(obs[k],physical.actual[k])) &&
        physical.actual.projected_inf<=2e-5 && equal(obs,response.actual_90) && obs.proper_pose &&
        step.stationary_on_fine_rule && obs.projected_inf<=2e-5 && physical.index===18 &&
        physical.theta===90 && prefix.through===18 && equal(prefix.actual_end,step) &&
        equal(prefix.accepted_indices,Array.from({length:19},(_,i)=>i)), 'Different physical state or source');
  for (const [key,name] of [['step','source_step_018.json'],['physical','physical_018.json'],['prefix','prefix_complete.json']]) {
    const original=response.original_payloads[name], registered=plan.sources[key];
    check(original.member===name && original.bytes===registered.bytes && original.sha256===registered.sha256,
          'Different original document '+name);
  }
  const names=Object.keys(bounds);
  const values={plus_open_N:obs.finger_N[0],minus_open_N:obs.finger_N[1],upper_torque_Nm:obs.upper_drive_torque_Nm,
    lower_torque_Nm:obs.lower_drive_torque_Nm,total_torque_Nm:obs.drive_torque_Nm};
  check(equal(obs.finger_N,next.observed.finger_N) && obs.upper_drive_torque_Nm===next.observed.upper_drive_torque_Nm &&
        obs.lower_drive_torque_Nm===next.observed.lower_drive_torque_Nm && obs.drive_torque_Nm===next.observed.drive_torque_Nm &&
        names.length===5, 'Different five measured loads');
  for (const name of names) {
    const v=values[name], magnitude=Math.abs(v), old=bounds[name];
    check(Number.isFinite(v), 'Non-finite load '+name);
    if (magnitude>old.absolute_load) {
      bounds[name]={absolute_load:magnitude,signed_first_value:v,first_index:next.index,first_angle_deg:next.theta_deg,
        first_endpoint:next.endpoint,sampled_ties:1};
    } else if (magnitude===old.absolute_load) {
      bounds[name]={...old,sampled_ties:old.sampled_ties+1};
    }
  }
  check(bounds.lower_torque_Nm.sampled_ties===19 && names.every(k=>bounds[k].absolute_load===row.absolute_load_bounds[k].absolute_load),
        'Different resulting path bound');
  row.absolute_load_bounds=bounds;
  row.accepted_controls+=1;
  row.through_outgoing_deg=next.theta_deg;
  row.current_endpoint=next.endpoint;
  const maxima={};
  for (const name of names) {
    const absolute_load=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===absolute_load)
      .map(c=>({case:label(c),...c.absolute_load_bounds[name]}))};
  }
  const count=cases.reduce((n,c)=>n+c.accepted_controls,0);
  check(count===596 && previous.complete_first_return_paths===2 && equal(maxima,previous.observed_maxima_across_cases),
        'Different combined maxima or number of measured controls');

  const fine=independent90.find(v=>v.case==='contact-H020-fixed-free90-actual1245-true-G5-Krylov-after-current-budget');
  check(fine.angle_deg===90 && fine.allowed===1245 && fine.gradient_inf<=2e-5 && fine.x!==next.x &&
        fine.d===next.d && equal(fine.face_grid,physical.face.grid) && equal(fine.face_grid,[48,512]) &&
        ['g3t512','g5t256'].every(k=>fine.independent_sources[k].stationary && physical.source_axes[k].stationary &&
        physical.source_axes[k].quantities.above_two_percent.length===0) &&
        physical.face.face_sampling.radial.passes && physical.face.face_sampling.angular.passes,
        'Different independent field, face sampling or material rule');
  const metric=(a,b)=>{
    check(Number.isFinite(a) && Number.isFinite(b) && b!==0,'Invalid relative comparison');
    const change=Math.abs(a-b)/Math.abs(b);
    return {chronological_633:a,independent_1245:b,relative_to_1245:change,within_two_percent:change<=.02};
  };
  const face=physical.face.fine_envelope;
  const spatial={
    plus_open_N:metric(obs.finger_N[0],fine.opening_N[0]),minus_open_N:metric(obs.finger_N[1],fine.opening_N[1]),
    amplitude_ratio:metric(obs.amplitude_ratio,fine.shape.projected_amplitude_ratio),
    membrane_J:metric(obs.membrane_J,fine.material_energy_J.membrane),bending_J:metric(obs.bending_J,fine.material_energy_J.bending),
    shell_J:metric(obs.shell_J,fine.material_energy_J.shell)
  };
  for(const key of ['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain']) {
    spatial[key]=metric(face[key],fine.face[key]);
  }
  const moments=Object.fromEntries([['upper',obs.upper_drive_torque_Nm],['lower',obs.lower_drive_torque_Nm],['total',obs.drive_torque_Nm]]
    .map(([k,v])=>[k,{chronological_Nm:v,independent_Nm:fine.moments_Nm[k],absolute_difference_Nm:Math.abs(v-fine.moments_Nm[k])}]));
  const axes=Object.fromEntries(Object.entries(physical.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.projected_inf,
    compared:Object.keys(v.quantities.items).length,max_relative_to_fine:Math.max(...Object.values(v.quantities.items).map(z=>z.relative_to_fine))}]));
  const angle={source:plan.sources.independent90.path,chronological_x:next.x,independent_x:fine.x,
    same_angle_degrees:90,face_grid:physical.face.grid,spatial,near_zero_moments:moments,chronological_material_sources:axes,
    chronological_face_sampling:{radial:physical.face.face_sampling.radial.passes,angular:physical.face.face_sampling.angular.passes},
    chronological_spectrum:step.selected_spectrum_classification,same_control_candidate_differences:step.actual_same_control_comparison};
  return {...previous,schema:plan.stem,previous_receipt:plan.sources.previous.path,previous_accepted_case_control_pairs:595,
    accepted_case_control_pairs:count,extensions:[{case:label(row),previous_controls:18,additional_controls:1,current_controls:19,
    previous_terminal:prior.endpoint,current_terminal:next.endpoint,source:plan.sources.response.path,archive_id:response.archive.archive_id,
    archive_sha256:response.archive.archive_sha256}],observed_maxima_across_cases:maxima,cases,independent_90_degree_comparison:angle};
}

const root=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_596_controls_4f20805d.json'),'utf8'));
const source={};
for(const [key,item] of Object.entries(plan.sources)) {
  const raw=fs.readFileSync(path.join(root,item.path));
  if(raw.length!==item.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==item.sha256)
    throw Error('Changed original source '+item.path);
  source[key]=JSON.parse(raw);
}
const result=receive(plan,source);
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(result)+'\n');
