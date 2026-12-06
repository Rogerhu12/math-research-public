export function receive(plan,read) {
  const get=k=>read(plan.sources[k]), run=get('manifest'), idx=get('index'), baseline=get('baseline');
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b), check=(ok,msg)=>{if(!ok)throw Error(msg);};
  const core=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  check(run.run_id===String(plan.reader.run_id) && run.source_sha===plan.reader.source_commit &&
        run.solver_step==='success' && run.source_recovery==='success' && same(idx.selected_priority,[3,4,0]) &&
        same(idx.original_bank,[0,2,3,4,5,24]) && same(idx.stationary_controls,[4,0]) &&
        same(idx.unresolved_requested_controls,[3]) && same(idx.previously_accepted_controls,[12,24]) &&
        idx.starting_fields.sha256===plan.sources.baseline.sha256 && baseline.angle_deg===90 && baseline.h_mm===.1 &&
        same(baseline.selected_controls,idx.original_bank),'Different original fixed-angle case or controls');
  for(const s of Object.values(plan.sources))if(s.member){
    const b=run.outputs[s.member];check(b && b.sha256===s.sha256 && b.bytes===s.bytes,'Different published member '+s.member);
  }
  const cases={},counts={source:0,space:0,total:0};
  for(const i of idx.selected_priority) {
    const v=get('state'+i),before=baseline.controls.find(r=>r.index===i),c=v.current,start=v.starting_state;
    check(v.contract===before.contract && v.original_x===before.original_coefficient_sha256 &&
          v.original_predecessor_x===before.predecessor_original_coefficient_sha256 &&
          ['x','g','energy_J','source','iteration'].every(k=>start[k]===before.saved_corrector[k]) &&
          start.member.sha256===before.saved_corrector.member.sha256 && start.progress.sha256===before.saved_corrector.progress.sha256 &&
          start.iteration===80 && same(c,idx.controls[i].current) && c.iteration>=80 && c.source==='G3' &&
          v.source_cursors.G3.completed===328 && v.source_cursors.G3.gradient_sha256===c.g &&
          idx.controls[i].sha256===plan.sources['state'+i].sha256,'Different original branch or saved correction');
    const rec={index:i,original_x:v.original_x,original_parent:v.original_predecessor_x,contract:v.contract,
      starting_state:start,current:c,source_cursors:v.source_cursors,stationary:v.qualified,original_source:v.actual_original_source};
    if(v.qualified) {
      const f=get('fine'+i),sv=v.response;
      check(f.degree===90 && f.h_mm===.1 && f.contract===v.contract && f.actual_field.x_sha256===c.x &&
            f.actual_field.g_sha256===c.g && f.actual_field.iteration===c.iteration && f.actual_field.sha256===c.member.sha256 &&
            f.physical_coefficients===3045 && f.measured_fixed_directions===3037 && f.source_stationarity &&
            f.original_2985_parent.x_sha256===v.original_x && f.original_2985_parent.i===i &&
            v.original_response.sha256===plan.sources['fine'+i].sha256, 'Different complete response');
      for(const [tag,total] of [['G3',328],['G5',556]]) {
        const ob=f.measured_sources[tag],cu=v.source_cursors[tag],ow=ob.current_force_provenance;
        check(ob.qualified && cu.x_sha256===c.x && cu.completed===total && cu.total===total &&
              cu.gradient_sha256===ow.gradient_sha256 && cu.sha256===ow.sha256 && cu.contract===ow.coverage.contract,
              'Different complete source');
      }
      for(const k of core) {
        const p=f.original_2985_to_3045.G5[k],s=f.between_two_integrations[k];
        check(p.second===f.measured_sources.G5[k] && s.first===f.measured_sources.G3[k] && s.second===f.measured_sources.G5[k] &&
              p.passes_2pct===(Math.abs(p.first-p.second)<=.02*Math.abs(p.second)) &&
              s.passes_2pct===(Math.abs(s.first-s.second)<=.02*Math.abs(s.second)) &&
              p.passes_2pct===sv.spatial_G5[k][2] && s.passes_2pct===sv.quadrature[k][2], 'Different control comparison');
        counts.total++;if(p.passes_2pct)counts.space++;if(s.passes_2pct)counts.source++;
      }
      Object.assign(rec,{fine_source:plan.sources['fine'+i],G5:sv.G5,iterations:c.iteration,quadrature:sv.quadrature,
                         spatial_G5:sv.spatial_G5,source_states:v.sources});
    } else {
      check(i===3 && c.iteration===82 && !v.original_response && v.source_cursors.G5.x_sha256===c.x &&
        v.source_cursors.G5.completed===445 && v.source_cursors.G5.total===556 &&
        v.source_cursors.G5.remaining===111 && idx.per_control_stops[i].includes(c.x), 'Different unfinished source');
      rec.stop=idx.per_control_stops[i];
    }
    cases[i]=rec;
  }
  return {h_mm:.1,degree:90,dimensions:[2985,3045],fine_fixed_C_S:3037,original_physical_archive:idx.physical_archive,
    reader:plan.reader,source_banks:idx.source_banks,contract:idx.contract,controls:cases,
    stationary_in_this_return:idx.stationary_controls,prior_midpoint:baseline.reused_midpoint,prior_zero_endpoint:baseline.measured_endpoint,
    other_original_controls:[2,5],engineering_quantities:core,passes:counts,new_equilibria:0,new_source_integrations:0};
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H010_fixed90_full_and_fourth_actual_fields_and_third_partial_source_4f20805d.json'),'utf8'));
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
