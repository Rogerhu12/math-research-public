import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receiveHistories(plan,read){
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const common=['iteration','U_J','full_inf','retained_L1_inf'],searchCols=['accepted_direction','accepted_step'];
  const layouts=[[...common,...searchCols],[...common,'physical_HVP_count',...searchCols],common];
  const actions=['source_blocks','d_H_d_Nmm','roundoff_scale','step','remaining_linear_residual_l2_ratio','energy_slope_Nmm'];
  const reconstruct=(columns,values)=>Object.fromEntries(columns.map((c,i)=>[c,values[i]]));
  const prior=read(plan.measured[0]),complete=read(plan.measured[1]),fine=read(plan.measured[2]);
  const rows=plan.progress.map(ref=>{
    const d=read(ref),q=ref.i===11?complete.field:prior.controls[String(ref.i)].field;
    check(same(q,d.field) && d.status==='G3_assessed' && d.G3_valid && d.history.length===d.field.iteration+1,'Different original material correction');
    if(ref.i===0)check(same(fine.original_3009_field,d.field),'Different full-amplitude starting field');
    if(ref.i===11)check(same(read(plan.duplicate_progress),d) && complete.new_G5_blocks===20,'Different saved 98th field');
    const history=d.history.map(h=>{
      const layout=layouts.findIndex(keys=>same(Object.keys(h),keys));
      check(layout>=0,'Unknown material history columns');
      return [layout,...layouts[layout].map(k=>h[k])];
    });
    const measured=d.last_physical_search.actions.map(a=>{
      check(same(Object.keys(a),actions),'Unexpected directional action');
      return actions.map(k=>a[k]);
    });
    const details={...d};delete details.history;delete details.last_physical_search;
    const search={...d.last_physical_search}; delete search.actions;
    const rebuilt={...d,history:history.map(([l,...v])=>reconstruct(layouts[l],v)),
      last_physical_search:{...d.last_physical_search,actions:measured.map(v=>reconstruct(actions,v))}};
    check(same(rebuilt,d),'Different measured fields or directional work');
    return {control:ref.i,material_field_and_source:details,history,most_recent_search:search,most_recent_search_actions:measured};
  });
  return {schema:'q151_H060_fixed30_accepted_material_search_rows_v1',h_mm:.6,degree:30,
    history_layouts:layouts,directional_action_columns:actions,stationary_response_tables:plan.measured,rows};
}

const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H060_fixed30_three_measured_material_correction_histories_and_directional_work_4f20805d.json'),'utf8'));
for(const commit of new Set([...plan.progress,...plan.measured,plan.duplicate_progress].map(s=>s.ref))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=receiveHistories(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H060_fixed30_three_measured_material_correction_histories_and_directional_work_4f20805d.json'),JSON.stringify(result)+'\n');
