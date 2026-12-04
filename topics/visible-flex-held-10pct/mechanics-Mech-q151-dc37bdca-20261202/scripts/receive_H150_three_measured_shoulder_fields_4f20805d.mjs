import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,summary,source,metric,points) {
  const must=(ok,msg)=>{if(!ok)throw Error(msg)};
  must(summary.all_requested_returned && summary.original_source_count===3 && source.contract===summary.contract,'Missing original three fields');
  const H=metric.extended;
  must(H.old_dimension===3711 && H.new_columns===264 && H.source_blocks===328 && H.natural_reference_only,'Different radial space');
  const rows=[];
  const failed=items=>Object.keys(items).filter(k=>!items[k].pass_2pct);
  for(const [name,v] of Object.entries(summary.final)) {
    const d=points[name],o=d.source_G5_256;
    must(d.case===name && d.actual_field.x_sha256===v.field.x_sha256 && d.actual_field.npz_sha256===v.field.npz_sha256 &&
      ['G3','G5_128','G5_256'].every(k=>d.complete_and_retained_stationarity[k]===true) && v.source_stationarity &&
      d.deformed_stability_assessed===false,'Different actual field or scope');
    const measured={...d.G5_256_peaks_including_material_traces};
    for(const k of ['membrane_J','bending_J','total_J','C_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','B_registered_rms_mm'])measured[k]=o[k];
    rows.push({case:name,h_mm:d.h_mm,control:d.control,field:v.field,parent:d.parent,field_contract:d.contract,
      source_result:v.result,source_result_sha256:v.sha256,source_stationarity:d.complete_and_retained_stationarity,
      full_and_retained_inf_G5_256:[o.projected_inf,o.retained_wide_projected_inf],actual_G5_256:measured,
      same_source_space_comparison:d.wide_vs_inserted_same_G5_256,space_failures:failed(d.wide_vs_inserted_same_G5_256),
      source_G3_G5_failures:failed(d.G3_vs_G5_same_128),source_128_256_failures:failed(d.G5_128_vs_256)});
  }
  return {source:p,contract:summary.contract,dimensions:[3711,3975],natural_component_sha256:H.component_sha256,
    complete_natural_action_relative:H.complete_action_relative,rows,
    scope:'Three constrained 48-ring F15/M5 radial comparisons. Peaks include both equator traces and the original material rings. Near-zero torque and amplitude entries retain both absolute and relative changes. No deformed stability calculation.'};
}
const [base,plan,dest]=process.argv.slice(2);
if(!dest)throw Error('Provide the project directory, plan JSON and output JSON.');
const p=JSON.parse(readFileSync(plan));
function signed(file,hash){const b=readFileSync(resolve(base,p.output,file));if(createHash('sha256').update(b).digest('hex')!==hash)throw Error('Changed signed '+file);return JSON.parse(b)}
const summary=signed('summary.json',p.summary_sha256),metrics=signed('physical_metric.json',p.metric_sha256),source=signed('source.json',p.source_sha256);
const points=Object.fromEntries(Object.entries(summary.final).map(([n,v])=>[n,signed(v.result,v.sha256)]));
writeFileSync(dest,JSON.stringify(receive(p,summary,source,metrics,points),null,2)+'\n');
