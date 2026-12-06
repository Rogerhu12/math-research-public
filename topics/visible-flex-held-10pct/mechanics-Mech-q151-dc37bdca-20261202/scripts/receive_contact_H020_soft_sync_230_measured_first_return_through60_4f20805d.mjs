import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

export function receive(plan,raw,hash) {
  function check(ok,text) { if (!ok) throw Error(text); }
  const ordered=x=>Array.isArray(x)?x.map(ordered):x && typeof x==='object'?
    Object.fromEntries(Object.keys(x).sort().map(k=>[k,ordered(x[k])])):x;
  const same=(a,b)=>JSON.stringify(ordered(a))===JSON.stringify(ordered(b));
  const doc={};
  for (const [key,ref] of Object.entries(plan.sources)) {
    check(raw[key].length===ref.bytes && hash(raw[key])===ref.sha256,'Changed original '+key);
    doc[key]=JSON.parse(raw[key]);
  }
  const {registration:reg,manifest:run,pointer:h,before,held,physical, failure,times}=doc;
  const out=run.outputs;
  for (const [role,member] of Object.entries({pointer:'source_path_progress.json',before:'source_step_011.json',
    held:'source_step_012.json',physical:'physical_012.json',failure:'failure_select.json',
    times:'actual_material_search_call_times.json'})) {
    check(out[member].sha256===plan.sources[role].sha256 && out[member].bytes===plan.sources[role].bytes,
      'Different registered member '+member);
  }
  check(run.job.name===reg.case && run.script_sha256===reg.producer_entry[1] && run.solver_step==='failure' &&
    reg.pointer_sha256===plan.sources.pointer.sha256 && Number(run.run_id)===reg.run_id &&
    h.request_sha256===reg.source_registration_sha256 && same(h.physical_model,reg.physical_model) &&
    h.physical_model.h_mm===0.2 && h.physical_model.fixture==='compliant-sync' &&
    h.physical_model.shell===639 && h.physical_model.allowed_shell===632 && h.physical_model.spring_coordinates===2 &&
    Object.keys(reg.previous_nodes).length===12 && Object.entries(reg.previous_nodes).every(([i,n])=>same(n,h.nodes[i])) &&
    reg.accepted_count===13 && Object.keys(h.nodes).length===13 && !h.nodes[13] && failure.type==='TimeoutError',
    'Different chronological history or checkpoint');
  const previous=h.candidates['11/'+h.nodes[11].selected],current=h.candidates['12/'+h.nodes[12].selected];
  const ao=held.actual, gradient=physical.shell_gradient, state=out[held.endpoint];
  check(h.nodes[11].summary===plan.sources.before.sha256+'.json' && h.nodes[12].summary===plan.sources.held.sha256+'.json' &&
    before.index===11 && held.index===12 && Math.abs(held.theta_deg-60)<1e-10 && held.selected_seed===current.name &&
    current.completed && previous.completed && current.name==='source_predecessor' &&
    before.endpoint==='path_objects/'+previous.state && held.source_predecessor===before.endpoint &&
    current.seed_x===before.actual.x_sha256 && current.seed_d===before.actual.d_sha256 &&
    held.endpoint==='path_objects/'+current.state && state.sha256+'.npz'===current.state &&
    state.npy_raw_payload_sha256['x.npy']===ao.x_sha256 && state.npy_raw_payload_sha256['d.npy']===ao.d_sha256 &&
    ao.x_sha256===current.x_sha256 && ao.d_sha256===current.d_sha256 && ao.operator_identity===current.operator_identity &&
    held.stationary_on_fine_rule && held.sampled_stationary_chain_from_declared_anchor && ao.proper_pose &&
    ao.source_rule==='g5t512' && ao.projected_inf<=2e-5 && ao.constraint_residual<1e-7 &&
    physical.endpoint===held.endpoint && physical.index===12 && same(physical.actual,ao) &&
    out[gradient.file].npy_raw_payload_sha256['gradient.npy']===gradient.raw_sha256 &&
    out[gradient.file].sha256===gradient.npz_sha256 && physical.spectrum===held.selected_spectrum_classification,
    'Different accepted field, physical predecessor or true G5 gradient');
  const originals=Object.entries(h.candidates).filter(([k])=>k.startsWith('13/'));
  check(originals.length===2 && originals.every(([,c])=>out['path_objects/'+c.state].sha256+'.npz'===c.state) &&
    h.candidates['13/source_predecessor'].completed && !h.candidates['13/same_control_native'].completed,
    'Different pending comparison');
  const pair=['finger_N','finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm',
    'amplitude_ratio','projected_C_mm','projected_S_mm','projected_inf','total_potential_J'];
  const observed=Object.fromEntries(pair.map(k=>[k,ao[k]]));
  const independent={member:'physical_012.json',sha256:plan.sources.physical.sha256,axes:physical.source_axes,
    face_envelope:physical.face.fine_envelope,face_grid:physical.face.grid,shape:physical.shape};
  const row={index:12,theta_deg:held.theta_deg,endpoint:held.endpoint,source_predecessor:before.endpoint,x:ao.x_sha256,
    d:ao.d_sha256,operator:ao.operator_identity,material_gradient:gradient.raw_sha256,
    source_step_sha256:plan.sources.held.sha256,classification:physical.spectrum,observed,independent};
  const timing=Object.fromEntries(Object.entries(times.calls).filter(([key])=>/^(12|13)\//.test(key))
    .map(([k,v])=>[k,Object.fromEntries(Object.entries(v).filter(([name])=>/material_(gradient|tangent)$/.test(name)))]));
  return {cases:[{case:plan.case,thickness_mm:0.2,waist:'compliant',lower_pole:'synchronous',
    archive_id:reg.archive_id,archive_sha256:reg.archive_sha256,history_pointer:reg.pointer_sha256,
    previous_count:12,accepted_count:13,previous_endpoint:before.endpoint,accepted:[row],
    next_unaccepted:Object.fromEntries(originals)}],source_call_times:timing,new_equilibria:0,new_source_integrations:0};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const dir=resolve(dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(readFileSync(resolve(dir,'parameters/contact_H020_soft_sync_230_measured_first_return_through60_4f20805d.json')));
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
