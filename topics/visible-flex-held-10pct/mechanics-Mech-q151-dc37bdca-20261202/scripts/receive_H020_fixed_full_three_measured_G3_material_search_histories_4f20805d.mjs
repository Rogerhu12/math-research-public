import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function measuredHistories(plan,read) {
  const check=(ok,message)=>{if(!ok)throw Error(message)};
  const actionKeys=['d_H_d_Nmm','roundoff_scale','step','remaining_linear_residual_l2_ratio','energy_slope_Nmm'];
  const cases=[];
  for(const input of plan.cases){
    const raw=read(input.history),final=read(input.stationary);
    check(raw.field.iteration===raw.history.length && final.degree===input.degree && final.h_mm===.2,'Different fixed full-amplitude control');
    const steps=raw.history.map((h,i)=>{
      check(h.iteration===i && h.rule===raw.source && h.search==='current_G3' && h.search_status==='short physical model ready','Unexpected search trace');
      const actions=h.real_actions.map(a=>{
        check(a.source_blocks===328 && actionKeys.every(k=>Number.isFinite(a[k])),'Different G3 directional action');
        return actionKeys.map(k=>a[k]);
      });
      check(actions.length===3,'Different number of measured directional actions');
      return [h.iteration,h.step,h.energy_J,h.slope_Nmm,actions];
    });
    const restored={contract:raw.contract,history:steps.map(([iteration,step,energy_J,slope_Nmm,actions])=>({
      iteration,rule:raw.source,step,energy_J,slope_Nmm,search:'current_G3',
      real_actions:actions.map(values=>Object.fromEntries([['source_blocks',328],...actionKeys.map((k,j)=>[k,values[j]])])),
      search_status:'short physical model ready'
    })),source:raw.source,field:raw.field};
    check(JSON.stringify(restored)===JSON.stringify(raw),'Different full measured iteration history');
    const field=final.actual_3045_field??final.actual_field;
    if(input.degree===30) {
      check(field.x_sha256===raw.field.x_sha256 && field.g_sha256===raw.field.g_sha256 && field.iteration===44 && final.counts.primary.source===6,'Different 30-degree equilibrium');
    }else{
      const previous=final.previous_accepted_iteration;
      check(previous.source_x===raw.field.x_sha256 && previous.source_g===raw.field.g_sha256 && previous.iteration===80 && field.iteration===81 && final.added_correction_steps===1 && final.passed_main.integration===6,'Different original 80th field or resumed equilibrium');
    }
    cases.push({degree:input.degree,control:0,contract:raw.contract,original_source:input.history,
      original_search_end:raw.field,stationary_field:field,stationary_response:input.stationary,
      original_search_end_is_the_stationary_field:input.degree===30,steps});
  }
  return {schema:'q151_H020_fixed_full_measured_directional_search_histories_v1',h_mm:.2,source:'G3',source_blocks_per_action:328,search:'current_G3',search_status:'short physical model ready',step_columns:['iteration','accepted_step','energy_J','slope_Nmm','directional_actions'],directional_action_columns:actionKeys,cases};
}

const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H020_fixed_full_three_measured_G3_material_search_histories_4f20805d.json'),'utf8'));
for(const commit of new Set(plan.cases.flatMap(s=>[s.history.ref,s.stationary.ref]))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=measuredHistories(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H020_fixed_full_three_measured_G3_material_search_histories_4f20805d.json'),JSON.stringify(result)+'\n');
