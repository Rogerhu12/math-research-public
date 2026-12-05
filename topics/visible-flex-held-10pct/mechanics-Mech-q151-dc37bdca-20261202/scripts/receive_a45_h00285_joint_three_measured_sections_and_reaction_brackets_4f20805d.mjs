import {readFileSync, writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function collect(p,read){const s=read('fixed_sections.json'),id=read('identity.json');function must(v){if(!v)throw Error('Different source, tangent, field or physical sign interval')}
must(id.contract===s.contract&&s.h_mm===.00285&&s.K===65&&s.M===9&&s.angle_deg===45&&s.fixed_section_coordinates===3736&&s.critical_h_mm===null&&s.measured_barrier_J===null);
const reg=read('material_registration.json');
const err=reg.independent_true_35_reconstruction_by_jet,labels=reg.added_physical_labels;
must(err.length===35&&labels.length===24&&err.every(v=>v.length===6&&v.every(Number.isFinite)));
const byJet=rows=>Array.from({length:6},(_,j)=>Math.max(...rows.map(v=>v[j])));
const actualResolved=byJet(err.filter((_,i)=>labels.includes(5*(i+1))));
must(Math.max(...actualResolved)<1e-7);
const sections=[];
for(const [label,sign] of [['adaptive',1],['middle',-1],['upper',1]]){
  const m=s.measured[label];const by_rule={};
  must(m.same_x&&m.measured_reaction_sign===sign&&(sign>0?m.measured_force_interval_N[0]>0:m.measured_force_interval_N[1]<0));
  for(const [order,blocks] of [['G3',328],['G5',556]]){
    const path='points/'+label+'/'+order+'/progress.json',pointer=read(path),row=m.by_rule[order],ob=pointer.latest_observation;
    must(pointer.status==='solved'&&pointer.mode==='section'&&pointer.profile_contract===id.contract&&row.fixed_section_positive&&row.source_blocks===blocks&&row.x_sha256===ob.x_sha256&&pointer.x_sha256===row.x_sha256&&row.C_mm===m.C_mm&&row.force_N===ob.force_N&&row.k_N_per_mm===ob.k_N_per_mm&&ob.fixed_section_minimum_resolved&&ob.negative===0&&ob.near_zero===0&&ob.all_fixed_coefficients===3736&&pointer.checkpoint_sha256===row.state_sha256);
    by_rule[order]={field:row.x_sha256,state:row.state,state_sha256:row.state_sha256,progress:path,force_N:row.force_N,relaxed_force_N:row.relaxed_force_N,k_N_per_mm:row.k_N_per_mm,dr_dh_N_per_mm:ob.dr_dh_N_per_mm,section_g_inf:row.section_g_inf,projected_l2:row.fixed_gradient_l2,minimum_fixed_eigenvalue:row.minimum_fixed_eigenvalue,source_blocks:blocks,linear_force_uncertainty_N:row.linear_force_uncertainty_N,observables:row.source_observables,full_section: pointer.source_block_coverage.full_section,predecessor:pointer.parent};
  }
  sections.push({label,C_mm:m.C_mm,force_sign:sign,force_interval_N:m.measured_force_interval_N,slope_interval_N_per_mm:m.measured_slope_interval_N_per_mm,by_rule});
}
return {source:p.producer,source_sha:p.source_sha,manifest:p.manifest,source_document_sha256:p.files['fixed_sections.json'].sha256,angle_deg:45,h_mm:s.h_mm,K:s.K,M:s.M,native_grid:s.native_grid,physical_coordinates:3744,fixed_section_coordinates:3736,old_label_count:s.material_registration.old_seed_labels.length,added_true_directions:s.material_registration.added_physical_labels.length,old_label_maximum_by_jet:s.material_registration.old_label_maximum_by_jet,all35_native_independent:s.material_registration.all35_native_independent,independent_35_label_errors_by_jet:byJet(err),independent_24_added_label_errors_by_jet:actualResolved,material_scope:'The largest independent discrepancy is in the Xqq component of a legacy 15-degree label tested against direct F(alpha) on the material charts, which include the polar markers. The finite-space energy, gradient and tangent use the same sampled legacy plus 24 added Cartesian displacement columns.',sections,opposite_sign_intervals_mm:s.opposite_sign_intervals_mm,scope:'The three fixed-C sections were reached separately from their respective C values at 0.008486144113888278 mm. The measured sign changes bracket two candidate roots if the sections connect on the same relaxed branch. The new fixed-wall measurements alone do not locate their stationary roots or the critical wall.',measured_stationary_root_pair:false,measured_barrier_J:null,critical_h_mm:null};
}

const base=fileURLToPath(new URL('../',import.meta.url));
const p=JSON.parse(readFileSync(resolve(base,'parameters/a45_h00285_joint_three_measured_sections_and_reaction_brackets_4f20805d.json')));
const doc=collect(p,name=>{const b=readFileSync(resolve(base,p.run_directory,'output',name)); const e=p.files[name]; if(b.length!==e.bytes||createHash('sha256').update(b).digest('hex')!==e.sha256)throw Error('Changed hash-registered input '+name);return JSON.parse(b)});
writeFileSync(resolve(base,p.output),JSON.stringify(doc,null,2)+'\n');
