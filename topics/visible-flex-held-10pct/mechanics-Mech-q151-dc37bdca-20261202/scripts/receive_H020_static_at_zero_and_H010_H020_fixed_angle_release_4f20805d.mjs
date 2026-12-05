import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';

function collect(plan,read){function verify(test,reason){if(!test)throw Error(reason)}function near(a,b){return Math.abs(a-b)<1e-10*Math.max(1,Math.abs(a),Math.abs(b))}const cases={};
for(const [label,p] of Object.entries(plan.cases)){
  const input=n=>read(p.folder+'/'+n,p.files[n]);const run=input('run.json'), event=input('output/boundary_event.json');
  verify(Number(run.run_id)===p.run_id&&run.case===p.case&&run.source_sha===p.source_sha&&run.solver_step==='success','Changed run identity');
  for(const [path,f] of Object.entries(p.files)){if(path==='run.json')continue;const item=run.outputs[path.slice(7)];verify(item.bytes===f.bytes&&item.sha256===f.sha256,'Changed run output '+path)}
  verify(event.processing_complete&&event.both_source_sections_positive&&event.degree===45,'Incomplete zero-field test');const field=event.corrected_field, h=event.h_mm;
  if(label==='H020')verify(event.new_equilibrium_solves===0&&event.projected_or_updated_coefficients===false&&event.both_source_fixed_face_stationary,'Changed static readback');
  const sources={};
  for(const tag of ['G3','G5']){
    const s=event.source[tag],f=s.fixed,orig=event.tangents[tag],t=input('output/'+orig.document),rad=s.radial;
    verify(s.face_pass&&s.one_sided_KKT_pass&&f.stationarity_pass&&f.constraint_pose_pass&&Math.max(Math.abs(f.C_mm),Math.abs(f.S_mm))<1e-10,'Changed stationary face');
    verify(t.x_sha256===field.x_sha256&&s.gradient.x_sha256===field.x_sha256&&t.complete&&t.dimension===3002&&t.negative_count===0&&t.unresolved_count===0&&t.inertia_class==='positive'&&t.lowest_specific.margin_resolved&&t.lambda_min===orig.lambda_min&&t.source_blocks.full_section.completed_blocks===(tag==='G3'?328:556),'Changed fixed-phase section');
    const [rc,rs]=f.canonical_two_reactions_N;
    const angles={};for(const degree of [0,30,45,60,90]){
      const a=degree*Math.PI/90,dr=Math.cos(a)*rc+Math.sin(a)*rs,ds=-Math.sin(a)*rc+Math.cos(a)*rs;
      const direct=event.direction_readback?.[degree]?.[tag]??(degree===45?rad:null);
      if(direct)verify(near(dr,direct.radial_force_N),'Rotated radial work differs from measured work');
      if(degree===45)verify(near(ds,f.S_constraint_reaction_N),'Transverse reaction differs at observed angle');
      const allowance=t.released_C.fixed_face_residual_force_allowance_N;
      const decision=degree===45?'minimum_neighbourhood_exact_zero_or_small_positive_unresolved':dr<0?'descent_for_increasing_C':'one_sided_minimum_with_positive_fixed_CS_section';
      angles[degree]={radial_derivative_N:dr,transverse_derivative_N:ds,normalized_radial_derivative:direct?.normalized_radial_derivative??null,source_of_radial_work:direct?'same_gradient_directional_action_and_rotated_harmonic_pair':'rotation_of_measured_two_harmonic_reactions',decision};
      if(degree!==45)verify(Math.abs(dr)>allowance&&((degree<45)===(dr<0)),'Unexpected directional sign');
    }
    verify(Math.abs(rad.radial_force_N)<t.released_C.fixed_face_residual_force_allowance_N&&Math.abs(rad.retained_normalized_radial_derivative)<f.stationarity_gate,'Weak boundary classification changed');
    sources[tag]={fixed_CS_g_inf:f.projected_inf,retained_fixed_CS_g_inf:f.old_L1_reference_projected_inf,stationarity_gate:f.stationarity_gate,canonical_harmonic_reactions_N:f.canonical_two_reactions_N,source_gradient:s.gradient,angles,original_45_full_normalized_force:rad.normalized_radial_derivative,original_45_retained_normalized_force:rad.retained_normalized_radial_derivative,positive_fixed_S_free_C_dimension:t.dimension,lambda_min:t.lambda_min,lowest_error:t.lowest_specific.observed_error,section_hessian_sha256:t.assembly.symmetric_H_sha256,completed_source_blocks:t.assembly.source_blocks,relaxed_amplitude_model_at_45:t.released_C};
  }
  cases[label]={h_mm:h,run_id:p.run_id,case:p.case,artifact_id:p.artifact_id,zip_sha256:p.zip_sha256,field,static_only:label==='H020',sources,release_both_harmonics:'nonstationary_from_transverse_reaction_at_45'};
}
return {degrees:[0,30,45,60,90],phase_row_rotation:'Rows rotate by twice the physical angle. At C=S=0 their common 3001-dimensional kernel is invariant. Positive restriction to that kernel follows from the measured 3002-dimensional positive fixed-S section at 45 degrees.',scope:'The five angles share each thickness-specific zero field. The complete fixed-S spectrum was measured at 45 degrees only. Full and retained normalized radial works are distinguished at the weak boundary. The published static result is independent of other positive-amplitude fields.',cases};
}

const base = fileURLToPath(new URL('../', import.meta.url));
const plan = JSON.parse(readFileSync(resolve(base, 'parameters/H020_static_at_zero_and_H010_H020_fixed_angle_release_4f20805d.json'), 'utf8'));
const data = collect(plan, (name, expected) => {
  const bytes = readFileSync(resolve(base, name));
  if (bytes.length !== expected.bytes || createHash('sha256').update(bytes).digest('hex') !== expected.sha256) throw Error('Changed hash-registered input '+name);
  return JSON.parse(bytes.toString('utf8'));
});
writeFileSync(resolve(base,plan.receipt), JSON.stringify(data, null, 2)+'\n');
