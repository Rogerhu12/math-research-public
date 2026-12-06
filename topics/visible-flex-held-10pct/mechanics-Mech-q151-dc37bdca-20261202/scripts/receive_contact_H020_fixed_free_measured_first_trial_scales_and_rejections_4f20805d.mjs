import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync,readFileSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';

const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const digest = value => createHash('sha256').update(value).digest('hex');

export function receive(plan,raw,hash) {
  const check=(ok,why)=>{if(!ok)throw Error(why)};
  function read(name) {
    const spec=plan.sources[name],bytes=raw[name];
    check(bytes.length===spec.bytes&&hash(bytes)===spec.sha256,'Different original '+name);
    return JSON.parse(bytes);
  }
  const run=read('manifest'),ptr=read('pointer'),timing=read('timing'),controls=[];
  check(run.case===plan.case&&String(run.run_id)===String(plan.run_id)&&ptr.physical_model.fixture[0]===.2&&
    ptr.physical_model.fixture.slice(1).join('/')==='fixed/free'&&ptr.physical_model.spring_coordinates===0&&
    ptr.physical_model.source_rule==='g5t512','Different measured history');
  let rejects=0,previous=null;
  for(let i=10;i<=13;i++) {
    const k='detail'+i,p=read(k),node=ptr.nodes[i],c=ptr.candidates[i+'/'+node.selected];
    const item=plan.sources[k];
    check(item.sha256+'.json'===node.detail&&run.outputs['path_objects/'+node.detail].sha256===item.sha256&&
      p.index===i&&p.selected_seed===node.selected&&p.selected_seed==='source_predecessor'&&p.dual_seed_reasons.length===0&&
      p.stationary_on_fine_rule&&p.endpoint==='path_objects/'+c.state&&p.actual.x_sha256===c.x_sha256&&
      (previous===null||p.source_predecessor===previous),'Different stationary chronology');
    previous=p.endpoint;
    const meas=p.candidates.source_predecessor,seed=meas.mixed_rule_at_seed,g=meas.gradient_first,
          t=g.chronological_chord,work=meas.trace.low_rule_material_search,first=work.steps[0],
          gt=Object.entries(timing.calls).filter(([a])=>a.startsWith(i+'/'));
    check(gt.length===1 && t.accepted&&t.source_rule==='g5t512'&&seed.source_rule==='g3t256'&&
      seed.operator_identity===t.operator&&c.seed_x===seed.x_sha256&&t.latest===p.source_predecessor&&
      first.iteration===0&&first.old_projected_inf===g.final_gradient_inf&&first.slope_Nmm<0,
      'Different chronological proposal or material-source timing');
    const trials=first.trials.map(tr=>({alpha:tr.alpha,accepted:tr.accepted,total_J:tr.potential_J,
      projected_inf:tr.projected_inf,Armijo_limit_J:g.final_potential_J+1e-4*tr.alpha*first.slope_Nmm/1000,
      contact_and_spring_J:null}));
    rejects+=trials.filter(t=>!t.accepted).length;
    controls.push({index:i,angle_deg:p.theta_deg,operator:p.operator_identity,predecessor:p.source_predecessor,
      endpoint:p.endpoint,parent_seed:{x:seed.x_sha256,d:seed.d_sha256,G3_total_J:seed.total_potential_J,
        G3_shell_J:seed.shell_J,contact_J:seed.contact_J,finger_N:seed.finger_N,G5_total_J:t.actual_seed_J},
      chord:{proposal:t.proposal,older_directional_components_Nmm:t.older_shell_and_travel_work_Nmm,
        current_directional_components_Nmm:t.latest_shell_and_travel_work_Nmm,actual_G5_trials:t.trials},
      original_gradient_first:{trial_evaluations:g.trial_source_evaluations,accepted_steps:g.accepted_steps,
        final_J:g.final_potential_J,final_gradient_inf:g.final_gradient_inf},
      first_material_direction:{source:work.event.kind,linearization_x:first.linearization,slope_Nmm:first.slope_Nmm,trials},
      final:{G5_total_J:p.actual.total_potential_J,G5_shell_J:p.actual.shell_J,contact_J:p.actual.contact_J,
        projected_inf:p.actual.projected_inf},
      G5_wall_time:{gradient:gt[0][1]['g5t512/material_gradient'],tangent:gt[0][1]['g5t512/material_tangent']}});
  }
  return {schema:'q151-measured-ordinary-contact-search-v1',run_id:plan.run_id,case:plan.case,
    controls,recorded_rejections_on_first_material_direction:rejects,
    original_rejected_contact_components_available:false,measured_speedup:null,new_material_traversals:0};
}

if(process.argv[1] && pathToFileURL(resolve(process.argv[1])).href===import.meta.url) {
  const [, , registration,out]=process.argv, plan=JSON.parse(readFileSync(registration,'utf8')),raw={};
  for(const [k,m] of Object.entries(plan.sources)) {
    const p=resolve(base,m.path);
    raw[k]=existsSync(p)?readFileSync(p,'utf8'):execFileSync('git',['show',m.publication+':./'+m.path],
      {cwd:base,maxBuffer:100000,encoding:'utf8'});
  }
  writeFileSync(out,JSON.stringify(receive(plan,raw,digest),null,2)+'\n');
}
