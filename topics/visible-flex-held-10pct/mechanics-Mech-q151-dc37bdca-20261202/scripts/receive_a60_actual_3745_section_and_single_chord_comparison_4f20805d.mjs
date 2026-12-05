import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function collect(p,manifest,read){
  function check(value){if(!value)throw Error('Different physical section, reactions or archived coordinates')}
  const result=read('fixed_section_result.json'),id=read('section_identity.json'),parent=read('registered_chord_field.json');
  check(manifest.source_sha===p.source_sha&&manifest.solver_step==='success'&&manifest.script_sha256===p.script_sha256&&manifest.job.args.includes(p.plan_sha256));
  check(result.contract===id.contract&&result.both_sources_stationary_on_optimized_chart&&result.physical_space_dimension===3745&&result.optimized_directions===3736);
  check(result.full_3745_rank_resolved===id.representation.chord_residual_resolved&&id.representation.original_chord_field_preserved);
  const stages={};
  for(const key of ['G3','G5']){
    const rec=result.stages[key],ob=rec.observables,state=read(key+'/progress.json');
    check(rec.status==='stationary'&&state.x_sha256===ob.x_sha256&&ob.gradient_sha256===state.gradient_sha256&&
      manifest.outputs[key+'/'+state.member].sha256===state.npz_sha256&&ob.fixed_section_inf<=1e-8&&
      Math.abs(ob.actual_C_S_mm[0]-result.C_S_reference.C_mm)<1e-8&&Math.abs(ob.actual_C_S_mm[1])<1e-8&&ob.gauge_inf<1e-8);
    stages[key]={iteration:state.iteration,member:key+'/'+state.member,npz_sha256:state.npz_sha256,actual:ob};
  }
  check(stages.G3.actual.x_sha256===stages.G5.actual.x_sha256&&id.representation.allowed_directions===result.optimized_directions);
  const compare=(rows)=>Object.fromEntries(Object.entries(rows).map(([name,r])=>{
    check(r.absolute===Math.abs(r.old-r.new)&&r.relative_to_abs_new===r.absolute/Math.abs(r.new));
    return [name,{...r,within_2_percent:r.relative_to_abs_new<=.02}]}));
  return {producer:p.producer,job_id:p.job_id,producer_commit:p.source_sha,manifest:p.manifest,actual_controls:result.C_S_reference,
    stages,previous_field:parent.parent,degree_of_independence:id.representation,original_11_phase_columns_agree_in_all_jets:id.old11_full_true_displacements_all_replayed,
    original_normalized_chord_work_max:result.unprojected_original_normalized_chord_work_max,initial_C_S_reactions_N:result.original_C_S_reactions_N,
    final_C_S_reactions_N:result.current_C_S_reactions_N,source_rule_comparison:compare(result.source_G3_G5_same_state),
    original_single_chord_to_common_material:compare(result.original_to_relaxed_G5),deformed_stability_assessed:result.deformed_stability_assessed,new_fold_or_hc_measured:result.new_fold_or_hc_measured,
    scope:'The rank-resolved fixed-C,S tangent and the original physical chord work were measured separately. The positive amplitude reaction is the derivative along the released control. These two measurements compare actual relaxed fields at one thickness and one amplitude.'};
}

const base=fileURLToPath(new URL('../',import.meta.url));
const p=JSON.parse(readFileSync(resolve(base,'parameters/a60_actual_3745_section_and_single_chord_comparison_4f20805d.json')));
function input(name,spec){const b=readFileSync(resolve(base,p.source,name));if(b.length!==spec.bytes||createHash('sha256').update(b).digest('hex')!==spec.sha256)throw Error('Changed hash-registered input '+name);return JSON.parse(b)}
const record=collect(p,input('run.json',p.manifest),name=>input('output/'+name,p.files[name]));
writeFileSync(resolve(base,p.output),JSON.stringify(record,null,2)+'\n');
