#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, read) {
  const signed = key => JSON.parse(read(plan.files[key]));
  const run=signed('run'), request=signed('request'), summary=signed('stages');
  if (run.case!==plan.case || String(run.run_id)!==String(plan.run_id) || run.source_sha!==plan.source_commit ||
      run.solver_step!=='success' || run.source_recovery!=='success' || !run.job.args.includes(plan.files.request.sha256) ||
      summary.request_sha256!==plan.files.request.sha256 || summary.new_equilibria!==0) throw Error('Different source job or request');
  const observations={};
  for (const spec of request.groups) {
    const label=spec.label, meta=summary.stages[label], doc=signed(label);
    const expected=spec.measured_failing_fields;
    if (meta.status!=='complete' || meta.request_sha256!==plan.files.request.sha256 ||
        run.outputs[label+'/membrane_peak.json'].sha256!==plan.files[label].sha256 ||
        meta.result_sha256!==plan.files[label].sha256 || !doc.complete || doc.physical_blocks!==1110 ||
        doc.old_full_domain_samples_reused!==256 || doc.new_azimuths!==256 || doc.new_energies ||
        doc.new_Hessians || doc.new_equilibria || Object.keys(expected).length!==Object.keys(doc.points).length ||
        Object.keys(doc.points).length!==meta.field_count) throw Error('Incomplete angular coverage '+label);
    let passed=0;
    const points={};
    for (const [name,x] of Object.entries(expected)) {
      const v=doc.points[name], traces=v.source_traces, e=v.G5_plus_exact_traces, grid=v.source_G5_sampled_peak;
      if (v.field.x_sha256!==x || v.actual_128_256_relative<=.02 || traces.length!==4 ||
          new Set(traces.map(t=>t.fine.side+':'+t.fine.material_location)).size!==4 ||
          Math.max(grid.fine,...traces.map(t=>t.fine.value))!==e.fine ||
          Math.max(grid.coarse,...traces.map(t=>t.old.value))!==e.coarse) throw Error('Different physical material field '+name);
      const gap=Math.abs(e.fine-e.coarse), rel=gap/Math.abs(e.fine);
      if (!(e.fine>0 && e.fine>=e.coarse && gap===e.absolute_difference &&
            Math.abs(rel-e.relative_to_abs_fine)<1e-14 && e.passes_2pct===(rel<=.02))) throw Error(name);
      passed+=Number(e.passes_2pct);
      points[name]={h_mm:v.h_mm,x_sha256:x,original_128_to_256_relative:v.actual_128_256_relative,
        peak_at_256_with_traces:e.coarse,peak_at_512_with_traces:e.fine,relative_to_512:rel,
        passes_sampling_2pct:e.passes_2pct};
    }
    if(passed!==meta.passed_sampling_2pct)throw Error('Returned pass count '+label);
    observations[label]={points,passed,samples_256_reused:true,new_odd_azimuths:256,new_material_blocks:1110};
  }
  return {run_id:plan.run_id,job_id:plan.job_id,artifact:plan.artifact,source_commit:plan.source_commit,
    inputs:plan.files,observations,new_equilibria:0,new_hessians:0,new_total_energy_integrals:0,
    scope:'Azimuth sampling of the absolute midsurface strain peak on each recorded physical field, including both equatorial and original ring traces.'};
}

const [project,planPath,output]=process.argv.slice(2);
if(!project || !planPath || !output)throw Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const plan=JSON.parse(readFileSync(planPath,'utf8'));
const result=receive(plan,spec=>{
  const raw=readFileSync(resolve(project,spec.path));
  if(raw.length!==spec.bytes || createHash('sha256').update(raw).digest('hex')!==spec.sha256) throw Error('Source '+spec.path);
  return raw.toString('utf8');
});
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
