export function receive(plan,read) {
  const get = key => read(plan.sources[key]), run=get('run');
  const same = (x,y) => JSON.stringify(x) === JSON.stringify(y);
  const check = (ok,why) => { if (!ok) throw Error(why); };
  check(run.run_id===String(plan.reader.run_id) && run.source_sha===plan.reader.source_commit &&
        run.source_recovery==='success' && run.solver_step==='success','Different actual read-only run');
  const keys=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const cases={}, source=[], space=[];
  for (const i of [4,11]) {
    const sk='i'+i,v=get(sk),f=get('fine'+i);
    check(plan.sources[sk].sha256===run.outputs[plan.sources[sk].member].sha256 && v.accepted_fine.sha256===plan.sources['fine'+i].sha256 &&
      v.index===i && v.h_mm===.2 && v.degree===30 && v.stationary && v.summary.stationary &&
      v.identity.fixed_C_S===3001 &&
      same(v.identity.dimensions,[2985,3009,3045]) && v.identity.h_mm===.2 && v.identity.degree===30 &&
      same(v.current,v.summary.actual_field) && same(v.current,v.response_field) && v.current.sha256===v.field_member.sha256 &&
      same(f.actual_field,v.fine_field) && f.source_stationarity && f.physical_coefficients===3045 &&
      f.measured_fixed_directions===3037 && f.original_2985_parent.i===i && v.target_C_mm===f.target_C_mm &&
      f.actual_field.iteration===(i===4?22:13), 'Different actual pair of material fields');
    const readback={};
    for (const [tag,count] of [['G3',328],['G5',556]]) {
      const obs=v.measured_sources[tag],current=v.source_cursors[tag],old=v.original_sources[tag],origin=old.measured_original_source;
      check(current.available && current.done===count && current.total===count && obs.qualified &&
        obs.current_force_provenance.gradient_sha256===current.gradient_sha256 &&
        obs.current_force_provenance.coverage.contract===current.contract &&
        old.original_published_field===v.original_x && origin.original_field===v.original_x && origin.completed_blocks===count &&
        origin.gradient_3045_sha256 && f.measured_sources[tag].qualified,
        'Different actual intermediate source');
      for (const k of keys) {
        const p=v.actual_3009_to_actual_3045[tag][k],z=v.G3_to_G5[k];
        check(p.first===obs[k] && p.second===f.measured_sources[tag][k] &&
              p.abs_difference===Math.abs(p.first-p.second) && p.passes_2pct===(p.abs_difference<=.02*Math.abs(p.second)) &&
              z.first===v.measured_sources.G3[k] && z.second===v.measured_sources.G5[k] &&
              z.passes_2pct===(Math.abs(z.first-z.second)<=.02*Math.abs(z.second)), 'Different engineering comparison');
        if(tag==='G5'){space.push(p.passes_2pct);source.push(z.passes_2pct);}
      }
      readback[tag]={stationary_force_inf:obs.projected_inf,measured_source:current,original_source:origin,
                     original_3009_gradient:old.retained_3009_gradient_sha256};
    }
    cases[i]={control:i,target_C_mm:v.target_C_mm,physical_archive:v.archive,intermediate:v.current,fine:v.fine_field,
              original_x:v.original_x,natural_H0:v.identity.natural_H0,source_readback:readback,
              source_comparison:v.G3_to_G5,original_2985_to_3009:v.original_2985_to_3009,
              adjacent_3009_to_3045:v.actual_3009_to_actual_3045,accepted_G5:f.measured_sources.G5};
  }
  return {h_mm:.2,degree:30,fixed_C_S:3001,dimensions:[2985,3009,3045],controls:cases,
          engineering_quantities:keys,material_integration_passes:[source.filter(Boolean).length,source.length],
          adjacent_displacement_space_passes:[space.filter(Boolean).length,space.length],reader:plan.reader,
          new_equilibria:0,new_source_integrations:0};
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H020_fixed30_fourth_and_eleventh_controls_at_three_measured_material_levels_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return s.path.endsWith('.csv')?raw.toString('utf8'):JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
