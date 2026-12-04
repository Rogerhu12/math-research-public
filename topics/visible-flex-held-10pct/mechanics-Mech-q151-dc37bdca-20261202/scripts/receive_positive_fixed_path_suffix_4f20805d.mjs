#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, doc) {
  const range=Array.from({length:plan.last-plan.first+1},(_,i)=>plan.first+i);
  const names=plan.degrees.flatMap(d=>range.map(i=>plan.case_label+'-a'+d+'-i'+String(i).padStart(2,'0')));
  if(!doc.complete || doc.requested!==names.length || Object.keys(doc.states).length!==names.length ||
     new Set(names).size!==names.length || !names.every(n=>Object.hasOwn(doc.states,n))) throw Error('Incomplete path suffix');
  const rows=plan.degrees.map(degree=>{
    const states=range.map(i=>doc.states[plan.case_label+'-a'+degree+'-i'+String(i).padStart(2,'0')]);
    if(states.some(s=>!s.field?.member || !s.field.x_sha256 || !s.field.npz_sha256 || !s.result_sha256)) throw Error('Missing actual field');
    return {degree,source_states:states.length,indices:[plan.first,plan.last],
      qualified_chains:states.filter(s=>s.chain_source_qualified).length,
      G3_G5_energy_and_force_2pct:states.filter(s=>s.rule_2pct).length,
      G3_G5_midsurface_and_crossface_2pct:states.filter(s=>s.mid_and_both_2pct).length,
      G3_G5_outer_face_2pct:states.filter(s=>s.each_surface_2pct.quadrature_exterior_abs).length,
      G3_G5_inner_face_2pct:states.filter(s=>s.each_surface_2pct.quadrature_interior_abs).length,
      terminal:states.at(-1).field,terminal_result:states.at(-1).result,
      terminal_result_sha256:states.at(-1).result_sha256};
  });
  return {source:plan,contract:doc.contract,case_label:plan.case_label,total_new_controls:names.length,
    measured:rows,source_displacement_space_or_stability_assumed:doc.source_displacement_space_or_stability_assumed,
    closed_terminal_zero_connections_by_this_calculation:0,new_solutions_by_receiver:0};
}

const [project,planPath,output]=process.argv.slice(2);
if(!project || !planPath || !output)throw Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const plan=JSON.parse(readFileSync(planPath,'utf8'));
const b=readFileSync(resolve(project,plan.summary.path));
if(b.length!==plan.summary.bytes || createHash('sha256').update(b).digest('hex')!==plan.summary.sha256)
  throw Error('Different path summary');
writeFileSync(output,JSON.stringify(receive(plan,JSON.parse(b)),null,2)+'\n');
