import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname,join} from 'node:path';
function receive(plan, read, sha) {
  const check=(value,why)=>{if(!value)throw Error(why);};
  const canonical=v=>Array.isArray(v)?v.map(canonical):v!==null&&typeof v==='object'?
    Object.fromEntries(Object.keys(v).sort().map(k=>[k,canonical(v[k])])):v;
  const same=(a,b)=>JSON.stringify(canonical(a))===JSON.stringify(canonical(b));
  const raw=([path,sig])=>{const text=read(path);check(sha(text)===sig,'Changed '+path);return text;};
  const reg=v=>JSON.parse(raw(v));
  const manifestText=raw([plan.root+'/run.json',plan.manifest.sha256]);
  check(unescape(encodeURIComponent(manifestText)).length===plan.manifest.bytes,'Different manifest length');
  const m=JSON.parse(manifestText), c=reg(plan.registration), s=c.history_point;
  const p=reg(plan.point), prev=reg(plan.previous);
  check(m.run_id===String(plan.run_id)&&m.attempt==='1'&&m.case===plan.case&&m.source_sha===plan.run_source&&
    m.solver_step==='success'&&m.job.args.includes(plan.registration[1])&&p.actual_previous_parent.document_sha256===plan.previous[1]&&
    same(p.actual_previous_parent.field,prev.field)&&p.actual_previous_parent.node_contract===prev.node_contract&&
    p.index===6&&prev.index===5&&p.degree===30&&prev.degree===25&&p.source_stationarity_both&&
    p.size==='H150'&&p.h_mm===0.8&&p.control.target_mm===null&&s.x_sha256===p.field.x_sha256&&
    s.history_contract===p.contract,'Different positive-amplitude source or predecessor');
  const output=name=>{const spec=plan.source_outputs[name];check(same(m.outputs[name],spec),'Different output '+name);
    return reg([plan.root+'/output/'+name,spec.sha256]);};
  const summary=output('low30_fixed_phase_inertia.json'), id=output('tangent_identity.json');
  check(summary.size===p.size&&summary.h_mm===p.h_mm&&summary.original_source===s.producer&&
    same(summary.source_members,s.members)&&same(summary.field,p.field)&&same(summary.previous_parent,p.actual_previous_parent)&&
    same(summary.control,p.control)&&same(id.field,p.field)&&id.point_sha256===plan.point[1]&&
    id.entry_sha256===m.script_sha256&&id.plan_sha256===plan.registration[1]&&
    summary.new_equilibrium_solves===0&&summary.new_natural_integrals===0,'Different archived field');
  const by_rule={};
  for(const [key,order,blocks] of [['G3',3,328],['G5',5,556]]){
    const prefix='source_tangents/'+key+'/', level=summary.tangents[key], t=output(prefix+'tangent.json');
    const diag=output(prefix+'complete_spectrum.json'), cache=m.outputs[prefix+'complete_spectrum.npz'];
    const si=output(prefix+'source_block_receipts.json').indexes.full_section;
    const ix=output(prefix+'states/blocks/full_section/index.json'), e=t.generalized,b=diag.binding;
    for(const [name,size] of Object.entries({H:3009**2,force:3009,probe_fd:6018,strain:3,totals:4})){
      let pos=0;
      for(const part of ix.members[name]){
        const file=prefix+'states/blocks/full_section/'+part.file;
        check(part.start===pos&&part.stop>pos&&part.file===part.sha256+'.npz'&&m.outputs[file].sha256===part.sha256,
          'Different partition of '+file);pos=part.stop;
      }
      check(pos===size,'Incomplete source array '+name);
    }
    const v=summary.G3_G5_source[key], phy=t.phase_only_interior, full=t.source_blocks.full_section;
    check(si.completed===blocks&&si.total===blocks&&ix.completed===blocks&&ix.total===blocks&&ix.phase==='full_section'&&
      si.sha256===plan.source_outputs[prefix+'states/blocks/full_section/index.json'].sha256&&
      full.index_sha256===si.sha256&&full.contract_sha256===si.contract_sha256&&ix.contract_sha256===si.contract_sha256&&
      id.force_sha256[key]===p[key+'_force'].g_payload_sha256&&p[key+'_force'].x_sha256===s.x_sha256&&
      t.x_sha256===s.x_sha256&&t.identity===b.identity&&b.x_sha256===s.x_sha256&&b.H0_sha256===id.natural_H_sha256&&
      b.H_sha256===t.assembly.symmetric_H_sha256&&b.dimension===3002&&same(t.source_rule,id.source_rules.find(r=>r.order===order))&&
      diag.npz_sha256===cache.sha256&&t.completed_spectral_cache.npz_sha256===cache.sha256&&
      e.eigenvalues_sha256===cache.npy_raw_payload_sha256['eigenvalues.npy']&&e.eigenvalues_sha256===diag.eigenvalues_sha256&&
      diag.physical_mode_sha256===cache.npy_raw_payload_sha256['lowest_physical_dx.npy']&&
      level.complete&&t.complete&&diag.all_modes&&e.all_modes_assembled&&level.sha256===plan.source_outputs[prefix+'tangent.json'].sha256&&
      level.dimension===3002&&t.physical_coordinates===3009&&e.n===3002&&t.all_feasible_coordinates===3002&&
      phy.whole_fixed_S_tangent===3002&&phy.C_positive&&phy.amplitude_is_free&&t.source_stationarity.stationarity_pass&&
      !t.source_stationarity.active_C_nonnegative&&v.C_mm>0&&v.g_inf<=c.stationarity_gate&&e.sign_gate===c.spectral_sign_gate&&
      level.negative===e.negative&&level.near_zero===e.near_zero&&level.lambda_min===e.lambda_min&&
      level.lowest_residual===e.lowest_eigenpair_residual&&level.classification===t.classification,
      'Different fixed-phase spectrum or source '+key);
    by_rule[key]={...v,free_amplitude_derivative_N:phy.amplitude_first_variation_N,fixed_S_dimension:e.n,
      classification:t.classification,negative:e.negative,near_zero:e.near_zero,lambda_min:e.lambda_min,lambda_max:e.lambda_max,
      lowest_mode_residual:e.lowest_eigenpair_residual,force_replay:level.force_replay,source_blocks:blocks,
      physical_H_sha256:b.H_sha256,source_index_sha256:si.sha256,spectrum_npz_sha256:cache.sha256,
      eigenvalues_raw_sha256:e.eigenvalues_sha256,lowest_physical_mode_raw_sha256:diag.physical_mode_sha256};
  }
  check(by_rule.G3.classification===by_rule.G5.classification&&by_rule.G5.classification===summary.two_source_classification,
    'Original source classifications disagree');
  return {size:p.size,h_mm:p.h_mm,field:p.field,control:p.control,original_history:s.producer,previous:p.actual_previous_parent,
    run_id:plan.run_id,job_id:plan.job_id,publication_commit:plan.publication_commit,archive:plan.artifact,
    manifest:plan.manifest,summary_sha256:plan.source_outputs['low30_fixed_phase_inertia.json'].sha256,
    eigenvalue_sign_resolution:c.spectral_sign_gate,original_stationarity_gate:c.stationarity_gate,
    fixed_phase_classification:summary.two_source_classification,by_rule,
    scope:'Canonical F5 positive-amplitude field at 30 degrees with a fixed phase. The reported phase reaction governs release of the phase restraint. The original complete eigenvalue and Hessian records are bound to the raw-array and part hashes in the published source manifest.'};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=p=>readFileSync(join(base,p),'utf8');
const sha=s=>createHash('sha256').update(s).digest('hex');
const config=read('parameters/receive_H080_actual_low30_fixed_phase_inertia_4f20805d.json');
if(sha(config)!=='ab25e1610631a06ce4f95c89e4b4f31f0d89c7f307133fc39af62b1ab88a7e36')throw Error('Different source registration');
writeFileSync(join(base,'results/source_receipts/H080_actual_low30_fixed_phase_inertia_4f20805d.json'),JSON.stringify(receive(JSON.parse(config),read,sha),null,2)+'\n');
