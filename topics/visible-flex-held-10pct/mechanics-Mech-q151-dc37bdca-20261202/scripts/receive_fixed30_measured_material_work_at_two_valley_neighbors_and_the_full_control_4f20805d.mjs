import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function sectionalWork(plan,read) {
  const require=(ok,msg)=>{if(!ok)throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const actionColumns=['d_H_d_Nmm','roundoff_scale','step','remaining_linear_residual_l2_ratio','energy_slope_Nmm'];
  function actualProgress(steps,source,field,contract){
    return {contract,history:steps.map(([iteration,step,energy_J,slope_Nmm,actions])=>({
      iteration,rule:'G3',step,energy_J,slope_Nmm,search:'current_G3',
      real_actions:actions.map(a=>Object.fromEntries([['source_blocks',328],...actionColumns.map((key,j)=>[key,a[j]])])),
      search_status:'short physical model ready'})),source,field};
  }
  const full=read(plan.full_amplitude),neighbors=read(plan.neighbors),early=read(plan.nineteenth_control);
  const points=plan.fine_histories.map(ref=>{
    const progress=read(ref),i=ref.control;
    const field=i===0?full.actual_3045_field:neighbors.controls.find(x=>x.i===i).fine.field;
    require(progress.source==='G3' && same(progress.field,field) && progress.history.length===field.iteration,'Different stationary material field');
    const steps=progress.history.map((x,n)=>{
      require(x.iteration===n,'Different accepted iteration');
      return [x.iteration,x.step,x.energy_J,x.slope_Nmm,x.real_actions.map(a=>actionColumns.map(k=>a[k]))];
    });
    require(same(progress,actualProgress(steps,progress.source,field,progress.contract)),'Different full directional work');
    if(i===0) {
      const before=full.accepted_continuation.first_record;
      require(before.iteration===19 && before.x_sha256===early.field.x_sha256 && before.g_sha256===early.field.g_sha256 && same(early,actualProgress(steps.slice(0,19),progress.source,early.field,progress.contract)),'Different independently saved 19th field');
    }
    return {control:i,contract:progress.contract,field,steps};
  });
  const H020=read(plan.H020_full_measured_table),old=read(plan.H020_earlier_full),point=H020.cases.find(c=>c.degree===30);
  require(point.original_search_end_is_the_stationary_field && same(H020.directional_action_columns,actionColumns) && same(old,actualProgress(point.steps,H020.source,point.original_search_end,point.contract)),'Different original 44-step 0.2 mm full-amplitude field');
  return {schema:'q151_30_degree_measured_material_directional_work_v1',body:plan.body,h_mm:.1,degree:30,physical_coefficients:3045,fixed_directions:3037,
    source:'G3',search:'current_G3',search_status:'short physical model ready',source_blocks_per_action:328,
    step_columns:['iteration','accepted_step','energy_J','slope_Nmm','directional_actions'],directional_action_columns:actionColumns,
    full_amplitude_original_19th_field:early.field,measured_response_tables:[plan.full_amplitude,plan.neighbors],points,
    matching_H020_earlier_full:{original:plan.H020_earlier_full,measured_table:plan.H020_full_measured_table,control:0,degree:30,steps:point.steps.length,field:point.original_search_end}};
}

const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/fixed30_measured_material_work_at_two_valley_neighbors_and_the_full_control_4f20805d.json'),'utf8'));
for(const commit of new Set([...plan.fine_histories,plan.nineteenth_control,plan.full_amplitude,plan.neighbors,plan.H020_earlier_full,plan.H020_full_measured_table].map(s=>s.ref))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=sectionalWork(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/fixed30_measured_material_work_at_two_valley_neighbors_and_the_full_control_4f20805d.json'),JSON.stringify(result)+'\n');
