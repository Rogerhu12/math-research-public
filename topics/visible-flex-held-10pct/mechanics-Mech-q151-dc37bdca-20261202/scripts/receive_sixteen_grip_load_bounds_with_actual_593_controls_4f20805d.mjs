import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function aggregate(plan,previous,extensions) {
  const check=(ok,message)=>{if(!ok) throw new Error(message)};
  const key=c=>[c.thickness_mm,c.waist,c.lower_pole].join('/');
  const digest=/^[a-f0-9]{64}$/;
  const labels=['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  const sourceLabels=['finger1_N','finger2_N','upper_Nm','lower_Nm','total_Nm'];
  check(previous.accepted_case_control_pairs===590 && previous.cases.length===16 && previous.complete_first_return_paths===2,'Different original inventory');
  const cases=JSON.parse(JSON.stringify(previous.cases)),changes=[];
  for(const [idx,doc] of extensions.entries()) {
    const reg=plan.extensions[idx], branch=doc.cases[0],id=key(branch);
    const row=cases.find(v=>key(v)===id);
    check(doc.cases.length===1 && id===reg.case && doc.new_equilibria===0 && doc.new_source_integrations===0,'Unexpected measured branch');
    check(row.accepted_controls===branch.previous_count && branch.previous_count===reg.previous && row.current_endpoint===branch.previous_endpoint && branch.accepted.length===reg.count && branch.accepted_count===reg.previous+reg.count,'Different chronological parent or control count');
    for(const node of branch.accepted) {
      check(node.index===row.accepted_controls && Math.abs(node.theta_deg-node.index*5)<1e-10 && node.source_predecessor===row.current_endpoint && node.selected==='source_predecessor' && node.endpoint!==row.current_endpoint,'Different chronological predecessor');
      check([node.x,node.d,node.source_step_sha256,node.material_gradient].every(v=>digest.test(v)) && Number.isFinite(node.projected_inf) && node.projected_inf<=2e-5,'Incomplete measured field');
      const o=node.observed, values=[...o.finger_N,o.upper_drive_torque_Nm,o.lower_drive_torque_Nm,o.drive_torque_Nm];
      check(values.length===5 && values.every(Number.isFinite),'Incomplete load measurement');
      for(const [i,name] of labels.entries()) {
        const bound=row.absolute_load_bounds[name],v=values[i],magnitude=Math.abs(v);
        if(magnitude>bound.absolute_load) row.absolute_load_bounds[name]={absolute_load:magnitude,signed_first_value:v,first_index:node.index,first_angle_deg:node.theta_deg,first_endpoint:node.endpoint,sampled_ties:1};
        else if(magnitude===bound.absolute_load) bound.sampled_ties++;
      }
      row.accepted_controls++;
      row.through_outgoing_deg=node.theta_deg;
      row.current_endpoint=node.endpoint;
    }
    check(row.current_endpoint===branch.last_accepted.endpoint && row.accepted_controls===branch.accepted_count,'Unexpected terminal state');
    for(const [i,name] of labels.entries()) {
      const b=row.absolute_load_bounds[name],s=branch.interval_extrema[sourceLabels[i]];
      check(s.endpoint===b.first_endpoint && s.index===b.first_index && s.theta_deg===b.first_angle_deg && s.signed===b.signed_first_value && Math.abs(s.signed)===b.absolute_load,'Different interval extremum '+name);
    }
    changes.push({case:id,previous_controls:branch.previous_count,additional_controls:branch.accepted.length,current_controls:row.accepted_controls,previous_terminal:branch.previous_endpoint,current_terminal:row.current_endpoint,source:reg.path,archive_id:branch.archive_id,archive_sha256:branch.sha256});
  }
  const maxima={};
  for(const name of labels) {
    const absolute_load=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===absolute_load).map(c=>({case:key(c),...c.absolute_load_bounds[name]}))};
  }
  const total=cases.reduce((sum,c)=>sum+c.accepted_controls,0);
  check(total===593 && JSON.stringify(maxima)===JSON.stringify(previous.observed_maxima_across_cases),'Different overall extrema or control count');
  return {...previous,schema:plan.stem,previous_receipt:plan.previous.path,previous_accepted_case_control_pairs:590,accepted_case_control_pairs:total,extensions:changes,observed_maxima_across_cases:maxima,cases};
}

const root=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_593_controls_4f20805d.json'),'utf8'));
function read(ref) {
  const data=fs.readFileSync(path.join(root,ref.path));
  if(data.length!==ref.bytes || crypto.createHash('sha256').update(data).digest('hex')!==ref.sha256) throw new Error('Different source '+ref.path);
  return JSON.parse(data);
}
const result=aggregate(plan,read(plan.previous),plan.extensions.map(read));
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(result)+'\n');
