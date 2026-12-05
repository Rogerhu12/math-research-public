import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

function summary(reg, read) {
  const output={run:reg.run,fixtures:{}};
  for(const [fixture,source] of Object.entries(reg.sources)){
    const run=read(source.receipt_path,source.receipt_sha256);
    if(run.run_id!==reg.run||run.case!==source.case)throw Error('Different numerical run');
    const root=source.receipt_path.slice(0,-'run.json'.length)+'output/';
    const rows=[];
    for(const input of source.nodes){
      const member=key=>{
        const name=input[key][0], hash=input[key][1], bytes=input[key][2], r=run.outputs[name];
        if(r.sha256!==hash||r.bytes!==bytes)throw Error(name);
        return read(root+name,hash,bytes);
      };
      const d=member('detail'),timing=member('timing');
      if(d.index!==source.prior_count+rows.length||timing.index!==d.index||
         !d.stationary_on_fine_rule||!d.sampled_stationary_chain_from_declared_anchor||
         timing.accepted_x!==d.actual.x_sha256||timing.accepted_d!==d.actual.d_sha256||
         d.selected_seed!=='source_predecessor')throw Error('Different held field');
      const c=d.candidates[d.selected_seed],t=c.trace;
      const times=kind=>t.optimizations.filter(v=>v.kind===kind).map(v=>v.elapsed_s);
      const H=times('fresh_material_tangent'), directions=times('fine_direction');
      const sum=values=>values.reduce((s,n)=>s+n,0);
      if(!H.length||!directions.length||[...H,...directions].some(v=>!Number.isFinite(v)||v<0))
        throw Error('Missing recorded iteration times');
      rows.push({index:d.index,theta_deg:d.theta_deg,G5_material_H_s:H,G5_material_H_total_s:sum(H),
        current_direction_calls:directions.length,current_direction_time_excluding_G5_H_s:sum(directions)-sum(H),
        lower_rule_search_origin:t.low_rule_material_search.event.kind,
        lower_rule_material_setup_or_lookup_s:t.low_rule_material_search.event.elapsed_s,
        gradient_search_trials:c.gradient_first.trial_source_evaluations,
        accepted_gradient_search_updates:c.gradient_first.accepted_steps,
        chronological_solve_s:timing.chronological_solve_seconds_this_attempt,independent_readback_s:timing.readback_seconds});
    }
    if(rows.length+source.prior_count!==source.accepted_count)throw Error('Incomplete newly accepted nodes');
    const total=key=>rows.reduce((s,r)=>s+r[key],0);
    output.fixtures[fixture]={rows,G5_material_H_calls:rows.reduce((s,r)=>s+r.G5_material_H_s.length,0),
       G5_material_H_total_s:total('G5_material_H_total_s'),chronological_solve_s:total('chronological_solve_s'),
       independent_readback_s:total('independent_readback_s'),
       material_H_fraction_of_chronological_solve:total('G5_material_H_total_s')/total('chronological_solve_s')};
  }
  output.scope='The original Newton iteration time includes any material tangent constructed in that iteration. Subtracting its measured tangent time leaves contact assembly, step selection and actual G5 trial evaluations together. The separate readback time covers each node’s registered independent measurements.';
  return output;
}

const [base,registration,destination]=process.argv.slice(2);
function read(path,hash,size){
  const bytes=readFileSync(join(base,path));
  if(createHash('sha256').update(bytes).digest('hex')!==hash||(size!==undefined&&bytes.length!==size))throw Error(path);
  return JSON.parse(bytes);
}
writeFileSync(destination,JSON.stringify(summary(JSON.parse(readFileSync(registration)),read),null,2)+'\n');
