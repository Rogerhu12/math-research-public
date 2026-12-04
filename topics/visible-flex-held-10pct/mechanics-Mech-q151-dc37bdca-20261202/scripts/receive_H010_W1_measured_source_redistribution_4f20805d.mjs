import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

function reduce(spec, run, doc) {
  function requireEvidence(value,msg) { if (!value) throw new Error(msg); }
  requireEvidence(run.source_sha===spec.source && run.solver_step==='success' &&
    run.outputs['measured_meridian_pairs.json'].sha256===spec.report_sha256 &&
    run.outputs[doc.material_panels.arrays].sha256===spec.source_npz_sha256 &&
    doc.material_panels.arrays_sha256===spec.source_npz_sha256 && doc.material_panels.total_source_blocks===2220 && doc.actual_source_rules.length===2 &&
    doc.actual_source_rules.every(r=>r.nt===256 && r.order===5) && doc.actual_source_rules[1].angular_offset_radian===Math.PI/256 &&
    doc.source_archive.producer===spec.verified_W1_state_source.producer && doc.source_archive.manifest_sha256===spec.verified_W1_state_source.manifest_sha256 &&
    run.outputs['W1_native_material_capture/ritzgrid6_48_128_0.05000_2.npz'].sha256===spec.material_grid_sha256 &&
    doc.new_equilibria===0 && doc.new_natural_or_deformed_matrices===0,'Different material survey');
  requireEvidence(Object.keys(doc.cases).length===spec.labels.length,'Changed field roster');
  const cases={};
  const traceNames={middle:'mid',exterior:'exterior',interior:'interior',both_faces:'surface'};
  const relative=(a,b)=>Math.abs(a-b)/Math.abs(b);
  for (const key of spec.labels) {
    const c=doc.cases[key];
    requireEvidence(c.states.join('/')===spec.physical_state_pairs[key].join('/') && c.spaces.join('/')==='K57/W1' &&
      c.control.degree===spec.controls.degree && c.control.target_mm===null && c.exact_shoulder_traces.length===8,'Changed field or material traces');
    const levels={};
    for (const level of c.spaces) {
      const source=c.signed_readback[level].combined;
      const probes=c.exact_shoulder_traces.filter(t=>t.level===level);
      requireEvidence(probes.length===4 && new Set(probes.map(t=>t.side+'/'+t.q)).size===4,'Incomplete two-sided traces');
      const peaks={};
      for (const [metric,trace] of Object.entries(traceNames)) {
        const p=c.peaks[level][metric];
        const candidates=[{value:p.value,q:p.q,side:p.side,azimuth_deg:p.azimuth_deg,where:p.chart+' G5/512'},
          ...probes.map(t=>({value:t.peaks[trace].value,q:t.q,side:t.side,azimuth_deg:t.peaks[trace].azimuth_deg,where:t.trace}))];
        peaks[metric]=candidates.reduce((a,b)=>b.value>a.value?b:a);
      }
      levels[level]={membrane_J:source.signed[0],bending_J:source.signed[1],peaks,
        largest_original_energy_replay_error_J:Math.max(...c.signed_readback[level].even.absolute_difference.slice(0,2),
            ...source.absolute_difference.slice(0,2)),
        largest_original_strain_replay_error:Math.max(...c.signed_readback[level].even.absolute_difference.slice(2),
            ...source.absolute_difference.slice(2))};
    }
    const coarse=levels.K57, fine=levels.W1;
    const gap={total:relative(coarse.membrane_J+coarse.bending_J,fine.membrane_J+fine.bending_J),membrane:relative(coarse.membrane_J,fine.membrane_J),bending:relative(coarse.bending_J,fine.bending_J)};
    for (const metric of Object.keys(traceNames)) gap[metric]=relative(coarse.peaks[metric].value,fine.peaks[metric].value);
    const distribution={};
    for (const label of ['membrane','bending']) {
      const e=c.energy_redistribution[label];const sh=e.chart.shoulder, cap=e.chart.cap;
      distribution[label]={absolute_change_J:e.absolute_change_J,net_change_J:sh.net_change_J+cap.net_change_J,
        shoulder_fraction:sh.absolute_change_J/e.absolute_change_J,shoulder_q10_q50_q80_q90_q95:[0.1,0.5,0.8,0.9,0.95].map(q=>sh.q_fractions_of_own_absolute_change[q]),
        largest_panels:e.largest_material_panels.slice(0,4)};
    }
    cases[key]={h_mm:c.h_mm,fields:c.states,levels,relative_gaps:gap,
      sampled_quantities_above_two_percent:Object.keys(gap).filter(k=>gap[k]>.02),
      redistribution:distribution,maximum_local_change_cross_face:c.peaks.absolute_pointwise_change.both_faces};
  }
  return {provenance:spec,source_blocks:doc.material_panels.total_source_blocks,
    physical_field_reuse:true,new_equilibria:0,new_stability_tests:0,
    scope:'H150, 0.1 mm, 5 degrees with free positive amplitude on the registered F1.875 carrier. Original 48-ring control, K57 and its W1 nested free-meridian enrichment. Signed state comparison on G5/512 with both equator traces and material-ring traces.',
    cases};
}
const [base, registration, destination]=process.argv.slice(2);
if (!base || !registration || !destination) throw new Error('Usage: node reducer.mjs <project-root> <registration> <output>');
const spec=JSON.parse(readFileSync(resolve(base,registration),'utf8'));
function read(name,bytes,sha) {
  const raw=readFileSync(resolve(base,spec.base,name));
  if (raw.length!==bytes || createHash('sha256').update(raw).digest('hex')!==sha) throw new Error('Changed published source '+name);
  return JSON.parse(raw.toString('utf8'));
}
const report=reduce(spec,read('run.json',spec.run_bytes,spec.run_sha256),read('output/measured_meridian_pairs.json',spec.report_bytes,spec.report_sha256));
writeFileSync(destination,JSON.stringify(report,null,2)+'\n');
