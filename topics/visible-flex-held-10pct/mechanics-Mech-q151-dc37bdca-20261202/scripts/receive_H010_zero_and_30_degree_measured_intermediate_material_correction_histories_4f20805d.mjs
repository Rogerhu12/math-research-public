import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function table(plan,read) {
  const require=(ok,message)=>{if(!ok)throw Error(message)};
  const ao=['d_H_d_Nmm','roundoff_scale','step','remaining_linear_residual_l2_ratio','energy_slope_Nmm'];
  const hk=['iteration','rule','step','energy_J','slope_Nmm','search','real_actions','search_status'];
  const groups=plan.formals.map(read),rows=[];
  for(const v of plan.histories){
    const d=read(v),a=groups.find(o=>o.degree===v.degree),point=a.controls.find(x=>(x.control??x.i)===v.control);
    const mid=point.actual_3009??point.intermediate,fine=point.actual_3045??point.fine;
    require(point.contract===d.contract && mid.physical_coefficients===3009 && mid.fixed_directions===3001 && d.source==='G3' && JSON.stringify(mid.field)===JSON.stringify(d.field),'Different intermediate equilibrium');
    const steps=d.history.map((x,i)=>{
      require(x.iteration===i && x.rule==='G3' && x.search==='current_G3' && x.search_status==='short physical model ready' && Object.keys(x).join()===hk.join(),'Different correction method');
      return [x.iteration,x.step,x.energy_J,x.slope_Nmm,x.real_actions.map(action=>{
        require(action.source_blocks===328 && Object.keys(action).join()===['source_blocks',...ao].join(),'Different material action');
        return ao.map(k=>action[k]);
      })];
    });
    const replay={contract:d.contract,history:steps.map(([iteration,step,energy_J,slope_Nmm,actions])=>({
      iteration,rule:'G3',step,energy_J,slope_Nmm,search:'current_G3',
      real_actions:actions.map(action=>Object.fromEntries([['source_blocks',328],...ao.map((k,j)=>[k,action[j]])])),
      search_status:'short physical model ready'})),source:'G3',field:mid.field};
    require(steps.length===d.field.iteration && JSON.stringify(replay)===JSON.stringify(d),'Full recorded intermediate corrections differ');
    rows.push({degree:v.degree,control:v.control,target_C_mm:point.target_C_mm,contract:d.contract,intermediate_field:mid.field,fine_field:fine.field,original_progress_sha256:v.sha256,steps});
  }
  return {schema:'q151_H010_fixed_intermediate_corrections_at_12_measured_controls_v1',h_mm:.1,physical_coefficients:3009,fixed_directions:3001,source:'G3',source_blocks_per_action:328,search:'current_G3',search_status:'short physical model ready',step_columns:['iteration','accepted_step','energy_J','slope_Nmm','directional_actions'],directional_action_columns:ao,measured_response_tables:plan.formals,rows};
}

const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_zero_and_30_degree_measured_intermediate_material_correction_histories_4f20805d.json'),'utf8'));
for(const commit of new Set([...plan.histories,...plan.formals].map(s=>s.ref))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=table(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H010_zero_and_30_degree_measured_intermediate_material_correction_histories_4f20805d.json'),JSON.stringify(result)+'\n');
