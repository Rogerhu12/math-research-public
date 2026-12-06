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
    check(raw.field.iteration===raw.history.length && raw.field.iteration>0 && raw.source==='G3','Different fixed full-amplitude control');
    const steps=raw.history.map((h,i)=>{
      check(h.iteration===i && h.rule===raw.source && h.search==='current_G3' && typeof h.search_status==='string','Unexpected search trace');
      const actions=h.real_actions.map(a=>{
        check(a.source_blocks===328 && actionKeys.every(k=>Number.isFinite(a[k])),'Different G3 directional action');
        return actionKeys.map(k=>a[k]);
      });
      check(actions.length>0,'Missing measured directional actions');
      return [h.iteration,h.step,h.energy_J,h.slope_Nmm,h.search_status,actions];
    });
    const restored={contract:raw.contract,history:steps.map(([iteration,step,energy_J,slope_Nmm,status,actions])=>({
      iteration,rule:raw.source,step,energy_J,slope_Nmm,search:'current_G3',
      real_actions:actions.map(values=>Object.fromEntries([['source_blocks',328],...actionKeys.map((k,j)=>[k,values[j]])])),
      search_status:status
    })),source:raw.source,field:raw.field};
    check(JSON.stringify(restored)===JSON.stringify(raw),'Different full measured iteration history');
    if(input.body==='D150'){
      const accepted=final.measured[String(input.degree*100+input.control)];
      check(final.body===input.producer_body && accepted.stationary && accepted.iterations===raw.field.iteration && accepted.x===raw.field.x_sha256,'Different selected physical field');
    }else{
      check(final.degree===input.degree && final.full_3037_source_stationarity && final.contract===raw.contract && JSON.stringify(final.actual_field)===JSON.stringify(raw.field),'Different stationary material field');
    }
    cases.push({body:input.body,degree:input.degree,control:input.control,contract:raw.contract,history_source:input.history,stationary_response:input.stationary,last_field:raw.field,steps});
  }
  return {schema:'q151_stationary_material_controls_measured_G3_search_work_v1',source:'G3',source_blocks_per_action:328,search:'current_G3',step_columns:['iteration','accepted_step','energy_J','slope_Nmm','search_status','directional_actions'],directional_action_columns:actionKeys,cases};
}
const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_H040_three_stationary_material_control_searches_4f20805d.json'),'utf8'));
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
fs.writeFileSync(path.join(base,'results/source_receipts/H010_H040_three_stationary_material_control_searches_4f20805d.json'),JSON.stringify(result)+'\n');
