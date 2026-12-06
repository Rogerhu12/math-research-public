import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function receive(plan, previous, response, signed, counts) {
  const check = (condition, message) => { if (!condition) throw Error(message); };
  const same = (a,b) => JSON.stringify(a) === JSON.stringify(b);
  const cases = structuredClone(previous.cases);
  const row = cases.find(c => c.thickness_mm === .4 && c.waist === 'compliant' && c.lower_pole === 'synchronous');
  const c = counts.H040_soft_sync;
  check(previous.accepted_case_control_pairs === 593 && cases.length === 16 &&
        previous.complete_first_return_paths === 2 && same(row,response.prior_bound) &&
        c.previously_published === row.accepted_controls && row.accepted_controls === 22 &&
        signed.previously_published_controls === 22 && signed.accepted_count === c.accepted &&
        c.accepted === 24 && signed.new_accepted_count === 2 && !c.first_return &&
        signed.first_return_reached === false, 'Different preceding held path or return count');
  check(response.new_equilibria === 0 && response.new_source_integrations === 0 &&
        signed.new_equilibria === 0 && signed.new_source_integrations === 0 &&
        same(response.original_archive,signed.physical_archive) &&
        same(c.chronological_pointer,signed.original_pointer) &&
        c.incoming_registration.checked_endpoint === row.current_endpoint &&
        signed.old_published_last.endpoint === row.current_endpoint, 'Different source archive or predecessor');
  const fields = response.received;
  const prior = fields[0].observation;
  check(fields.length === 3 && fields[0].index === 21 && signed.old_published_last.index === 21 &&
        prior.x_sha256 === signed.old_published_last.x && prior.d_sha256 === signed.old_published_last.d &&
        signed.added_controls.length === 2 && same(signed.added_columns.slice(0,8),
        ['index','theta_deg','endpoint_sha256','opening_0_N','opening_1_N','upper_Nm','lower_Nm','total_Nm']),
        'Changed original 105 degree control or load columns');
  const names = ['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  const sources = ['finger1_N','finger2_N','upper_Nm','lower_Nm','total_Nm'];
  const start = row.current_endpoint;
  for (const [i,control] of signed.added_controls.entries()) {
    const [index,theta,endpoint,...data] = control;
    const field = fields[i+1], observation = field.observation;
    const values = [...observation.finger_N,observation.upper_drive_torque_Nm,observation.lower_drive_torque_Nm,observation.drive_torque_Nm];
    const independent = signed.source_and_shape[index].sources;
    check(index === row.accepted_controls && index === field.index && theta === field.theta_deg &&
          theta === 5*index && /^[a-f0-9]{64}$/.test(endpoint) && field.selected_seed === 'source_predecessor' &&
          field.signed_node.summary === field.step.sha256+'.json' && field.signed_node.selected === field.selected_seed &&
          observation.proper_pose && observation.projected_inf <= 2e-5 && same(values,data.slice(0,5)) &&
          values.every(Number.isFinite) && ['g3t512','g5t256'].every(k =>
          independent[k].stationary && independent[k].projected_inf <= 2e-5), 'Different measured control '+index);
    if (i === 1) check(row.current_endpoint === signed.last_accepted.source_predecessor &&
      observation.x_sha256 === signed.last_accepted.x && observation.d_sha256 === signed.last_accepted.d &&
      field.step.sha256 === signed.last_accepted.source_step_sha256, 'Changed 110 to 115 degree connection');
    row.current_endpoint = 'path_objects/'+endpoint+'.npz';
    row.through_outgoing_deg = theta;
    row.accepted_controls++;
    for (const [j,name] of names.entries()) {
      const v=values[j], m=Math.abs(v), b=row.absolute_load_bounds[name];
      if(m>b.absolute_load) row.absolute_load_bounds[name]={absolute_load:m,signed_first_value:v,first_index:index,first_angle_deg:theta,first_endpoint:row.current_endpoint,sampled_ties:1};
      else if(m===b.absolute_load) b.sampled_ties++;
    }
  }
  check(row.current_endpoint === c.endpoint && row.current_endpoint === signed.last_accepted.endpoint &&
        row.accepted_controls === c.accepted && row.through_outgoing_deg === c.theta_deg, 'Different final held field');
  for(const [i,name] of names.entries()){
    const b=row.absolute_load_bounds[name], s=signed.interval_extrema[sources[i]];
    check(s.endpoint===b.first_endpoint && s.signed===b.signed_first_value && s.index===b.first_index &&
          s.theta_deg===b.first_angle_deg && Math.abs(s.signed)===b.absolute_load, 'Different observed bound '+name);
  }
  const maxima={};
  for(const name of names){
    const m=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load:m,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===m)
      .map(c=>({case:[c.thickness_mm,c.waist,c.lower_pole].join('/'),...c.absolute_load_bounds[name]}))};
  }
  const total=cases.reduce((sum,c)=>sum+c.accepted_controls,0);
  check(total===595 && same(maxima,previous.observed_maxima_across_cases), 'Different combined inventory');
  return {...previous,schema:plan.stem,previous_receipt:plan.previous.path,previous_accepted_case_control_pairs:593,
    accepted_case_control_pairs:total,extensions:[{case:'0.4/compliant/synchronous',previous_controls:22,additional_controls:2,
    current_controls:24,previous_terminal:start,current_terminal:row.current_endpoint,source:plan.response.path,
    archive_id:response.original_archive.archive_id,archive_sha256:response.original_archive.archive_sha256}],
    observed_maxima_across_cases:maxima,cases};
}

const root = path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_595_controls_4f20805d.json'),'utf8'));
function read(ref) {
  const b=fs.readFileSync(path.join(root,ref.path));
  if(b.length!==ref.bytes || crypto.createHash('sha256').update(b).digest('hex')!==ref.sha256) throw Error('Changed source '+ref.path);
  return JSON.parse(b);
}
const out=receive(plan,read(plan.previous),read(plan.response),read(plan.signed_path),read(plan.counts));
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(out)+'\n');
