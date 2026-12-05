import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function zeroAngles(event, registration, direct, degrees){
  const check=(s,m)=>{if(!s)throw new Error(m);};
  const close=(u,v,m)=>check(Number.isFinite(u)&&Number.isFinite(v)&&Math.abs(u-v)<1e-8*Math.max(1,Math.abs(u),Math.abs(v)),m);
  function rotate(pair,degree){
    const q=Math.sqrt(3)/2;
    const [c,s]=new Map([[-45,[0,-1]],[-15,[q,-.5]],[0,[1,0]],[15,[q,.5]],
      [30,[.5,q]],[45,[0,1]],[60,[-.5,q]],[90,[-1,0]]]).get(degree);
    return [c*pair[0]+s*pair[1],-s*pair[0]+c*pair[1]];
  }
  const sources={};
  for(const key of ['G3','G5']){
    const rec=event.source[key],f=rec.fixed,t=event.tangents[key],weak=t.released_C;
    const plane=f.canonical_two_reactions_N, here=[f.C_reaction_N,f.S_constraint_reaction_N];
    const lower=f.old_L1_affine_lift_reactions_N;
    check(rec.face_pass&&rec.one_sided_KKT_pass&&f.projected_inf<=f.stationarity_gate&&
      t.classification==='positive'&&t.dimension===3002&&t.lambda_min>0&&lower.length===2&&
      rec.gradient.x_sha256===registration.canonical_x_sha256,'Original face identity or classification');
    check(Math.abs(here[1])>0&&Math.sign(here[1])===Math.sign(lower[1]),'No transverse-reaction witness');
    const expected=rotate(plane,45);
    expected.forEach((x,i)=>close(x,here[i],'Original reaction coordinates'));
    close(rec.radial.radial_force_N, here[0], 'Mismatch of fixed-row and S-only lift work');
    const angles=degrees.map(degree=>{
      const [r,s]=rotate(plane,degree),[lr,ls]=rotate(lower,degree-45);
      const control=rotate([f.C_mm,f.S_mm],degree-45);
      check(Math.max(...control.map(Math.abs))<1e-8,'Nonzero rotated controls');
      let normalized=null,proof=null;
      if(degree===45){
        normalized=rec.radial.normalized_radial_derivative;
        close(normalized,r*rec.radial.mm_per_natural_unit,'45-degree normalization');
        check(Math.abs(normalized)<f.stationarity_gate&&Math.abs(r)<weak.fixed_face_residual_force_allowance_N,
          '45-degree reaction outside original weak-resolution regime');
        proof={measured_degree:45,mm_per_natural_unit:rec.radial.mm_per_natural_unit};
      } else {
        for(const d of direct){
          if(d.degree!==degree&&d.degree!==degree+90)continue;
          const a=d.actual_boundary_reuse, same=d.degree===degree?1:-1;
          const v=a.source_and_tangent_evidence[key];
          check(d.field.x_sha256===registration.canonical_x_sha256&&a.event.document_sha256===registration.canonical_zero_event[1]&&
            a.current_original_KKT_evaluated&&d[key+'_force'].g_payload_sha256===rec.gradient.g_payload_sha256&&
            a.current_control.CS_row_relative_error<1e-8&&v.radial.mm_per_natural_unit>0,
            'Different direct normalized lift, old field or gradient');
          close(r,same*v.radial.radial_force_N,'Rotated reaction versus actual full gradient');
          close(s,same*d[key].S_constraint_reaction_N,'Rotated transverse reaction');
          normalized=same*v.radial.normalized_radial_derivative;
          close(normalized,r*v.radial.mm_per_natural_unit,'Rotated normalized work');
          proof={measured_degree:d.degree,mm_per_natural_unit:v.radial.mm_per_natural_unit};
        }
      }
      if(degree!==45)check(Math.sign(lr)===Math.sign(r),'Retained and full work sign differs');
      return {degree,delta_U_per_increasing_C_N:r,transverse_reaction_N:s,
        retained_radial_N:lr,retained_transverse_N:ls,normalized_radial_derivative:normalized,
        normalization_from_same_field:proof};
    });
    sources[key]={stored_gradient_sha256:rec.gradient.g_payload_sha256,fixed_face_projected_l2:f.projected_l2,
      measured_45deg_positive_fixed_S_section_lambda_min:t.lambda_min,measured_fixed_S_dimension:t.dimension,
      reaction_plane_norm_N:Math.hypot(...plane),at_45deg_relaxed_force_N:weak.relaxed_force_N,
      at_45deg_face_force_allowance_N:weak.fixed_face_residual_force_allowance_N,
      at_45deg_relaxed_stiffness_N_per_mm:weak.relaxed_stiffness_N_per_mm,angles};
  }
  const conclusions=degrees.map((degree,i)=>{
    const rows=['G3','G5'].map(k=>sources[k].angles[i]);
    const sign=rows.map(s=>Math.sign(s.delta_U_per_increasing_C_N));
    check(sign[0]===sign[1],'Source work signs disagree');
    return {degree,measured_direction:degree===45?'within_original_45deg_force_resolution':sign[0]<0?
      'decreasing_energy_for_feasible_positive_C':'increasing_energy_for_feasible_positive_C',
      fixed_angle_engineering_interpretation:degree===45?'local_minimum_neighborhood_boundary_location_unresolved':
      sign[0]<0?'feasible_descent_from_zero':'boundary_minimum_on_resolved_fixed_face',
      direct_natural_units_both_sources:rows.every(v=>v.normalized_radial_derivative!==null)};
  });
  return {sources,conclusions,whole_harmonic_plane_released:'nonstationary_on_both_rules',
    physical_scope:'The first variations use the measured gradient on feasible unit-C lifts. R(2a) rotates both constraint rows and the dual reaction. The fixed-C/S tangent is common to all angles and is contained in the measured positive 45-degree fixed-S section. Positive inward work and the positive fixed-face section give the constrained boundary-minimum interpretation at the resolution of the measured face. Strong raw slope signs agree for G3/G5 and the retained lifts. Normalized values only use the original angle or an independently recorded same-field lift; a 90-degree change reverses both rows. No raw force in N is tested against the stationarity threshold in the natural reference coordinates.'};
}

function compare(p, inputs) {
  const check=(v,s)=>{if(!v)throw new Error(s);};
  const names={U_J:'total_J',Um_J:'membrane_J',Ub_J:'bending_J',mid_abs:'quadrature_mid_abs',
    exterior_abs:'quadrature_exterior_abs',interior_abs:'quadrature_interior_abs',surface_max_abs:'maximum_surface_abs'};
  const matched=[];
  for(const [i,reg] of p.rows.entries()){
    const [csv,doc,event,direct]=inputs[i];
    const [header,...lines]=csv.trim().split(/\r?\n/);
    const columns=header.split(',');
    const measurements=lines.map(l=>Object.fromEntries(l.split(',').map((v,j)=>[columns[j],v])));
    const last=measurements.filter(row=>Number(row.degree??row.angle_deg)===45&&Number(row.i??row.i_from_full)===24);
    const row=last[0], originalRule=doc.source_rule??doc.energy_source??doc.primary_source_rule;
    const source=event.source.G5.fixed;
    check(last.length===1 && measurements.length===125 && doc.csv_sha256===reg.original_table[1] &&
      originalRule.includes('G5') && originalRule.includes('128') && row.C_over_C0==='0' &&
      event.body_size===reg.body && event.h_mm===reg.h_mm && event.degree===p.point_control.degree &&
      event.constraint.target_mm===0 && event.processing_complete && event.both_source_sections_positive &&
      event.source.G3.face_pass && event.source.G5.face_pass && event.corrected_field.x_sha256===reg.canonical_x_sha256 &&
      row.x_sha256===reg.original_point_x_sha256 && Math.max(Math.abs(Number(row.C_mm??row.G5_C_mm)),
        Math.abs(Number(row.S_mm??row.G5_S_mm)),Math.abs(source.C_mm),Math.abs(source.S_mm))<=1e-8,
      'Different measured controls, source or field');
    const compared={};
    for(const [oldKey,newKey] of Object.entries(names)){
      const a=Number(row[oldKey]??row[newKey]),b=source[newKey];check(Number.isFinite(a)&&b>0,'Invalid observable');
      const rel=Math.abs(a-b)/Math.abs(b);
      compared[newKey]={legacy_G5:a,canonical_G5:b,absolute_difference:Math.abs(a-b),relative_to_abs_canonical_G5:rel,
        within_2pct:rel<=.02};
    }
    const a=Number(row.radial_force_N??row.C_reaction_N), b=source.C_reaction_N;
    check(Number.isFinite(a)&&Number.isFinite(b),'Missing radial force');
    matched.push({body:reg.body,h_mm:reg.h_mm,degree:45,legacy_G5_source:originalRule,
      legacy_source:row.kind??'individually_corrected_i23_to_zero',legacy_x_sha256:row.x_sha256,
      canonical_x_sha256:event.corrected_field.x_sha256,
      measured_CS_mm:{legacy:[Number(row.C_mm??row.G5_C_mm),Number(row.S_mm??row.G5_S_mm)],
        canonical:[source.C_mm,source.S_mm]},compared,
      canonical_same_field_release:zeroAngles(event,reg,direct,p.degrees),
      small_radial_force_N:{legacy:a,canonical:b,absolute_difference:Math.abs(a-b),
        force_sign_classification_inferred:false}});
  }
  return {schema:'q151-same-zero-amplitude-legacy-and-canonical-fixed-face-comparison-v1',cells:matched,
    reaction_rotation_scope:'Both harmonics released allows a descent direction along the negative reaction covector. The 45-degree F15 comparison is separate from the five-direction canonical field readback.',relative_denominator:p.fine_denominator,meridian_and_step_comparisons_replaced:0,new_equilibrium_solves:0,
    new_source_integrals:0,complete_source_angular_refinement_claimed:false,strict_space_nesting_inferred:false,
    interior_amplitudes_verified_by_this_comparison:0,
    scope:'The measured legacy F15 and canonical F5 fields meet the same two zero harmonic controls on the body and thickness of the row. Compare only their recorded G5 energy and quadrature strain peaks; the small radial forces remain separate. The H150 0.6 mm table uses its common zero projected to 45 degrees.'};
}


const [rootArg,planArg,outArg]=process.argv.slice(2);
if(!rootArg||!planArg)throw new Error('Usage: node receiver.mjs TOPIC_ROOT REGISTERED_PLAN [OUTPUT]');
const base=resolve(rootArg),p=JSON.parse(readFileSync(resolve(base,planArg)));
function read(pair){
  const buf=readFileSync(resolve(base,pair[0]));
  if(createHash('sha256').update(buf).digest('hex')!==pair[1])throw new Error('Changed original '+pair[0]);
  return buf.toString('utf8');
}
for(const item of p.harmonic_rows_and_lift)read(item.source);
const inputs=p.rows.map(row=>[read(row.original_table),JSON.parse(read(row.original_table_registration)),
  JSON.parse(read(row.canonical_zero_event)),row.direct_KKT_points.map(pair=>JSON.parse(read(pair)))]);
writeFileSync(resolve(base,outArg||p.output),JSON.stringify(compare(p,inputs),null,2)+'\n');
