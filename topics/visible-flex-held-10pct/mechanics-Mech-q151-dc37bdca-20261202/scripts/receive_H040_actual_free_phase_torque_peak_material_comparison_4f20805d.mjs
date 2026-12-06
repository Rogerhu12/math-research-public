import {receive as receiveOriginal, csv} from './receive_actual_fine_phase_peak_material_comparisons_4f20805d.mjs';
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
export function receive(plan,read) {
  if(plan.cases.length!==1||plan.cases[0].body!=='H040'||plan.cases[0].degree!==160||plan.cases[0].index!==64||plan.cases[0].leg!=='out')throw new Error('Different original H040 control');
  const result=receiveOriginal(plan,read);
  result.scope='One actual torque-peak control from the accepted H040 2.5-degree free-amplitude history. Its original field meets the original source residual gate in the enlarged space; no physical correction was needed.';
  return result;
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const parameter=process.argv[2]||'parameters/H040_actual_free_phase_torque_peak_material_comparison_4f20805d.json';
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,parameter),'utf8'));
  const read=spec=>{
    if(!/^[0-9a-f]{40}$/.test(spec.ref)||spec.path.startsWith('/')||spec.path.split('/').includes('..'))throw new Error('Invalid original source');
    let raw;const local=path.join(root,spec.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===spec.bytes&&createHash('sha256').update(b).digest('hex')===spec.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',spec.ref+':./'+spec.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==spec.bytes||createHash('sha256').update(raw).digest('hex')!==spec.sha256)throw new Error('Different original source '+spec.path);
    return JSON.parse(raw);
  };
  const result=receive(plan,read);process.stdout.write(process.argv.includes('--csv')?csv(result):JSON.stringify(result,null,2)+'\n');
}
