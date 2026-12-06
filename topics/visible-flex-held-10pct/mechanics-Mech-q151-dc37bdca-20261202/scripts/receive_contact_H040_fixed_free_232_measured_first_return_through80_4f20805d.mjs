import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

export function receive(plan, raw, hash){
  const check=(v,msg)=>{if(!v)throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const input=k=>{
    const m=plan.sources[k],s=raw[k];
    check(typeof s==='string' && s.length===m.bytes && hash(s)===m.sha256,'Different input '+k);
    return JSON.parse(s);
  };
  const earlier=input('previous_bounds');
  check(earlier.accepted_case_control_pairs===plan.previous_measured,'Different previously received fields');
  const cases=[];
  for(const item of plan.cases){
    const key=item.case,reg=input(key+'/continuation'),run=input(key+'/manifest'),h=input(key+'/pointer');
    const old=earlier.cases.find(a=>a.thickness_mm===item.thickness_mm && a.waist===item.waist && a.lower_pole===item.lower_pole);
    const n=old.accepted_controls;
    check(run.job.name===reg.case && run.solver_step==='failure' && run.script_sha256===reg.producer_entry[1] &&
          run.outputs['source_path_progress.json'].sha256===reg.pointer_sha256 && reg.pointer_sha256===plan.sources[key+'/pointer'].sha256 &&
          same(h.physical_model,reg.physical_model) && h.request_sha256===reg.source_registration_sha256 &&
          Object.entries(reg.previous_nodes).every(([i,node])=>same(node,h.nodes[i])) &&
          Object.keys(h.nodes).length===reg.accepted_count,'Different original chronological archive');
    const node=h.nodes[n-1], last=h.candidates[(n-1)+'/'+node.selected];
    let parent='path_objects/'+last.state, sx=last.x_sha256, sd=last.d_sha256;
    const oldEnd=parent;
    const anchors=Object.values(old.absolute_load_bounds).filter(a=>a.first_index===n-1);
    check(last.completed && old.current_endpoint===parent && anchors.every(a=>a.first_endpoint===parent),'Different published predecessor');
    const rows=[];
    for(let i=n;i<reg.accepted_count;i++){
      const suffix=String(i).padStart(3,'0')+'.json', name='source_step_'+suffix;
      const step=input(key+'/'+name),ao=step.actual,choice=h.nodes[i],c=h.candidates[i+'/'+choice.selected];
      const grad='materials/saved_g5_'+c.x_sha256+'.npz', g=run.outputs[grad], state=run.outputs[step.endpoint];
      check(run.outputs[name].sha256===plan.sources[key+'/'+name].sha256 && choice.summary===run.outputs[name].sha256+'.json' &&
            step.index===i && Math.abs(step.theta_deg-5*i)<1e-10 && step.source_predecessor===parent &&
            c.completed && step.selected_seed===choice.selected && step.stationary_on_fine_rule &&
            step.sampled_stationary_chain_from_declared_anchor && ao.source_rule===c.rule && c.rule==='g5t512' &&
            ao.proper_pose && ao.projected_inf<=2e-5 && ao.constraint_residual<1e-7 &&
            ao.x_sha256===c.x_sha256 && ao.d_sha256===c.d_sha256 && step.operator_identity===c.operator_identity &&
            ao.operator_identity===step.operator_identity && step.endpoint==='path_objects/'+c.state &&
            state.sha256+'.npz'===c.state && state.npy_raw_payload_sha256['x.npy']===c.x_sha256 &&
            state.npy_raw_payload_sha256['d.npy']===c.d_sha256 && /^[a-f0-9]{64}$/.test(g.npy_raw_payload_sha256['gradient.npy']),
            'Different measured stationary field');
      if(c.name==='source_predecessor')check(c.seed_x===sx && c.seed_d===sd,'Different consecutive integration');
      const physicalName='physical_'+suffix;
      let independent=null;
      if(run.outputs[physicalName]){
        const p=input(key+'/'+physicalName);
        check(run.outputs[physicalName].sha256===plan.sources[key+'/'+physicalName].sha256 && p.index===i &&
              p.endpoint===step.endpoint && p.actual.x_sha256===c.x_sha256 && p.actual.d_sha256===c.d_sha256 &&
              p.shell_gradient.raw_sha256===g.npy_raw_payload_sha256['gradient.npy'],'Different same-field engineering read');
        independent={member:physicalName,sha256:run.outputs[physicalName].sha256,
          axes:Object.fromEntries(Object.entries(p.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.projected_inf}])),
          face_envelope:p.face.fine_envelope,face_grid:p.face.grid,shape:p.shape};
      }
      const tags=['finger_N','finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm',
        'amplitude_ratio','projected_C_mm','projected_S_mm','projected_inf','total_potential_J'];
      const observed=Object.fromEntries(tags.map(k=>[k,ao[k]]));
      check(ao.finger_N.length===2 && [...ao.finger_N,ao.upper_drive_torque_Nm,ao.lower_drive_torque_Nm,ao.drive_torque_Nm].every(Number.isFinite),'Invalid load');
      rows.push({index:i,theta_deg:step.theta_deg,endpoint:step.endpoint,source_predecessor:parent,x:c.x_sha256,d:c.d_sha256,
        operator:c.operator_identity,material_gradient:g.npy_raw_payload_sha256['gradient.npy'],source_step_sha256:run.outputs[name].sha256,
        classification:step.selected_spectrum_classification,independent,observed});
      parent=step.endpoint;sx=c.x_sha256;sd=c.d_sha256;
    }
    const pending=Object.values(h.candidates).filter(c=>c.index===reg.accepted_count);
    const next=pending.find(c=>c.name==='source_predecessor');
    if(next)check(next.seed_x===sx && next.seed_d===sd,'Different unfinished next control');
    cases.push({case:key,thickness_mm:item.thickness_mm,waist:item.waist,lower_pole:item.lower_pole,
      archive_id:reg.archive_id,archive_sha256:reg.archive_sha256,history_pointer:reg.pointer_sha256,
      accepted_count:reg.accepted_count,previous_count:n,previous_endpoint:oldEnd,accepted:rows,
      next_unaccepted:pending.map(c=>({index:c.index,candidate:c.name,completed:c.completed,x:c.x_sha256,d:c.d_sha256,operator:c.operator_identity}))});
  }
  const added=cases.reduce((s,v)=>s+v.accepted.length,0);
  check(added===plan.additional_case_controls,'Different additional coverage');
  return {previous_measured_case_controls:plan.previous_measured,additional_case_controls:added,
    units:{finger_N:'N per finger along its own opening direction',moments:'N m in the original drive convention'},
    new_equilibria:0,new_source_integrations:0,cases};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const dir=resolve(dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(readFileSync(resolve(dir,'parameters/contact_H040_fixed_free_232_measured_first_return_through80_4f20805d.json')));
  const hash=body=>createHash('sha256').update(body).digest('hex'),raw={};
  for(const [key,ref] of Object.entries(plan.sources)){
    let data;
    try {data=readFileSync(resolve(dir,ref.path),'utf8');} catch(error){if(error.code!=='ENOENT')throw error;}
    if(!data||data.length!==ref.bytes||hash(data)!==ref.sha256) {
      data=execFileSync('git',['show',ref.publication+':./'+ref.path],{cwd:dir,encoding:'utf8',maxBuffer:100000});
    }
    raw[key]=data;
  }
  process.stdout.write(JSON.stringify(receive(plan,raw,hash),null,2)+'\n');
}
