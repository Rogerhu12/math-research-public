export function receive(plan, read) {
  const get = key => read(plan.sources[key]);
  const ensure = (ok, message) => { if (!ok) throw Error(message); };
  const same = (v,w) => JSON.stringify(v) === JSON.stringify(w);
  const near = (v,w) => Math.abs(v-w) <= 1e-13*Math.max(Math.abs(v),Math.abs(w),1e-30);
  const run=get('run'), measured=get('measurement'), earlier=get('earlier'), original=get('baseline');
  ensure(run.run_id === String(plan.reader_archive.run_id) && run.source_sha===plan.reader_archive.source_commit &&
         run.solver_step==='success' && run.source_recovery==='success' &&
         run.outputs[plan.sources.measurement.member].sha256===plan.sources.measurement.sha256,
         'Different original reader or measured result');
  ensure(measured.status==='two_connected_M13_barriers_at_measured_positive_walls' &&
         measured.physical===5304 && measured.fixed_C_S===5296 && measured.target.original_h_mm===original.h_mm &&
         measured.target.target_h_mm===.0021146 && measured.original_middle===original.common_middle_G5 &&
         measured.original_pair[1]===plan.sources.baseline.sha256 && measured.retained_minimum_receipt[1]===plan.sources.earlier.sha256,
         'Different measured family or wall');
  const middle=measured.interior[0], h=measured.target.target_h_mm;
  ensure(middle.parent===original.common_middle_G5 && measured.source_recovery.first_saddle_G5_before===537 &&
         measured.source_recovery.first_saddle_G5_total===556 && measured.source_recovery.earlier_root===earlier.branches.minimum.root.G5_state &&
         same(measured.branches.minimum.root,earlier.branches.minimum.root) && middle.G5_state===measured.source_recovery.earlier_middle,
         'Different retained minimum or middle');
  const proof={};
  function checkedSection(name, parent, end, C, current) {
    const src=current ? measured : earlier, link=src.source_records[name];
    ensure(link.sha256===plan.sources[name].sha256 && link.member===plan.sources[name].member,
           'Different source record '+name);
    const row=get(name), pair={};
    for (const [tag,order,total] of [['G3',3,328],['G5',5,556]]) {
      const folder='points/'+name+'/'+tag+'/', state=row.latest_states[folder+'progress.json'];
      const cursor=row.source_cursors[folder+'states/blocks/full_section/index.json'];
      ensure(cursor.completed===total && cursor.total===total && state.h_mm===h && state.C_mm===C &&
             state.order===order && state.status==='solved' &&
             state.parent.state_sha256 === (order===3 ? parent : pair.G3.state) &&
             (order!==5 || state.checkpoint_sha256===end),'Different two-source parent or section '+name);
      pair[tag]={x:state.x_sha256,state:state.checkpoint_sha256,source:cursor.sha256,
                 blocks:cursor.completed,parent:state.parent.state_sha256,physical_contract:cursor.contract};
    }
    proof[name]=pair;
  }
  checkedSection('same_middle_M13_thinner',middle.parent,middle.G5_state,middle.C_mm,true);
  for (const role of ['minimum','saddle']) {
    const branch=measured.branches[role], root=branch.root;
    ensure(branch.common_middle===middle.G5_state && branch.status==='measured_connected_root','Different branch seed');
    const connected=new Set([middle.G5_state]);
    for (const [i,s] of branch.steps.entries()) {
      ensure(s.accepted && connected.has(s.parent),'Disconnected measured step');
      const name=role+'-M13-thinner-'+String(i+1).padStart(2,'0');
      checkedSection(name,s.parent,s.state,s.C_mm,role==='saddle');
      connected.add(s.state);
      if (s.state===root.G5_state) {
        for (const rule of ['G3','G5']) {
          const r=root.by_rule[rule], source=proof[name][rule];
          ensure(r.state_sha256===source.state && r.index===source.source && r.x_sha256===source.x &&
             r.fixed_section_positive && r.C_mm===root.C_mm && Math.sign(r.k_N_per_mm)===(role==='minimum'?1:-1),
             'Different physical root '+role);
        }
      }
    }
    ensure(connected.has(root.G5_state) && root.force_interval_N[0]<=0 && root.force_interval_N[1]>=0,
           'Different measured force interval');
  }
  const direct={};
  for (const tag of ['G3','G5']) {
    const values=measured.two_wall_comparison[tag], base=original.by_rule[tag].saddle_minus_well;
    const min=measured.branches.minimum.root.by_rule[tag].source_observables;
    const sad=measured.branches.saddle.root.by_rule[tag].source_observables;
    for (const [k,field] of [['energy_J','saddle_minus_well_J'],['membrane_J','delta_Um_J'],['bending_J','delta_Ub_J']]) {
      ensure(values.original[field]===base[k] && values.thinner[field]===sad[k]-min[k],'Different signed component '+tag+'/'+k);
    }
    const h0=original.h_mm, b0=original.whole_family_reference.whole_family_J;
    for (const v of [values.original,values.thinner]) {
      const bp=b0*(v.h_mm/h0)**3;
      ensure(near(v.original_family_bending_peak_J,bp) && near(v.R,v.saddle_minus_well_J/bp) &&
             near(v.dR_dlnh,-2*v.delta_Um_J/bp) && near(v.delta_Um_over_delta_Ub,v.delta_Um_J/v.delta_Ub_J),
             'Different normalized two-wall measurement');
    }
    ensure(near(values.measured_dR_over_dlnh,(values.thinner.R-values.original.R)/Math.log(h/h0)) &&
           near(values.change_in_delta_U_J,values.thinner.saddle_minus_well_J-values.original.saddle_minus_well_J),
           'Different finite thickness change');
    direct[tag]=values;
  }
  return {degree:90,physical_coefficients:5304,fixed_C_S_coordinates:5296,original_h_mm:original.h_mm,
    thinner_h_mm:h,reference:original.whole_family_reference,original_common_middle:original.common_middle_G5,
    thinner_common_middle:middle,measured_branches:measured.branches,measured_two_source_sections:proof,
    comparison:direct,ratios_G5:{thinner_to_original_barrier:direct.G5.thinner.saddle_minus_well_J/direct.G5.original.saddle_minus_well_J,
      thinner_to_original_R:direct.G5.thinner.R/direct.G5.original.R},thickness_predictor:measured.target,
    source_recovery:measured.source_recovery,baseline_receipt:measured.original_pair,
    retained_well_receipt:measured.retained_minimum_receipt,archive:measured.producer,reader:plan.reader_archive,
    scope:'The two positive thicknesses follow the measured well and saddle on the same M13 branch at 90 degrees.',
    new_source_integrations:0,new_equilibria:0};
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/a90_M13_two_positive_thicknesses_actual_connected_barriers_and_normalized_change_4f20805d.json'),'utf8'));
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
