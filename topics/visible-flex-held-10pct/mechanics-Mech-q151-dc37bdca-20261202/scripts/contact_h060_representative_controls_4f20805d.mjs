import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function summarize(free,sync,metadata,hash){
  const expected={free:'9399fcdbaf66199e4e0a665f1e628aa59df76b1163b891b6ba5b1eef647c8f20',
    sync:'db8bbf285de55e7e40041cd7dde871211a093b63c3cccb7731fb40c134c8d2ea',
    metadata:'1e997f1312772b08143bd3053d0fb5a5b4be2aec1feded77f8bd80490a2f60b3'};
  if(hash(free)!==expected.free||hash(sync)!==expected.sync||hash(metadata)!==expected.metadata)throw Error('Signed curve identity differs');
  const origin=JSON.parse(metadata),out={schema:'q151-h060-fixed-extremal-loaded-states-v1',source_sha256:expected,cases:{}};
  for(const [name,table] of Object.entries({free,sync})){
    const lines=table.trimEnd().split(/\r?\n/),keys=lines.shift().split(',');
    const rows=lines.map(line=>{
      const parts=line.split(',');
      if(parts.length!==keys.length)throw Error('Different completed CSV schema');
      return Object.fromEntries(keys.map((k,i)=>[k,parts[i]]));
    });
    if(rows.length!==145||rows.some((r,i)=>+r.source_or_control_index!==i||r.control!==(i<=72?'increasing':'decreasing')||
       Math.abs(+r.theta_deg-5*(i<=72?i:144-i))>1.e-8))throw Error('Different complete 5-degree cycle');
    const item=out.cases[name]={artifact:origin.artifacts[name],absolute_peaks:{},same_direction_half_turn:{}};
    for(const key of ['drive_torque_Nm','plus_outward_center_force_N','minus_outward_center_force_N','membrane_J','bending_J',
                      'contact_J','total_potential_J','surface_abs','projected_C_mm','projected_amplitude_ratio']){
      const r=rows.reduce((a,b)=>Math.abs(+a[key])>=Math.abs(+b[key])?a:b);
      item.absolute_peaks[key]={index:+r.source_or_control_index,theta_deg:+r.theta_deg,direction:r.control,
        value:+r[key],independent_original_pass:r.independent_2pct==='true',native_spectrum:r.native_spectrum,
        x_sha256:r.independent_x_sha256};
    }
    for(const dir of ['increasing','decreasing']){
      const sweep=rows.filter(r=>r.control===dir),pairs=[];
      for(const a of sweep){
        const b=sweep.find(r=>Math.abs(+r.theta_deg- +a.theta_deg-180)<1e-8);
        if(b)pairs.push([a,b]);
      }
      const dif=(k,j)=>pairs.map(([a,b])=>({indices:[+a.source_or_control_index,+b.source_or_control_index],
        theta_deg:[+a.theta_deg,+b.theta_deg],absolute:Math.abs(+a[k]- +b[j])})).sort((a,b)=>b.absolute-a.absolute)[0];
      item.same_direction_half_turn[dir]={pairs:pairs.length,torque_Nm:dif('drive_torque_Nm','drive_torque_Nm'),
        finger_plus_against_swapped_minus_N:dif('plus_outward_center_force_N','minus_outward_center_force_N'),
        finger_minus_against_swapped_plus_N:dif('minus_outward_center_force_N','plus_outward_center_force_N')};
    }
  }
  out.scope='Measured at the archived native fixed-gap 5-degree sampling. Matching scalar peaks or half-turn values are not a coefficient-field identity or a convergence certificate on a different model.';
  return out;
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'../results');
const curve=suffix=>readFileSync(join(base,'contact_fixed_free_sync_completed_4f20805d'+suffix),'utf8');
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const result=summarize(curve('_free_loaded.csv'),curve('_sync_loaded.csv'),curve('.json'),sha);
writeFileSync(process.argv[2]??join(base,'contact_h060_representative_controls_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
