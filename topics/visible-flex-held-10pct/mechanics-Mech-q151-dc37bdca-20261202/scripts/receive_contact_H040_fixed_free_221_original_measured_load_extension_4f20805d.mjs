import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync,readFileSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const digest=b=>createHash('sha256').update(b).digest('hex');

export function receive(plan,raw,hash){
  const check=(v,msg)=>{if(!v) throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const get=k=>{
    const f=plan.sources[k],b=raw[k];
    check(typeof b==='string' && b.length===f.bytes && hash(b)===f.sha256,'Changed original '+k);
    return JSON.parse(b);
  };
  const cases=[];
  for(const item of plan.cases){
    const key=item.case, source=n=>get(key+'/'+n), file=n=>plan.sources[key+'/'+n];
    const run=source('manifest'), h=source('pointer'), before=source('physical_continuation'),
      next=source('new_registration'), old=source('actual_original_chronological_prefix_from_archive.json');
    check(next.case===run.job.name && run.solver_step==='failure' &&
          run.script_sha256===next.producer_entry[1] && run.job.args.includes(file('physical_continuation').sha256) &&
          next.producer_request[1]===file('physical_continuation').sha256 &&
          run.outputs['source_path_progress.json'].sha256===file('pointer').sha256 &&
          file('pointer').sha256===next.pointer_sha256 && h.request_sha256===before.source_registration_sha256 &&
          same(h.physical_model,next.physical_model) && same(h.physical_model,before.physical_model) &&
          h.physical_model.A===next.control_rows_sha256 && h.physical_model.W===next.allowed_frame_sha256 &&
          h.physical_model.spring_coordinates===item.spring_coordinates && next.allowed_shell===item.allowed_shell &&
          (item.waist==='fixed' ? item.spring_coordinates===0 : item.spring_coordinates===2),
          'Different physical continuation or allowable fixture');
    const outputs=run.outputs;
    check(outputs['actual_original_chronological_prefix_from_archive.json'].sha256===
          file('actual_original_chronological_prefix_from_archive.json').sha256 &&
          old.archive_id===before.archive_id && old.archive_sha256===before.archive_sha256 &&
          old.extra_shell_integrations===0 && old.nodes.length===before.accepted_count &&
          Object.keys(next.previous_nodes).length===before.accepted_count &&
          Object.keys(h.nodes).length===next.accepted_count,'Different signed predecessor archive');
    let parent=null, sx=null, sd=null;
    for(const [i,p] of old.nodes.entries()){
      const node=h.nodes[i], c=h.candidates[i+'/'+node.selected];
      check(p.index===i && same(node,next.previous_nodes[i]) && node.summary===p.source_step_sha256+'.json' &&
            node.detail===p.detail_sha256+'.json' && c.completed && c.x_sha256===p.x_sha256 &&
            c.d_sha256===p.d_sha256 && p.endpoint==='path_objects/'+c.state && (!i||p.source_predecessor===parent) &&
            p.G5_gradient_sha256===outputs['materials/saved_g5_'+c.x_sha256+'.npz'].npy_raw_payload_sha256['gradient.npy'],
            'Different previously accepted source field');
      parent=p.endpoint;sx=p.x_sha256;sd=p.d_sha256;
    }
    const start=parent, accepted=[];
    for(let i=old.nodes.length;i<next.accepted_count;i++){
      const tail=String(i).padStart(3,'0')+'.json',name='source_step_'+tail,n=h.nodes[i],c=h.candidates[i+'/'+n.selected];
      const s=source(name),a=s.actual,g=outputs['materials/saved_g5_'+c.x_sha256+'.npz'].npy_raw_payload_sha256['gradient.npy'];
      const state=outputs[s.endpoint];
      check(outputs[name].sha256===file(name).sha256 && n.summary===file(name).sha256+'.json' &&
            s.index===i && Math.abs(s.theta_deg-5*i)<1.e-10 && s.source_predecessor===parent &&
            s.selected_seed===n.selected && c.completed && c.rule===a.source_rule && a.source_rule==='g5t512' &&
            s.stationary_on_fine_rule && s.sampled_stationary_chain_from_declared_anchor &&
            a.proper_pose && a.projected_inf<=2.e-5 && a.constraint_residual<1.e-7 &&
            s.operator_identity===a.operator_identity && a.operator_identity===c.operator_identity &&
            c.x_sha256===a.x_sha256 && c.d_sha256===a.d_sha256 && s.endpoint==='path_objects/'+c.state &&
            state.sha256+'.npz'===c.state && state.npy_raw_payload_sha256['x.npy']===c.x_sha256 &&
            state.npy_raw_payload_sha256['d.npy']===c.d_sha256 && /^[a-f0-9]{64}$/.test(g),
            'Different accepted material field, control or gradient');
      if(n.selected==='source_predecessor')check(c.seed_x===sx && c.seed_d===sd,'Different numerical starting field');
      const columns=['finger_N','finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm',
                     'amplitude_ratio','projected_C_mm','projected_S_mm','projected_inf','total_potential_J'];
      check(a.finger_N.length===2 && a.finger_travel_mm.length===2 &&
            columns.every(k=>(Array.isArray(a[k])?a[k]:[a[k]]).every(Number.isFinite)),'Invalid mechanical response');
      let independent=null;
      const physName='physical_'+tail;
      if(outputs[physName]){
        const p=source(physName);
        check(file(physName).sha256===outputs[physName].sha256 && p.index===i && p.endpoint===s.endpoint &&
              p.actual.x_sha256===a.x_sha256 && p.actual.d_sha256===a.d_sha256 && p.shell_gradient.raw_sha256===g,
              'Different independent source field');
        independent={source:physName,sha256:file(physName).sha256,shape:p.shape,face_envelope:p.face.fine_envelope,
          source_axes:Object.fromEntries(Object.entries(p.source_axes).map(([k,v])=>
              [k,{stationary:v.stationary,projected_inf:v.projected_inf??v.actual?.projected_inf}]))};
      }
      accepted.push({index:i,theta_deg:s.theta_deg,endpoint:s.endpoint,source_predecessor:parent,
        x:c.x_sha256,d:c.d_sha256,material_gradient:g,operator:s.operator_identity,
        source_step_sha256:file(name).sha256,stability:s.selected_spectrum_classification,
        observed:Object.fromEntries(columns.map(k=>[k,a[k]])),independent});
      parent=s.endpoint;sx=c.x_sha256;sd=c.d_sha256;
    }
    const i=next.accepted_count, c=h.candidates[i+'/source_predecessor'];
    check(c && !c.completed && c.seed_x===sx && c.seed_d===sd,'Different pending field');
    cases.push({case:key,thickness_mm:item.thickness_mm,waist:item.waist,lower_pole:item.lower_pole,
      allowed_shell:item.allowed_shell,spring_coordinates:item.spring_coordinates,previous_count:old.nodes.length,accepted_count:i,
      previous_endpoint:start,archive_id:next.archive_id,archive_sha256:next.archive_sha256,
      history_pointer:next.pointer_sha256,accepted,
      next_unaccepted:{index:i,theta_deg:i*5,x:c.x_sha256,d:c.d_sha256,operator:c.operator_identity}});
  }
  check(cases.length===1 && cases.reduce((s,c)=>s+c.accepted.length,0)===plan.additional_measured_case_controls,'Different chronological coverage');
  return {additional_measured_case_controls:plan.additional_measured_case_controls,new_source_integrations:0,new_equilibria:0,
    units:{finger_N:'N per finger along the opening direction',moments:'N m in the original drive convention'},cases};
}

if(process.argv[1] && pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
  const [, ,registration,out]=process.argv,plan=JSON.parse(readFileSync(registration,'utf8')),raw={};
  for(const [key,m] of Object.entries(plan.sources)){
    const p=resolve(base,m.path);
    raw[key]=existsSync(p)?readFileSync(p,'utf8'):execFileSync('git',['show',m.publication+':./'+m.path],
      {cwd:base,maxBuffer:100000,encoding:'utf8'});
  }
  writeFileSync(out,JSON.stringify(receive(plan,raw,digest),null,2)+'\n');
}
