#!/usr/bin/env node
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
function summarize(a) {
  if(a.stage!=='complete'||a.physical_points_solved!==24||a.states.length!==24||a.adjacent_step_pairs.length!==8) throw Error('Incomplete angle path');
  const worst={};let paired=0;
  for(const p of a.adjacent_step_pairs) {
    let pass=true;
    for(const [key,v] of Object.entries(p.step_changes)) {
      const expected=v.fine===0?null:Math.abs(v.fine-v.coarse)/Math.abs(v.fine);
      if(expected!==v.relative_to_fine) throw Error('Fine denominator differs');
      if(expected===null||expected>.02) pass=false;
      if(expected!==null&&(!worst[key]||expected>worst[key].relative_to_fine)) worst[key]={relative_to_fine:expected,direction:p.direction,theta_deg:p.theta_deg};
    }
    paired+=Number(pass);
  }
  const steps={};
  for(const h of [2.5,1.25]) {
    const work={},energy={};
    for(const dir of ['increasing','decreasing']) {
      const anchor=a.anchor_records.find(x=>x.direction===dir);
      const rows=[{theta_deg:anchor.angle_deg,torque_Nm:anchor.stored_torque_Nm,potential_J:anchor.stored_potential_J},
        ...a.states.filter(x=>x.step_deg===h&&x.direction===dir)];
      let total=0;
      for(let j=1;j<rows.length;j++) total+=(rows[j].theta_deg-rows[j-1].theta_deg)*Math.PI/180*(rows[j].torque_Nm+rows[j-1].torque_Nm)/2;
      work[dir]=total;energy[dir]=rows.at(-1).potential_J-rows[0].potential_J;
    }
    steps[h]={branch_trapezoid_J:work,branch_delta_U_J:energy,summed_work_J:work.increasing+work.decreasing,summed_delta_U_J:energy.increasing+energy.decreasing};
  }
  const near30=a.states.filter(x=>Math.abs(x.theta_deg-30)<1e-9);
  return {schema:'q151-held-local-angle-return-v1',official_local_summary_sha256:'e779b2fed203b92462ed4e14879cf9cb8ab92920a76f786ece70060396ea7cc3',
    run:a.run_id,actions_source:a.actions_source,solver_source:a.producer_commit,new_equilibria:24,
    stationary:a.states.filter(x=>x.stationary).length,producer_no_resolved_negative:a.states.filter(x=>x.stability==='no_resolved_negative').length,
    independent_field_passes:a.states.filter(x=>x.independent_field_gate).length,adjacent_angle_pairs_passing_all_nine_values:paired,
    qualified_angle_pairs_with_both_independent_fields:a.adjacent_step_pairs.filter(x=>x.both_independent_field_gates).length,worst_pair_change_by_observable:worst,
    thirty_degree_states:near30,local_work:steps,work_change_relative_to_fine:Math.abs(steps[2.5].summed_work_J-steps[1.25].summed_work_J)/Math.abs(steps[1.25].summed_work_J),
    observed_candidate_branch_switch_intervals_deg:{increasing:[30,31.25],decreasing:[28.75,27.5]},
    interpretation:'The two angle schedules agree on their common points. Independent spatial readbacks failed all 24 states. The local work is a trapezoid on each finite-model branch, with independent initial anchors; no physical hysteresis certification.'};
}
const [src,dst]=process.argv.slice(2);const raw=readFileSync(src);
if(createHash('sha256').update(raw).digest('hex')!=='e779b2fed203b92462ed4e14879cf9cb8ab92920a76f786ece70060396ea7cc3') throw Error('Official local-angle receipt differs');
writeFileSync(dst,JSON.stringify(summarize(JSON.parse(raw)),null,2)+'\n');
