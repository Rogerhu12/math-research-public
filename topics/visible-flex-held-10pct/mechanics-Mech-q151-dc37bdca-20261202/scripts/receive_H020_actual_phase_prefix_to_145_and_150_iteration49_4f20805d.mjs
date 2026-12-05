import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {createHash} from 'node:crypto';

function receive(p, csv, docs, records) {
  const check = (ok,why)=>{if(!ok)throw new Error(why);};
  const same = (a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const hist=docs['output/history_identity.json'], exec=docs['output/cache_driver.json'];
  const stop=docs['output/incomplete.json'], prog=docs['output/points/cycle_030/progress.json'];
  const cache=docs['output/points/cycle_030/corrector_resume_cache.json'];
  const [header, ...lines]=csv.trim().split(/\r?\n/);
  const labels=header.split(',');
  const measurements=lines.map(line=>Object.fromEntries(line.split(',').map((x,j)=>[labels[j],x])));
  check(labels.includes('document_sha256') && measurements.length===p.accepted_count &&
    hist.h_mm===0.2 && exec.execution_entry_sha256===p.entry_sha256 &&
    exec.execution_parameter_sha256===p.parameter_sha256 && stop.status==='time_budget',
    'Unexpected history or execution version');
  const aggregates={};
  let parent, peakG3=0, peakG5=0;
  const nearZero=[], distinctNearZero=new Set(), selected=[];
  for (const [i,m] of measurements.entries()) {
    check(Number(m.index)===i && Number(m.degree)===5*i && m.leg==='out' &&
      m.source_stationarity_both==='True','Invalid measured history index '+i);
    if(!i) {
      check(m.document==='' && m.document_sha256==='' && Number(m.total_J)===0 &&
        Number(m.C_over_C0)===1,'Incorrect analytic natural A anchor');
      continue;
    }
    const q=records[m.document];
    check(q.index===i && q.degree===5*i && q.contract===hist.contract && q.h_mm===0.2 &&
      q.size==='H150' && q.n_coeff===3009 && q.source_stationarity_both &&
      q.G3.stationarity_pass && q.G5.stationarity_pass && q.G3.constraint_pose_pass &&
      q.G5.constraint_pose_pass && q.complete_deformed_stability_classification===false &&
      q.G3_force.x_sha256===q.field.x_sha256 && q.G5_force.x_sha256===q.field.x_sha256 &&
      q.G3_force.contract===q.node_contract && q.G5_force.contract===q.node_contract &&
      Number(m.C_mm)===q.G5.C_mm && Number(m.total_J)===q.G5.total_J,
      'Different controlled equilibrium '+i);
    if(i===1) check(q.actual_previous_parent.index===0 &&
      q.actual_previous_parent.field.analytic_undeformed_A===true,'Missing natural A');
    else check(same(parent,q.actual_previous_parent),'Broken measured parent at '+i);
    parent={index:i,degree:q.degree,field:q.field,node_contract:q.node_contract,document_sha256:m.document_sha256};
    const source=q.source_quadrature.all_observables;
    for(const [name, obs] of Object.entries(source)) {
      const a=aggregates[name]??={maximum_finite_relative_to_G5:0,degree_at_max:null,
        largest_absolute_difference:0,failed_degrees:[],zero_denominator_absolute_difference:[]};
      if(obs.relative_to_abs_fine===null) a.zero_denominator_absolute_difference.push([q.degree,obs.absolute_difference]);
      else if(obs.relative_to_abs_fine>a.maximum_finite_relative_to_G5) {
        a.maximum_finite_relative_to_G5=obs.relative_to_abs_fine;a.degree_at_max=q.degree;
      }
      if(obs.passes_fine_2pct===false)a.failed_degrees.push(q.degree);
      a.largest_absolute_difference=Math.max(a.largest_absolute_difference,obs.absolute_difference);
    }
    peakG3=Math.max(peakG3,q.G3.projected_inf);
    peakG5=Math.max(peakG5,q.G5.projected_inf);
    if(Math.abs(q.G5.C_mm)<1e-8) {nearZero.push([q.degree,q.G5.C_mm]);distinctNearZero.add(q.field.x_sha256);}
    if([40,45,90,135,140,145].includes(q.degree))selected.push({degree:q.degree,C_mm:q.G5.C_mm,
      Um_J:q.G5.membrane_J,Ub_J:q.G5.bending_J,U_J:q.G5.total_J,torque_Nm:q.G5.torque_Nm,
      mid:q.G5.quadrature_mid_abs,exterior:q.G5.quadrature_exterior_abs,interior:q.G5.quadrature_interior_abs,
      projected_inf_G3:q.G3.projected_inf,projected_inf_G5:q.G5.projected_inf,x_sha256:q.field.x_sha256,
      point_sha256:m.document_sha256});
  }
  check(prog.original.index===p.unfinished_index && prog.original.physical_degree===p.unfinished_degree &&
    prog.field.iteration===p.unfinished_iteration && prog.status==='correcting' &&
    same(prog.actual_previous_parent,parent) && same(cache.owner.actual_previous_parent,parent) &&
    cache.owner.node_contract===prog.contract && cache.owner.physical_state_sha256===prog.field.x_sha256 &&
    cache.iteration===prog.field.iteration && cache.has_BFGS_inverse && cache.payload_is_actual_iteration_state &&
    cache.owner.coefficient_count===3009 && cache.owner.reduced_dimension===3002 &&
    cache.execution.execution_entry_sha256===p.entry_sha256 &&
    cache.execution.execution_parameter_sha256===p.parameter_sha256,'Changed actual unfinished state');
  return {schema:'q151-H020-registered-finite-phase-prefix-v1',source:{run:p.run_id,attempt:p.attempt,
    job:p.job_id,case:p.case,source_commit:p.source_commit,public_results_commit:p.results_commit,
    artifact:p.artifact,manifest_git_object:p.run_git_object,summary_git_object:p.summary_git_object,
    original_summary_csv_sha256:p.original_inputs_sha256['output/phase_history.csv']},
    thickness_mm:0.2,dictionary:'canonical_F5',physical_history_contract:hist.contract,
    accepted_source_points:measurements.length,accepted_controls_deg:p.controls,analytic_A_count:1,
    registered_nonzero_index_point_count:measurements.length-1,
    largest_projected_inf:{G3:peakG3,G5:peakG5},source_observables:aggregates,
    near_zero_sample_count:nearZero.length,near_zero_degrees:nearZero.map(v=>v[0]),
    maximum_near_zero_absolute_C_mm:Math.max(...nearZero.map(v=>Math.abs(v[1]))),
    distinct_near_zero_x_sha256_count:distinctNearZero.size,selected_source_rows:selected,
    actual_stopping_reason:stop,unfinished_fixed_phase_point:{degree:prog.original.physical_degree,
      index:prog.original.index,actual_previous_parent:prog.actual_previous_parent,corrected_iterate:prog.field,
      source_witness:prog.sample_witness,last_history_entry:prog.history.at(-1),
      actual_source_gradient_sha256:cache.array.gradient_sha256,BFGS_inverse_sha256:cache.array.inverse_sha256,
      numerical_array_member:'points/cycle_030/'+cache.array.name,numerical_array_sha256:cache.array.sha256},
    new_full_stability_spectra:0,outgoing_complete:false,return_path_complete:false,
    numerical_inverse_used_to_classify_stability:false};
}

const [rootArg,planArg,outArg]=process.argv.slice(2);
if(!rootArg||!planArg)throw new Error('Usage: node receiver.mjs TOPIC_ROOT REGISTERED_PLAN [OUTPUT]');
const base=resolve(rootArg), p=JSON.parse(readFileSync(resolve(base,planArg),'utf8'));
const raw=path=>readFileSync(join(base,p.input_root,path));
const registered=(path,expected)=>{const d=raw(path);
  if(createHash('sha256').update(d).digest('hex')!==expected)throw new Error('Changed original '+path);
  return d.toString('utf8');};
function gitBlob(path,row){const d=raw(path);const h=createHash('sha1').update('blob '+d.length+'\0').update(d).digest('hex');
  if(h!==row.sha1||d.length!==row.bytes)throw new Error('Changed original Git object '+path);return JSON.parse(d);}
const run=gitBlob('run.json',p.run_git_object);
gitBlob('output/path_summary.json',p.summary_git_object);
if(Number(run.run_id)!==p.run_id||run.source_sha!==p.source_commit||run.case!==p.case||
  run.solver_step!=='success'||run.script_sha256!==p.entry_sha256)throw new Error('Unrelated completion manifest');
const docs={}, records={};let csv;
for(const [n,h] of Object.entries(p.original_inputs_sha256)){
  const t=registered(n,h);if(n.endsWith('.csv'))csv=t;else docs[n]=JSON.parse(t);
}
for(const line of csv.trim().split(/\r?\n/).slice(2)){
  const [path,sha]=line.split(',').slice(-2);
  if(run.outputs[path].sha256!==sha)throw new Error('Changed run member '+path);
  records[path]=JSON.parse(registered('output/'+path,sha));
}
const receipt=receive(p,csv,docs,records);
const stopped=receipt.unfinished_fixed_phase_point;
if(run.outputs[stopped.numerical_array_member].sha256!==stopped.numerical_array_sha256 ||
   run.outputs[stopped.corrected_iterate.member].sha256!==stopped.corrected_iterate.npz_sha256)
   throw new Error('The incoming physical iteration is missing');
writeFileSync(resolve(base,outArg||p.output),JSON.stringify(receipt,null,2)+'\n');
