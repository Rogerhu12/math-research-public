#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function compile(plan, read) {
  function table(text) {
    if(text.includes('"')) throw Error('Only numeric and identifier columns are expected');
    const [head,...rows]=text.trim().split(/\r?\n/),columns=head.split(',');
    return rows.map(line=>{
      const fields=line.split(',');
      if(fields.length!==columns.length)throw Error('CSV row width');
      return Object.fromEntries(columns.map((k,i)=>[k,fields[i]]));
    });
  }
  const f=JSON.parse(read(plan.sources.full)), all=plan.sources.positive.flatMap(source=>table(read(source)));
  const anchors=table(read(plan.sources.anchors)), point=name=>anchors.find(r=>r.case===name);
  const zero=point('D150_h060-zero90'), well=point('D150_h060-well30');
  const ref=table(read(plan.sources.comparable_H150_L2)).filter(r=>Number(r.i_from_full)<24);
  const terminal=plan.sources.terminal ? JSON.parse(read(plan.sources.terminal)) : null;
  const degrees=[0,30,45,60,90], rows=[], summaries={};
  if(!f.all_four_source_qualified || Object.keys(f.actual_points).length!==4 || all.length!==115 ||
      ref.length!==120 || !zero || !well || (terminal && (terminal.size!=='D150' || terminal.h_mm!==.6 ||
       terminal.common_zero_resolved_again!==false || Object.keys(terminal.cases).length!==5)))throw Error('Source family or terminal coverage');
  const C0=Number(zero.C0_mm), s=.8268001397202;
  const cols=['degree','i','C_over_C0','C_mm','S_mm','U_J','Um_J','Ub_J','radial_force_N','torque_Nm',
      'mid_abs','exterior_abs','interior_abs','surface_max_abs','B_registered_rms_mm','G3_full_inf','G5_full_inf',
      'G3_retained_inf','G5_retained_inf','dual_source_stationary','energy_force_2pct','mid_and_faces_2pct',
      'previous_field_link','matches_common_zero','source_document_sha256','x_sha256'];
  const yes=b=>b===true||b==='true';
  const takeObs=(o,g)=>({C_mm:o.C_mm,S_mm:o.S_mm,U_J:o.total_J,Um_J:o.membrane_J,Ub_J:o.bending_J,
    radial_force_N:o.C_reaction_N,torque_Nm:o.torque_Nm,mid_abs:o.quadrature_mid_abs,
    exterior_abs:o.quadrature_exterior_abs,interior_abs:o.quadrature_interior_abs,
    surface_max_abs:Math.max(o.quadrature_exterior_abs,o.quadrature_interior_abs),B_registered_rms_mm:o.B_registered_rms_mm,
    G3_full_inf:g?.projected_inf,G5_full_inf:o.projected_inf,G3_retained_inf:g?.old_L1_reference_projected_inf,
    G5_retained_inf:o.old_L1_reference_projected_inf});
  const cross=[];
  for(const degree of degrees){
    const full=Object.values(f.actual_points).find(r=>r.degree===degree),positive=all.filter(r=>Number(r.degree)===degree).sort((a,b)=>a.index-b.index);
    if(positive.length!==23 || (!!full)!==(degree!==0))throw Error('Coverage at '+degree);
    const part=[];
    if(full) {
      if(Math.abs(full.C0_mm-C0)>1e-12 || full.linear_scale!==s || full.physical_size!=='D150')throw Error('Incorrect full shape');
      part.push({...takeObs(full.G5,full.G3),degree,i:0,dual_source_stationary:full.actual_source_stationarity_both,
        energy_force_2pct:full.source_energy_and_force_pass,mid_and_faces_2pct:full.mid_and_both_pass&&Object.values(full.source_each_face_pass).every(yes),
        previous_field_link:false,source_document_sha256:full.output_sha256,x_sha256:full.field.x_sha256});
    }else{
      const rr=ref.find(r=>Number(r.angle_deg)===0 && Number(r.i_from_full)===0);
      if(rr.kind!=='analytic_natural_field' || rr.x_sha256!==positive[0].incoming_x_sha256)throw Error('Wrong zero-displacement coordinates');
      part.push({degree,i:0,C_mm:C0,S_mm:0,U_J:0,Um_J:0,Ub_J:0,radial_force_N:0,torque_Nm:0,
          mid_abs:0,exterior_abs:0,interior_abs:0,surface_max_abs:0,G3_full_inf:0,G5_full_inf:0,
          G3_retained_inf:0,G5_retained_inf:0,dual_source_stationary:true,previous_field_link:false,
          source_document_sha256:plan.sources.comparable_H150_L2.sha256,x_sha256:rr.x_sha256});
    }
    for(const r of positive) {
      const i=Number(r.index),prior=part.at(-1);
      if(i!==prior.i+1 || r.size!=='D150' || Number(r.h_mm)!==.6 || Number(r.scale)!==s ||
         r.incoming_x_sha256!==prior.x_sha256 || !yes(r.stationarity_both))throw Error('Changed physical parent at '+degree+'/'+i);
      part.push({...takeObs(r),degree,i,G3_full_inf:r.G3_full_inf,G5_full_inf:r.G5_full_inf,
        G3_retained_inf:r.G3_retained_inf,G5_retained_inf:r.G5_retained_inf,dual_source_stationary:yes(r.stationarity_both),
        energy_force_2pct:yes(r.energy_force_amplitude_2pct),mid_and_faces_2pct:yes(r.mid_and_cross_face_2pct)&&yes(r.exterior_2pct)&&yes(r.interior_2pct),
        previous_field_link:true,source_document_sha256:r.source_sha256,x_sha256:r.x_sha256});
    }
    const tx=terminal?.cases[String(degree)];
    if(tx){
      const file=plan.connections[String(degree)], result=JSON.parse(read(file));
      if(tx.sha256!==file.sha256 || result.original_i23.x_sha256!==part.at(-1).x_sha256 ||
          result.accepted_common.x_sha256!==zero.x_sha256 || result.degree!==degree ||
          result.sampled_meeting_at_reported_engineering_resolution!==tx.sampled_meeting ||
          Math.abs(result.accepted_common_G5.total_J-Number(zero.U_J))>1e-11)throw Error('Terminal physical identity');
      const local=result.source_G3_G5;
      part.push({...takeObs(result.source_G5,result.source_G3),degree,i:24,
        x_sha256:result.actual_corrected_state.x_sha256,source_document_sha256:file.sha256,
        dual_source_stationary:result.dual_source_stationarity,energy_force_2pct:local.energy_force_amplitude_2pct,
        mid_and_faces_2pct:local.membrane_and_cross_surface_peak_2pct&&Object.values(local.each_physical_face_2pct).every(yes),
        previous_field_link:result.dual_source_stationarity,matches_common_zero:result.sampled_meeting_at_reported_engineering_resolution});
    }
    for(const row of part) {
      for(const key of ['C_mm','S_mm','U_J','Um_J','Ub_J','radial_force_N','torque_Nm','mid_abs','exterior_abs','interior_abs','surface_max_abs'])row[key]=Number(row[key]);
      row.C_over_C0=1-row.i/24;
      if(Math.abs(row.U_J-row.Um_J-row.Ub_J)>1e-11 || Math.abs(row.C_mm-C0*row.C_over_C0)>1e-7 ||
         !cols.filter(k=>['U_J','Um_J','Ub_J','C_mm','S_mm','radial_force_N','torque_Nm','mid_abs','surface_max_abs'].includes(k)).every(k=>Number.isFinite(row[k])))throw Error('Physical sample '+degree+'/'+row.i);
      if(row.i<24 && row.U_J>0) {
        const other=ref.find(q=>Number(q.angle_deg)===degree&&Number(q.i_from_full)===row.i);
        if(!other || Math.abs(Number(other.C_over_C0)-row.C_over_C0)>1e-12)throw Error('Different normalized control');
        cross.push({H_to_D:(s*s*Number(other.membrane_J)+Number(other.bending_J))/row.U_J-1,
                    D_to_H:(row.Um_J/(s*s)+row.Ub_J)/Number(other.total_J)-1});
      }
    }
    const valid=part.filter(row=>row.dual_source_stationary);
    const top=valid.reduce((a,b)=>a.U_J>=b.U_J?a:b),low=valid.reduce((a,b)=>a.U_J<=b.U_J?a:b);
    const sampledTurn=valid.slice(1,-1).flatMap((v,k)=>{
      const before=valid[k],after=valid[k+2];
      if(before.i+1!==v.i || after.i!==v.i+1)return [];
      const d1=v.U_J-before.U_J,d2=after.U_J-v.U_J;
      return d1*d2<0?[{index:v.i,C_over_C0:v.C_over_C0,U_J:v.U_J,sampled_kind:d1>0?'maximum':'minimum'}]:[];
    });
    const forceBrackets=valid.slice(1).flatMap((v,k)=>{
      const before=valid[k];
      return v.i===before.i+1 && before.radial_force_N*v.radial_force_N<0 && Math.min(Math.abs(before.radial_force_N),Math.abs(v.radial_force_N))>1e-7 ?
        [{before:before.i,after:v.i,radial_forces_N:[before.radial_force_N,v.radial_force_N]}]:[];
    });
    summaries[degree]={represented_controls:part.length,source_stationary_controls:valid.length,
      terminal_connected_to_reference_zero:tx?.sampled_meeting??null,terminal_RMS_fraction_of_last_step:tx?.ratio_to_incoming??null,
      maximum_sampled_increase_above_full_J:top.U_J-valid[0].U_J,highest_sample_index:top.i,
      lowest_sample_index:low.i,lowest_sampled_energy_J:low.U_J,
      internal_sampled_turns:sampledTurn,internal_reaction_sign_brackets:forceBrackets,
      fully_classified_interior_saddle_barrier_J:null,adjacent_displacement_spaces_verified:false};
    rows.push(...part);
  }
  const body=[cols.join(','),...rows.map(r=>cols.map(c=>r[c]??'').join(','))].join('\n')+'\n';
  const crossRange=k=>[Math.min(...cross.map(v=>v[k])),Math.max(...cross.map(v=>v[k]))];
  if(cross.length!==119)throw Error('Expected 119 nonzero controls');
  return {body, summary:{sources:plan,body:'D150',h_mm:.6,C0_mm:C0,full_counts:rows.length,
    positive_amplitude_controls:120,terminal_controls_measured:terminal?5:0,
    separate_reference_zero_J:Number(zero.U_J),separate_reference_zero_Um_J:Number(zero.Um_J),separate_reference_zero_Ub_J:Number(zero.Ub_J),
    by_angle:summaries,free_30_low_well_to_separate_signed_zero_rise_J:Number(zero.U_J)-Number(well.U_J),
    low_well_C_mm:Number(well.C_mm),low_well_reference_x_sha256:well.x_sha256,zero_reference_x_sha256:zero.x_sha256,
    same_control_shape_scaling:{scale:s,same_h_mm:.6,nonzero_controls:119,
      relative_energy_excess_H_to_D:crossRange('H_to_D'),relative_energy_excess_D_to_H:crossRange('D_to_H')},
    material_grid:'48-ring original controls, L2 meridian, M5, F15; fixed-field G5/128 result',
    new_equilibria:0,new_source_integrals:0}};
}

const [project,planPath,csv,summary]=process.argv.slice(2);
if(!project||!planPath||!csv||!summary)throw Error('Usage: node compiler.mjs PROJECT PLAN CSV SUMMARY');
const plan=JSON.parse(readFileSync(planPath,'utf8'));
const hash=b=>createHash('sha256').update(b).digest('hex');
const result=compile(plan,spec=>{
  const b=readFileSync(resolve(project,spec.path));
  if(b.length!==spec.bytes || hash(b)!==spec.sha256)throw Error('Signed source '+spec.path);
  return b.toString('utf8');
});
writeFileSync(csv,result.body);
writeFileSync(summary,JSON.stringify({...result.summary,csv_sha256:hash(result.body)},null,2)+'\n');
