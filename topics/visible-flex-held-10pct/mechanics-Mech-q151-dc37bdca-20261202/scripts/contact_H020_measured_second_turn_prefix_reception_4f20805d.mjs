import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
function registerCycle(run,summary,tables,origin){
 if(run.solver_step!=='failure'||summary.stage!=='partial time budget'||run.source_sha!==origin.source_sha||run.run_id!==origin.run)throw Error('Wrong accessed native prefix');
 const cases={};
 for(const [name,row] of Object.entries(summary.cases)){
  const tab=tables[name].trim().split(/\r?\n/);
  const header=tab.shift().split(',');
  const data=tab.map(line=>Object.fromEntries(line.split(',').map((v,i)=>[header[i],v])));
  if(!data.every((x,i)=>Number(x.index)===i+1&&x.field.startsWith(String(i+1).padStart(3,'0')+'-')))throw Error(name);
  const objects=Object.keys(run.outputs).filter(k=>k.startsWith('transitions/'+name+'/'));
  if(data.length!==row.computed_or_restored||objects.length!==data.length||!data.every(x=>run.outputs['transitions/'+name+'/'+x.field]?.sha256===x.field.slice(4,-4)))throw Error('Different state inventory');
  const dims=['theta_deg','amplitude_ratio','plus_force_N','minus_force_N','torque_Nm','potential_J','full_native_material_position_RMS_mm','exact_active_symmetric_difference'];
  function essential(x){return{index:Number(x.index),...Object.fromEntries(dims.map(k=>[k,Number(x[k])])),native_spectrum:x.native_spectrum,same_at_native_local_resolution:x.same_at_native_local_resolution==='True'}}
  cases[name]={actual_prefix:data.length,source_first_terminal_x_sha256:row.first_terminal_x_sha256,source_first_terminal_travel_sha256:row.first_terminal_travel_sha256,full_tables:row.table,table_sha256:row.table_sha256,actual_first:essential(data[0]),actual_latest:essential(data.at(-1)),all_stationary:data.every(x=>x.stationary==='True'),exact_join_indices:data.filter(x=>x.exact_state==='True').map(x=>Number(x.index)),nearby_candidate_indices:data.filter(x=>x.same_at_native_local_resolution==='True').map(x=>Number(x.index)),first_two_nearby:row.first_two_consecutive_nearby_indices,last_state:data.at(-1).field};
 }
 return{origin,cases,total_new_second_cycle_states:Object.values(cases).reduce((a,x)=>a+x.actual_prefix,0),scope:'Native first-cycle displacement and contact operator, continued from the measured returned state. Nearby fields and matching active sets are reported at the sampled controls. Each unfinished trajectory still has its own uncomputed end of the second cycle.'};
}

const [dir,registration,output]=process.argv.slice(2);
const q=JSON.parse(readFileSync(registration));
function read(file,want){const x=readFileSync(join(dir,file));if(createHash('sha256').update(x).digest('hex')!==want)throw Error(file);return x.toString('utf8');}
const run=JSON.parse(read('run.json',q.receipt_sha256));
const s=JSON.parse(read('output/native_second_cycle_summary.json',q.summary_sha256));
const tables=Object.fromEntries(Object.entries(s.cases).map(([n,p])=>[n,read('output/'+p.table,p.table_sha256)]));
writeFileSync(output,JSON.stringify(registerCycle(run,s,tables,q),null,2)+'\n');
