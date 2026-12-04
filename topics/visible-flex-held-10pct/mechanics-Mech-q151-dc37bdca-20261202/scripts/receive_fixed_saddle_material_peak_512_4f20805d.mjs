#!/usr/bin/env node
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';

function receive(plan,mf,result,old){
  const point=old.points.saddle;
  if(Number(mf.run_id)!==plan.run_id||mf.case!==plan.case||mf.source_sha!==plan.revision||mf.solver_step!=='success'||
     mf.outputs['saddle_material_peaks.json'].sha256!==plan.result.sha256||result.field.x_sha256!==point.x_sha256||
     result.field.role!=='saddle'||result.material_blocks!==1110||result.original_full_domain_azimuths_reused!==256||
     result.new_full_domain_azimuths!==256||result.new_equilibria!==0||result.new_Hessians!==0||
     result.new_source_forces!==0||result.h_mm!==old.h_mm)throw Error('Different material field or source coverage');
  const fields={};
  for(const key of ['mid_abs','exterior_abs','interior_abs','surface_abs']){
    const k=result.measurements[key], original=point.measurements[key];
    const traces=k.traces;
    if(k.source_nodes.coarse!==original.composite256||traces.length!==4||
       new Set(traces.map(v=>[v.fine.side,v.fine.material_location].join('/'))).size!==4||
       k.source_nodes.fine!==Math.max(k.source_nodes.coarse,k.new_odd_location.value)||
       k.source_nodes_and_traces.coarse!==Math.max(k.source_nodes.coarse,...traces.map(v=>v.coarse.value))||
       k.source_nodes_and_traces.fine!==Math.max(k.source_nodes.fine,...traces.map(v=>v.fine.value)))throw Error('Peak and physical traces '+key);
    const change=k.source_nodes_and_traces;
    if(change.absolute_difference!==Math.abs(change.fine-change.coarse)||
       change.passes_2pct!==(change.relative_to_abs_fine<=.02))throw Error('Fine-reference comparison '+key);
    fields[key]={original_128_256_relative:original.relative_to_abs_256,source_nodes:k.source_nodes,
      source_nodes_and_two_equators_and_two_original_rings:change,new_odd_G5_location:k.new_odd_location};
  }
  return {source:plan,degree:old.degree,K:old.K,M:old.M,h_mm:old.h_mm,field:result.field,source_blocks:result.material_blocks,
    original_unresolved_metrics:result.original_unresolved_metrics,measured:fields,
    passed_azimuth_sampling_for_all_reported_peaks:Object.values(fields).every(v=>v.source_nodes.passes_2pct&&v.source_nodes_and_two_equators_and_two_original_rings.passes_2pct),
    new_equilibria:0,new_deformed_hessians:0,new_energy_integrals:0,displacement_space_verified:false};
}

const [base,input,output]=process.argv.slice(2);if(!base||!input||!output)throw Error('Usage: node receive.mjs PROJECT PLAN OUTPUT');
const p=JSON.parse(readFileSync(input));
function read(s){const b=readFileSync(resolve(base,s.path));if(b.length!==s.bytes||createHash('sha256').update(b).digest('hex')!==s.sha256)throw Error(s.path);return JSON.parse(b);}
writeFileSync(output,JSON.stringify(receive(p,read(p.manifest),read(p.result),read(p.physical_parent)),null,2)+'\n');
