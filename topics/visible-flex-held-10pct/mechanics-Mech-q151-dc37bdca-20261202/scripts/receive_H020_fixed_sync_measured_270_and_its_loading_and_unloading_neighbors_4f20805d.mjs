import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function receive(plan, source, parent) {
  const check=(ok,m)=>{if(!ok)throw Error(m);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const rel=(other,fine)=>Math.abs(other-fine)/Math.abs(fine);
  const near=(a,b)=>Math.abs(a-b)<=1e-12*Math.max(1,Math.abs(a),Math.abs(b));
  const absPeak=(s,key)=>Math.max(Math.abs(s[key+'_min']),Math.abs(s[key+'_max']));
  const gate=o=>o.proper_pose && o.constraint_residual<1e-7 && o.projected_inf<=2e-5;
  const torqueKeys=['upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'];
  const energyKeys=['membrane_J','bending_J','shell_J','contact_J','total_potential_J'];
  const faces=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'];
  function axes(o) {
    const v=Object.fromEntries([...energyKeys,'amplitude_ratio',...torqueKeys].map(k=>[k,o[k]]));
    [v.plus_open_N,v.minus_open_N]=o.finger_N;
    ['middle','exterior','interior'].forEach((k,i)=>v[faces[i]]=absPeak(o.quadrature_strain_extrema,k));
    return v;
  }
  const central=source.outgoing_270;
  check(source.new_main_cycle_controls===0 && source.new_integrations===0 &&
    same(source.fine_270_receipt,[plan.parent.path,plan.parent.sha256]) &&
    parent.current_endpoint===central.endpoint_sha256 && same(parent.current_equilibrium,central.actual) &&
    same(parent.current_gradient_members,central.gradient_arrays) && same(parent.current_vectors,central.force_vectors) &&
    same(parent.origin,central.origin) && same(parent.penalty_N_per_mm3,[128,256]) &&
    same([parent.shape_coordinates,parent.active_polar_constraints,parent.allowed_shape_dimension,parent.spring_coordinates],[639,7,632,0]),
    'Different 270-degree endpoint, measured force or fixed synchronous frame');
  const controls=[];
  for (const angle of [270,275,265]) {
    const row=angle===270?central:source.cases[String(angle)], obs=row.actual;
    const small=source.three_controls.find(r=>r.angle===angle);
    const path=angle===270?'original outgoing 270':angle===275?'advance from outgoing 270 to 275':'local unloading from outgoing 270 to 265';
    check(small.path===path && gate(obs)===row.primary_stationary && row.primary_stationary===small.primary_stationary &&
      small.projected_inf===obs.projected_inf && same(small.finger_N,obs.finger_N) &&
      same(row.face.grid,[48,512]) && obs.source_rule==='g5t512' &&
      [...energyKeys,...torqueKeys,'amplitude_ratio'].every(k=>small[k]===obs[k]),'Different local state at '+angle);
    if(angle!==270)check(row.origin.path===path && row.origin.source_endpoint===central.endpoint_sha256 &&
      row.origin.theta_deg===angle && same(row.origin.source_270,central.origin),'Different predecessor or local branch');
    const loads=axes(obs), rules={};
    for (const tag of ['g3t512','g5t256']) {
      const s=row.independent_sources[tag], alt=s.actual, v=axes(alt);
      check(alt.source_rule===tag && alt.x_sha256===obs.x_sha256 && alt.d_sha256===obs.d_sha256 &&
        alt.operator_identity===obs.operator_identity && s.stationary===gate(alt) &&
        s.stationary===small.independent_stationarity[tag],'Different independent material source at '+angle);
      const percent={}, momentAbs={};
      for(const [k,fine] of Object.entries(loads)) {
        if(torqueKeys.includes(k))momentAbs[k]=Math.abs(v[k]-fine);
        percent[k]=(fine===0 || (torqueKeys.includes(k)&&Math.abs(fine)<1e-12))?null:100*rel(v[k],fine);
      }
      const [largest,maxPct]=Object.entries(percent).filter(e=>e[1]!==null).sort((a,b)=>b[1]-a[1])[0];
      rules[tag]={projected_inf:alt.projected_inf,stationary:s.stationary,
        shell_components_percent:['membrane_J','bending_J','shell_J',...faces].map(k=>percent[k]),
        upper_lower_total_abs_delta_Nm:torqueKeys.map(k=>momentAbs[k]),largest_quantity:largest,max_percent:maxPct};
    }
    const mesh={};
    for(const k of ['radial','angular']) {
      const axis=row.face[k],percent={};
      for(const [name,v] of Object.entries(axis.items)) {
        check(near(v.fine,row.face.envelope[name]) && near(rel(v.coarse,v.fine),v.relative_to_fine) &&
          v.within_two_percent===(v.relative_to_fine<=.02),'Different reported surface difference');
        percent[name]=100*rel(v.coarse,v.fine);
      }
      const [q,m]=Object.entries(percent).sort((a,b)=>b[1]-a[1])[0];
      check(axis.passes===(m<=2),'Different surface tolerance');
      mesh[k]={largest_quantity:q,max_percent:m,three_peak_percent:faces.map(n=>percent[n]),all_items_pass:axis.passes};
    }
    const hand=row.force_vectors;
    check(hand.x_sha256===obs.x_sha256 && hand.d_sha256===obs.d_sha256 &&
      hand.fingers.every((f,i)=>near(f.opening_axis_reaction_N,obs.finger_N[i]) &&
        f.active_nodes===row.actual_pad_fingers[i].active_nodes) &&
      hand.fingers.reduce((t,v)=>t+v.active_nodes,0)===hand.activity.active_material_nodes,'Different measured active pads');
    controls.push({degree:angle,path,archive_id:(row.archive||row.original_archive).archive_id,endpoint:row.endpoint_sha256,
      x:obs.x_sha256,d:obs.d_sha256,operator:obs.operator_identity,primary_projected_inf:obs.projected_inf,
      primary_stationary:row.primary_stationary,loads_and_source_peaks:loads,
      face_peak_strains:faces.map(k=>row.face.envelope[k]),face_comparisons:mesh,source_comparisons:rules,
      contact_activity:hand.activity,fingers:hand.fingers.map((f,i)=>({label:f.label,nodes:f.active_nodes,
        area_mm2:obs.finger_area_mm2[i],maximum_overlap_mm:row.actual_pad_fingers[i].peak_overlap_mm,
        normal_pressure_N:f.integrated_normal_pressure_N,opening_N:f.opening_axis_reaction_N}))});
  }
  const pen=parent.adjacent_source_state_changes;
  function change(c) {
    check(near(rel(c.coarse,c.fine),c.relative_to_fine),'Different original penalty comparison');
    return [c.coarse,c.fine,100*c.relative_to_fine];
  }
  const penalty={rule:parent.penalty_N_per_mm3,contact_grid:parent.fingertip_grid,
    axis_values:['at_128','at_256','absolute_change_percent_of_256'],
    unchanged_shape_and_allowed_dimensions:[639,632],energy_and_amplitude:{},faces:{},finger_contact:[],
    near_zero_moments_Nm:{}};
  for(const k of [...energyKeys,'amplitude_ratio'])penalty.energy_and_amplitude[k]=change(pen[k]);
  for(const k of faces)penalty.faces[k]=change(parent.adjacent_matched_faces[k]);
  for(const f of parent.per_finger_changes)penalty.finger_contact.push(Object.fromEntries(
    ['outward_center_force_N','active_area_mm2','peak_overlap_mm','pressure_normal_force_N'].map(k=>[k,change(f[k])])));
  for(const k of torqueKeys) {
    const c=parent.actuator_changes[k];
    check(near(Math.abs(c.current-c.prior),c.absolute_difference),'Different near-zero torque');
    penalty.near_zero_moments_Nm[k]={at_128:c.prior,at_256:c.current,absolute_difference:c.absolute_difference,
      reported_relative_pass:c.within_two_percent};
  }
  const coarse={};
  for(const [index,o] of Object.entries(source.coarse_same_angle_states)) {
    coarse[index]={degree:o.theta_deg,leg:o.direction,opening_N:o.fingers.map(f=>f.outward_center_force_N),
      upper_lower_total_Nm:torqueKeys.map(k=>o[k]),amplitude_ratio:o.projected_amplitude_ratio,total_potential_J:o.total_potential_J};
  }
  const mixed=controls.map(control=>{
    const k=control.degree/5, low=coarse[k], measured=control.loads_and_source_peaks;
    const before=[...low.opening_N,...low.upper_lower_total_Nm,low.amplitude_ratio,low.total_potential_J];
    const now=[measured.plus_open_N,measured.minus_open_N,...torqueKeys.map(name=>measured[name]),measured.amplitude_ratio,measured.total_potential_J];
    const difference=now.map((v,i)=>v-before[i]), absolute=difference.map(Math.abs);
    const oldComparison=source.cases[String(control.degree)]?.coarse_comparison;
    let legacy=null;
    if(oldComparison) {
      const items=[...oldComparison.finger_N,...[...torqueKeys,'amplitude_ratio','total_potential_J'].map(name=>oldComparison.scalar[name])];
      legacy=items.map((v,i)=>{
        const scale=Math.max(Math.abs(before[i]),Math.abs(now[i]));
        check(v.coarse===before[i] && v.local===now[i] && near(v.signed_difference,difference[i]) &&
          Math.abs(before[i])===scale && near(v.relative_absolute_difference,absolute[i]/scale),'Different coarse/local comparison');
        return v.relative_absolute_difference;
      });
    }
    return {degree:control.degree,coarse_outgoing_index:k,local_path:control.path,
      signed_local_minus_coarse:difference,absolute_difference:absolute,original_relative_absolute_difference:legacy};
  });
  return {schema:plan.schema,source_documents:[plan.source,plan.parent],new_chronological_controls:0,
    quantity_order:{shell_components_percent:['membrane_J','bending_J','shell_J',...faces],face_peak_strains:faces},
    controls,
    coarse_cycle_records:coarse,mixed_coarse_local_comparisons:{fields:['plus_open_N','minus_open_N',...torqueKeys,'amplitude_ratio','total_potential_J'],
      scope:'Combined differences in geometry resolution, contact and loading history. The original neighbor comparison divides the absolute difference by the larger magnitude, equal to the absolute coarse value for every reported entry here. The coarse index 53 is outgoing 265 degrees, while the fine 265-degree point unloads directly from outgoing 270 degrees. These figures carry no single-axis spatial pass flag.',controls:mixed},
    original_270_penalty_axis:penalty,
    scope:'Each source comparison uses the same material field and finger travel. The mesh comparisons use the 48-by-512 strain envelope. The two one-step paths share the outgoing 270-degree parent. The 265-degree state is local unloading. The coarse first-return records have their own path and resolution. The penalty comparison retains 632 allowed shape directions.'};
}

const root=path.resolve(process.argv[2]||'.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json'),'utf8'));
function read(spec) {
  const bytes=fs.readFileSync(path.join(root,spec.path));
  if(bytes.length!==spec.bytes||crypto.createHash('sha256').update(bytes).digest('hex')!==spec.sha256)
    throw Error('Different measured source '+spec.path);
  return JSON.parse(bytes);
}
const result=receive(plan,read(plan.source),read(plan.parent));
fs.writeFileSync(path.join(root,plan.result),JSON.stringify(result)+'\n');
