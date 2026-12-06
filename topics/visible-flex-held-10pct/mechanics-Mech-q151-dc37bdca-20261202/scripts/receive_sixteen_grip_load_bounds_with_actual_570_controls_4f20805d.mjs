import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function build(plan, inputs) {
  const prior = inputs.prior, cases = JSON.parse(JSON.stringify(prior.cases));
  const keyOf = c => [c.thickness_mm,c.waist,c.lower_pole].join('/');
  const byKey = new Map(cases.map(c=>[keyOf(c),c]));
  const channels = ['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  const check = (ok,message) => {if (!ok) throw Error(message);};
  const c=byKey.get(plan.case), d=inputs.summary, rows=inputs.rows;
  check(prior.accepted_case_control_pairs===plan.previous_total && byKey.size===16 &&
    cases.reduce((n,x)=>n+x.accepted_controls,0)===plan.previous_total && c,'Different parent inventory');
  for (const key of ['summary','rows']) {
    const src=plan.sources[key], name=src.path.split('/').at(-1), saved=inputs.manifest.outputs[name];
    check(saved.bytes===src.bytes && saved.sha256===src.sha256,'Different original publication '+name);
  }
  const part=d.newly_received_parts[0];
  check(d.newly_received_parts.length===1 && part.sha256===plan.sources.rows.sha256 && part.bytes===plan.sources.rows.bytes &&
    part.first===c.accepted_controls && part.stop===d.accepted_count && d.accepted_count===part.first+rows.length &&
    d.previously_published_controls===c.accepted_controls && d.previous_endpoint===c.current_endpoint &&
    d.added_count===rows.length && d.new_equilibria===0 && d.new_source_integrations===0 && !d.first_return_reached &&
    d.coordinates.shell===4131 && d.coordinates.allowed_shell===4125 && d.coordinates.material_rule==='g5t512',
    'Different source history or original material rule');
  const previous=c.current_endpoint, countBefore=c.accepted_controls;
  for(const row of rows){
    const o=row.observed, vals=[...o.finger_N,o.upper_drive_torque_Nm,o.lower_drive_torque_Nm,o.drive_torque_Nm];
    check(row.index===c.accepted_controls && row.theta_deg===5*row.index && row.selected==='source_predecessor' &&
      row.source_predecessor===c.current_endpoint && /^path_objects\/[a-f0-9]{64}\.npz$/.test(row.endpoint) &&
      [row.x,row.d,row.operator,row.material_gradient,row.source_step_sha256].every(s=>/^[a-f0-9]{64}$/.test(s)) &&
      vals.length===5 && vals.every(Number.isFinite) && Math.abs(vals[2]+vals[3]-vals[4])<1e-12,
      'Different accepted source field or measured loads');
    for(const [i,name] of channels.entries()){
      const v=vals[i], abs=Math.abs(v), b=c.absolute_load_bounds[name];
      if(abs>b.absolute_load)c.absolute_load_bounds[name]={absolute_load:abs,signed_first_value:v,first_index:row.index,
        first_angle_deg:row.theta_deg,first_endpoint:row.endpoint,sampled_ties:1};
      else if(abs===b.absolute_load)b.sampled_ties++;
    }
    c.current_endpoint=row.endpoint;
    c.accepted_controls++;
    c.through_outgoing_deg=row.theta_deg;
  }
  check(c.current_endpoint===d.last_accepted.endpoint && JSON.stringify(rows.at(-1))===JSON.stringify(d.last_accepted) &&
    d.accepted_count===c.accepted_controls,'Different terminal field');
  const sourceNames=['finger1_N','finger2_N','upper_Nm','lower_Nm','total_Nm'];
  for(const [i,name] of channels.entries()){
    const a=d.interval_extrema[sourceNames[i]], b=c.absolute_load_bounds[name];
    check(a.index===b.first_index && a.endpoint===b.first_endpoint && a.signed===b.signed_first_value &&
      Math.abs(a.signed)===b.absolute_load,'Different original prefix extremum '+name);
  }
  const extensions=[{case:plan.case,previous_controls:countBefore,additional_controls:rows.length,current_controls:c.accepted_controls,
    previous_terminal:previous,current_terminal:c.current_endpoint,source:plan.sources.rows.path,
    archive_id:d.archive.archive_id,archive_sha256:d.archive.archive_sha256}];
  const total=cases.reduce((n,c)=>n+c.accepted_controls,0), maxima={};
  check(total===plan.measured_total,'Different total number of controls');
  for(const name of channels){
    const absolute_load=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===absolute_load)
      .map(c=>({case:keyOf(c),...c.absolute_load_bounds[name]}))};
  }
  return {schema:plan.schema,scope:prior.scope,previous_receipt:plan.sources.prior.path,previous_accepted_case_control_pairs:plan.previous_total,
    accepted_case_control_pairs:total,complete_first_return_paths:cases.filter(c=>c.accepted_controls===145).length,
    units:prior.units,extensions,observed_maxima_across_cases:maxima,cases};
}

const [base='.'] = process.argv.slice(2);
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/sixteen_grip_load_bounds_with_actual_570_controls_4f20805d.json'),'utf8'));
const data={};
for(const [key,src] of Object.entries(plan.sources)){
  const body=fs.readFileSync(path.join(base,src.path));
  if(body.length!==src.bytes || createHash('sha256').update(body).digest('hex')!==src.sha256) throw Error('Changed original source '+src.path);
  data[key]=JSON.parse(body);
}
process.stdout.write(JSON.stringify(build(plan,data),null,2)+'\n');
