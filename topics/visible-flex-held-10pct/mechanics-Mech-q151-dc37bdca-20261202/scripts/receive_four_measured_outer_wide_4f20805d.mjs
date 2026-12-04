import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
const [base,planPath,out]=process.argv.slice(2);
const check=(ok,reason)=>{if(!ok)throw new Error(reason);};
const source=(name,hash)=>{const bytes=readFileSync(name);if(hash)check(createHash('sha256').update(bytes).digest('hex')===hash,'Changed '+name);return JSON.parse(bytes);};
const p=source(planPath);
const folder=join(base,'results','runs',String(p.run_id),'extension-1-'+p.case);
const m=source(join(folder,'run.json'),p.manifest_sha256);
check(Number(m.run_id)===p.run_id && m.source_sha===p.producer && m.case===p.case && m.solver_step==='success','Different original step');
const summary=source(join(folder,'output','summary.json'),p.summary_sha256);
check(summary.all_requested_returned && summary.original_source_count===4 && m.outputs['summary.json'].sha256===p.summary_sha256,'Incomplete returned set');
const report={source:p,retained:3447,larger:3711,new_equilibrium_solves:0,result:{}};
for(const [name,s] of Object.entries(summary.final)){
  const d=source(join(folder,'output',s.result),s.sha256);
  const npz=m.outputs[s.field.member];
  check(m.outputs[s.result].sha256===s.sha256 && d.case===name && d.actual_field.x_sha256===s.field.x_sha256 &&
    npz.sha256===s.field.npz_sha256 && npz.npy_raw_payload_sha256['x.npy']===s.field.x_sha256 &&
    d.original_active_constraints_preserved && !d.deformed_stability_assessed && summary.G3_states[name].source_G3_qualified,'Changed physical result or field');
  const comparisons={};
  for(const key of ['G3_vs_G5_same_128','G5_128_vs_256','L3_vs_wide_same_G5_256']){
    comparisons[key]={};
    for(const [metric,obs] of Object.entries(d[key])){
      if(!obs || !Object.hasOwn(obs,'fine'))continue;
      if(typeof obs.fine==='number' && obs.fine!==0)check(Math.abs(Math.abs(obs.coarse-obs.fine)/Math.abs(obs.fine)-obs.fine_relative)<1e-10,'Changed finite-denominator comparison');
      comparisons[key][metric]=[obs.coarse,obs.fine,obs.fine_relative,obs.pass_2pct];
    }
  }
  report.result[name]={h_mm:d.h_mm,control:d.control,accepted_source_field:s.field,accepted_source_result:s.sha256,
    parent_result:d.parent_point_sha256,source_stationarity:d.complete_and_retained_stationarity,
    g256_inf:d.source_G5_256.projected_inf,space_change_G5_256:comparisons.L3_vs_wide_same_G5_256,
    source_comparisons:{G3_G5:comparisons.G3_vs_G5_same_128,G5_128_256:comparisons.G5_128_vs_256},
    deformed_stability_assessed:false};
}
report.metric_tuple=['coarse','fine','relative_to_abs_fine','passes_2pct'];
report.scope='Original 48-ring M5/F15 fixed-amplitude or fixed-phase sections. Printed near-zero reactions retain their absolute values.';
writeFileSync(out, JSON.stringify(report,null,2)+'\n');
