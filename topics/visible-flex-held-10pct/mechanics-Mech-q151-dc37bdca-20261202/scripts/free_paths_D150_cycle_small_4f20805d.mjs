import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {createHash} from 'node:crypto';

function reduceCycle(cfg, inputs) {
  function require(ok,description) { if (!ok) throw Error(description); }
  function table(raw) {
    const [head,...lines]=raw.trimEnd().split(/\r?\n/),keys=head.split(',');
    return lines.map(line=>{const v=line.split(',');require(v.length===keys.length,'Unexpected signed numeric CSV');
      return Object.fromEntries(keys.map((k,i)=>[k,v[i]]));});
  }
  const entries=Object.keys(inputs),producer=JSON.parse(inputs['free_paths_run.json']);
  const nn=entries.find(n=>n.includes('-cycle-')&&n.endsWith('.json')), cycle=JSON.parse(inputs[nn]);
  const csv=table(inputs[nn.slice(0,-5)+'.csv']), rb=table(inputs[nn.slice(0,-5)+'-readback.csv']);
  require(producer.status==='completed'&&producer.phase==='done'&&producer.source_revision===cfg.revision &&
    cycle.status==='complete_solver_grid'&&cycle.provenance.source_revision===cfg.revision &&
    cycle.size==='D150'&&cycle.h_mm===.6 &&cycle.nr===48&&cycle.nt===128&&cycle.K===17&&cycle.M===5,'Wrong native case');
  require(producer.paths.find(p=>p.kind==='amplitude')?.states===250&&producer.paths.find(p=>p.kind==='cycle')?.states===74 &&
    cycle.states.length===74&&rb.length===74&&csv.length===74,'Incomplete producer or cycle');
  const counts={native_stationary:0,fine_stationary:0,producer_global:0,producer_regional:0,producer_three:0};
  const hist=Object.fromEntries([...Array(8)].map((_,i)=>[i.toString(2).padStart(3,'0'),0]));
  const cols=['branch','degree','C_mm','C_over_C0','membrane_J','bending_J','total_J','torque_Nm',
    'fine_membrane_J','fine_bending_J','fine_total_J','native_projected_inf','fine_projected_inf'];
  const rows=[],paired={C_mm:0,total_J:0,torque_Nm:0};
  let closure=0, peak, finer=0, larger=0;
  const g=cycle.stationarity_gate;
  require(Number.isFinite(g)&&g>0,'Stationarity gate');
  for(let i=0;i<74;i++){
    const s=cycle.states[i],r=rb[i],v=csv[i];
    const n=s.projected_gradient, f=Number(r.fine_residual),angle=5*(i<37?i:73-i);
    require(s.degree===angle&&s.branch===(i<37?'forward':'return')&&+r.ordinal===i&&
      +r.index===s.index&&+r.degree===s.degree&&r.branch===s.branch&&v.branch===s.branch&&
      +r.native_residual===n&&+r.native_C_mm===s.C_mm&&r.fine_residual!==''&&Number.isFinite(f)&&
      Number.isFinite(n)&&n>=0&&f>=0&&['True','False'].includes(r.global_2pct)&&
      ['True','False'].includes(r.regional_2pct),'Independent CSV state control or gate');
    for(const k of ['degree','index','C_mm','C_over_C0','total_J','membrane_J','bending_J','torque_Nm','projected_gradient']){
      require(v[k]!==''&&Number(v[k])===s[k]&&Number.isFinite(s[k]),'Native CSV disagrees: '+k);
    }
    const ng=n<=g, fg=f<=g, old=r.global_2pct==='True', region=r.regional_2pct==='True';
    require(ng===s.stationary,'Native stationarity mismatch');
    counts.native_stationary+=+ng;counts.fine_stationary+=+fg;counts.producer_global+=+old;
    counts.producer_regional+=+region;counts.producer_three+=+(fg&&old&&region);hist[[fg,old,region].map(Number).join('')]++;
    const fine=['membrane_J','bending_J','shell_J'].map(k=>{require(r[k]!==''&&Number.isFinite(+r[k]),'Missing fine energy');return +r[k];});
    rows.push([s.branch,s.degree,s.C_mm,s.C_over_C0,s.membrane_J,s.bending_J,s.total_J,s.torque_Nm,...fine,n,f]);
    closure=Math.max(closure,Math.abs(s.total_J-s.bending_J-s.membrane_J));
    larger=Math.max(larger,n);finer=Math.max(finer,f);
    if(!peak||Math.abs(s.torque_Nm)>Math.abs(peak.torque_Nm))peak=s;
    if(i>=37)for(const k of Object.keys(paired))paired[k]=Math.max(paired[k],Math.abs(cycle.states[73-i][k]-s[k]));
  }
  const well=cycle.states[6],r=rb[6],keys=['degree','C_mm','C_over_C0','membrane_J','bending_J','total_J','mid_abs',
    'surface_abs','hessian_min','negative_modes','projected_gradient','torque_Nm'];
  return {schema:'q151-D150-h060-K17-small-cycle-only-v1',case:cfg.case,physical_source:cfg.revision,repository_source:cfg.observed_repository_revision,
    run:cfg.run,job:cfg.job_id,archive:{id:cfg.artifact_id,advertised_sha256:cfg.artifact_sha256,bytes:cfg.artifact_bytes},
    size:'D150',diameter_mm:150,height_mm:150*cycle.scale,scale_relative_to_H150:cycle.scale,C0_mm:cycle.C0_mm,
    signed_native_grid:[cycle.nr,cycle.nt,cycle.K,cycle.M],producer_declared_counts:{fixed:250,phase:74},
    direct_text_state_counts:{fixed:0,phase:74},directly_read_text_sha256:Object.fromEntries(entries.map(k=>[k,cfg.output_members[k].text_sha256])),
    original_run_git_blob:cfg.receipt_git_blob,official_run_receipt_bytes_read:0,independently_verified_zip:false,
    independently_read_npz_count:0,strict_nine_metric_two_quadrature_recomputed:false,stationarity_limit:g,
    cycle_gate_counts:counts,combo_order:['fine_stationarity','producer_global','producer_regional'],combinations:hist,
    max_native_projected_inf:larger,max_fine_projected_inf:finer,native_component_closure_max_J:closure,
    max_forward_return_absolute_difference:paired,peak_absolute_torque:{degree:peak.degree,branch:peak.branch,torque_Nm:peak.torque_Nm},
    reported_30deg_phase_well:{...Object.fromEntries(keys.map(k=>[k,well[k]])),fine_membrane_J:+r.membrane_J,
      fine_bending_J:+r.bending_J,fine_total_J:+r.shell_J,fine_projected_inf:+r.fine_residual,reported_x_sha256:r.x_sha256},
    phase_columns:cols,phase_rows:rows,complete_physical_case_accepted:false};
}

// node scripts/free_paths_D150_cycle_small_4f20805d.mjs PARAMETER_JSON OUTPUT_JSON
const [paramFile,out]=process.argv.slice(2);
if(!out)throw Error('Expected reception parameter JSON and output JSON');
const cfg=JSON.parse(readFileSync(paramFile));
const project=dirname(dirname(paramFile)),dir=join(project,dirname(cfg.receipt_path),'output'),inputs={};
for(const [name,v] of Object.entries(cfg.output_members)){
  if(!v.text_sha256)continue;
  if(v.bytes>=100000||!(/\.(json|csv)$/.test(name)))throw Error('Expected a small UTF-8 input');
  const raw=readFileSync(join(dir,name)),sha=createHash('sha256').update(raw).digest('hex');
  const blob=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
  if(raw.length!==v.bytes||sha!==v.text_sha256||blob!==v.git_blob_sha)throw Error('Changed source '+name);
  inputs[name]=raw.toString('utf8');
}
writeFileSync(out,JSON.stringify(reduceCycle(cfg,inputs),null,2)+'\n');
