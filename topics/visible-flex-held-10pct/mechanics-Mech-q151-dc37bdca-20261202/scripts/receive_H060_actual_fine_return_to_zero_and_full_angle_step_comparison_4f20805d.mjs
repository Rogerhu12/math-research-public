import {createHash} from 'node:crypto';
import {readFileSync,existsSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(p,read,hash){
  function check(ok,reason){if(!ok)throw Error(reason);}
  function source(n){const s=read(n),m=p.inputs[n];check(m&&s.length===m.bytes&&hash(s)===m.sha256,'Different source '+n);return s;}
  function csv(s){const lines=s.trimEnd().split(/\r?\n/),keys=lines.shift().split(',');return lines.map(l=>{const a=l.split(',');check(a.length===keys.length,'Incomplete CSV row');return Object.fromEntries(keys.map((k,i)=>[k,['leg','source_stationarity_both','document','document_sha256'].includes(k)?a[i]:Number(a[i])]));});}
  const cols=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const physical=['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const prior=JSON.parse(source(p.prior)),prev=source(prior.measurements.fine_csv.path),coarse=csv(source(prior.measurements.coarse_csv.path));
  const fineText=source(p.output+'phase_history.csv'),fine=csv(fineText),fig=JSON.parse(source(p.output+'phase_history_figures/figures.json'));
  check(fineText.startsWith(prev)&&prior.accepted_controls===137&&!prior.complete_cycle&&fine.length===145&&coarse.length===73,'Different history length or prefix');
  check(Number(fig.run_id)===p.run_id&&fig.source_commit===p.source_commit&&fig.csv_sha256===hash(fineText)&&fig.full_control_history_complete&&fig.source_stationarity_both_for_plotted_rows&&fig.actual_documents.length===145&&fig.actual_return_pairs===72,'Different completed plot input');
  function validateRows(rows,n){for(const [i,v] of rows.entries())check(v.index===i&&v.degree===(i<=n?180*i/n:360-180*i/n)&&v.leg===(i<=n?'out':'return')&&v.source_stationarity_both==='True','Wrong chronological row '+i);}
  validateRows(fine,72);validateRows(coarse,36);
  const cache=JSON.parse(source(p.output+'points/cycle_137/corrector_resume_cache_use.json'));
  check(cache.requested_owner.physical_state_sha256===prior.unfinished.field.x_sha256&&cache.requested_owner.actual_previous_parent.document_sha256===fine[136].document_sha256&&prior.unfinished.field.iteration===21,'Different interrupted iterate');
  const tail=[];
  for(const row of fine.slice(137)){
    const str=source(p.output+row.document),doc=JSON.parse(str),last=fig.actual_documents[row.index-1],here=fig.actual_documents[row.index];
    check(hash(str)===row.document_sha256&&here.document_sha256===row.document_sha256&&here.x_sha256===doc.field.x_sha256&&doc.contract===fig.contract&&doc.n_coeff===3009&&doc.h_mm===.6&&doc.source_stationarity_both&&doc.index===row.index&&doc.degree===row.degree&&doc.control.target_mm===null&&!doc.uncomputed_tail_reused,'Different current fixed material source');
    check(doc.actual_previous_parent.document_sha256===last.document_sha256&&doc.actual_previous_parent.node_contract===last.node_contract&&doc.actual_previous_parent.field.x_sha256===last.x_sha256,'Different returning predecessor');
    for(const rule of ['G3','G5']){const force=doc[rule+'_force'],v=doc[rule];check(force.contract===doc.node_contract&&force.x_sha256===doc.field.x_sha256&&v.stationarity_pass&&v.constraint_pose_pass&&v.min_area_ratio>0&&v.registration_min_eigen_mm2>0&&v.projected_inf<=2e-5&&v.old_L1_reference_projected_inf<=2e-5,'Different returned source or gradient');}
    check(cols.every((k,i)=>doc.G5[physical[i]]===row[k]),'Changed G5 curve response');
    let transport=false;
    if(row.index>=138&&row.index<=143){const t=JSON.parse(source(p.output+'points/cycle_'+row.index+'/return_edge_result.json'));check(t.actual_document_sha256===row.document_sha256&&t.node_contract===doc.node_contract&&t.projected_start_sha256===t.actual_field.x_sha256&&t.actual_field.x_sha256===doc.field.x_sha256&&doc.field.iteration===0&&t.actual_previous_parent.document_sha256===last.document_sha256&&t.both_sources,'Different measured chronological transport');transport=true;}
    tail.push({index:row.index,degree:row.degree,incoming_x:last.x_sha256,x:doc.field.x_sha256,point_sha256:row.document_sha256,numeric_iteration:doc.field.iteration,accepted_at_transported_initial_field:transport,G3_inf:doc.G3.projected_inf,G5_inf:doc.G5.projected_inf,retained_G3_inf:doc.G3.old_L1_reference_projected_inf,retained_G5_inf:doc.G5.old_L1_reference_projected_inf});
  }
  function comparison(pairs){const result={};for(const k of cols){const n={passed:0,above:0,zero_reference:0,worst_absolute_above:0,worst_absolute:0,worst_absolute_zero_reference:0};for(const [a,b] of pairs){const delta=Math.abs(a[k]-b[k]);n.worst_absolute=Math.max(n.worst_absolute,delta);if(b[k]===0){n.zero_reference++;n.worst_absolute_zero_reference=Math.max(n.worst_absolute_zero_reference,delta);}else if(delta/Math.abs(b[k])<=.02)n.passed++;else{n.above++;n.worst_absolute_above=Math.max(n.worst_absolute_above,delta);}}result[k]=n;}return result;}
  function work(a){let sum=0;for(let i=1;i<a.length;i++)sum+=.5*(a[i-1].torque_Nm+a[i].torque_Nm)*(a[i].degree-a[i-1].degree)*Math.PI/180;return sum;}
  const coarseFine=coarse.map((c,i)=>{const f=fine[2*i];check(f.degree===c.degree&&f.leg===c.leg,'Different comparison control');return [c,f];});
  const returnLoad=fine.slice(73).map((u,i)=>{const v=fine[71-i];check(u.degree===v.degree,'Different same-angle pair');return [u,v];});
  const peaks=Object.fromEntries(cols.map(k=>{const peak=arr=>arr.reduce((v,n)=>Math.abs(n[k])>Math.abs(v[k])?n:v);const c=peak(coarse),f=peak(fine);return [k,{coarse:c[k],coarse_degree:c.degree,coarse_leg:c.leg,fine:f[k],fine_degree:f.degree,fine_leg:f.leg,relative_to_abs_fine:Math.abs(c[k]-f[k])/Math.abs(f[k])}];}));
  const last=fine.at(-1),wf=work(fine),wc=work(coarse);
  check(Math.abs(wf-fig.cycle_work.trapezoidal_net_J)<1e-14,'Different signed torque integration');
  return {source:{run:p.run_id,job:p.job_id,receipt_commit:p.receipt_commit,source_commit:p.source_commit,artifact:p.archive,artifact_bytes:p.archive_bytes,archive_sha256:p.archive_sha256,manifest:p.manifest},
    controls:{source_csv:p.output+'phase_history.csv',csv_sha256:fig.csv_sha256,records:145,actual_accepted_before_this_job:137,original_entry_count:3009,full_first_return:true,return_pairs:returnLoad.length,new_controls:tail},
    resumed_first:{iteration:21,x:prior.unfinished.field.x_sha256,force_cache_used:cache.restored_source_gradient,inverse_cache_used:cache.restored_BFGS_inverse,cache_reason:cache.cache_miss},
    final_return:{C_over_C0:last.C_over_C0,...Object.fromEntries(cols.map(k=>[k,last[k]])),field_sha256:tail.at(-1).x},
    coarse_fine_same_leg_and_angle:comparison(coarseFine),fine_return_and_own_outgoing:comparison(returnLoad),angular_peak_comparisons:peaks,
    work_J:{fine_loading:work(fine.slice(0,73)),fine_unloading:work(fine.slice(72)),fine_net:wf,coarse_net:wc,absolute_fine_cycle_work:fig.cycle_work.trapezoidal_absolute_cycle_work_J,fine_net_to_peak_stored:wf/peaks.total_J.fine},
    output_figures:fig.figures,scope:'H150, 0.6 mm, canonical fixed F5 dictionary. Amplitude was free and nonnegative. The loading and returning controls use chronological predecessors. The two angular step sizes are compared at the same leg and control. The integrated work is the sampled signed torque trapezoid. Near-zero relative exceptions retain their absolute differences. This computation did not obtain a complete deformed spectrum at every angle.'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=n=>readFileSync(join(root,n),'utf8');
const hash=t=>createHash('sha256').update(t).digest('hex');
const p=JSON.parse(read('parameters/H060_actual_fine_return_to_zero_and_full_angle_step_comparison_4f20805d.json'));
const path=join(root,p.manifest.path);
const buffer=existsSync(path)?readFileSync(path):execFileSync('git',['cat-file','blob',p.manifest.git_oid],{cwd:root,maxBuffer:2**20});
const oid=createHash('sha1').update('blob '+buffer.length+'\0').update(buffer).digest('hex');
if(oid!==p.manifest.git_oid||buffer.length!==p.manifest.bytes)throw Error('Different manifest');
const m=JSON.parse(buffer);
if(m.source_sha!==p.source_commit||Number(m.run_id)!==p.run_id||m.solver_step!=='success')throw Error('Different run');
for(const [name,v] of Object.entries(p.inputs))if(name.startsWith(p.output)&&m.outputs[name.slice(p.output.length)].sha256!==v.sha256)throw Error(name);
for(let i=137;i<=144;i++){const r=JSON.parse(read(p.output+'points/cycle_'+i+'/point_result.json'));const out=m.outputs;if(out[r.field.member].npy_raw_payload_sha256['x.npy']!==r.field.x_sha256||out[r.field.member].sha256!==r.field.npz_sha256)throw Error('Wrong field '+i);for(const rule of ['G3','G5']){const a=r[rule+'_force'];if(out[a.member].sha256!==a.npz_sha256||!Object.values(out[a.member].npy_raw_payload_sha256).includes(a.g_payload_sha256))throw Error('Wrong gradient '+i);}}
process.stdout.write(JSON.stringify(receive(p,read,hash),null,2)+'\n');
