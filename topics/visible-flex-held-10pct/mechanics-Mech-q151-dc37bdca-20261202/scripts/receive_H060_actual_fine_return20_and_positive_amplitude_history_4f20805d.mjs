/** Read the original measured states of the H150, 0.6 mm fine return. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(p,read,hash){
  const measures=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const fields=['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  function check(ok,why){if(!ok)throw Error(why);}
  function signed(item){const s=read(item.path);check(hash(s)===item.sha256,'Different source '+item.path);return s;}
  function rows(s){const lines=s.trimEnd().split(/\r?\n/);const keys=lines.shift().split(',');return lines.map(line=>{const vals=line.split(',');check(keys.length===vals.length,'Incomplete CSV row');return Object.fromEntries(keys.map((key,i)=>[key,['leg','document','document_sha256','source_stationarity_both'].includes(key)?vals[i]:Number(vals[i])]));});}
  function compare(pairs){
    const result={};
    for(const k of measures){
      let passed=0,over=0,zero=0,worst=0,maxRelative=0,peak;
      for(const [u,v] of pairs){const diff=Math.abs(u[k]-v[k]);if(v[k]===0)zero++;else{const rel=diff/Math.abs(v[k]);maxRelative=Math.max(maxRelative,rel);if(rel<=.02)passed++;else{over++;worst=Math.max(worst,diff);}}if(!peak||diff>peak.difference)peak={degree:v.degree,leg:u.leg,first:u[k],reference:v[k],difference:diff};}
      result[k]={relative_passed:passed,defined_above_2pct:over,zero_reference:zero,largest_absolute_outside_2pct:worst,maximum_defined_relative:maxRelative,largest_absolute:peak};
    }
    return {shared_control_count:pairs.length,quantities:result};
  }
  function work(r){return r.slice(1).reduce((v,t,i)=>v+(t.degree-r[i].degree)*Math.PI/180*(t.torque_Nm+r[i].torque_Nm)/2,0);}
  const fine=signed(p.fine),prior=signed(p.previous_fine),f=rows(fine),c=rows(signed(p.coarse));
  check(fine.startsWith(prior)&&rows(prior).length===90&&f.length===137&&c.length===73,'Wrong history extent');
  for(const [i,v] of f.entries())check(v.index===i&&v.degree===(i<=72?i*2.5:360-i*2.5)&&v.source_stationarity_both==='True','Unaccepted fine row '+i);
  const id=JSON.parse(signed(p.identity));check(id.contract===p.contract&&id.h_mm===.6&&id.expected_degrees.length===145,'Wrong physical control contract');
  const boundary=JSON.parse(signed(p.admitted)),trial=JSON.parse(signed(p.trials)).find(v=>v.actual_step&&v.KKT_pass);
  check(boundary.method.type==='true_same_control_descent'&&boundary.admitted.length===37&&trial.source_index===54&&trial.source_x===boundary.method.donor.x&&boundary.method.donor.point_sha256===f[54].document_sha256,'Missing actual returning-boundary descent');
  for(const label of ['G3','G5']){const a=trial.actual_step.sources[label];check(a.original_Armijo&&a.first_variation_Nmm<0&&a.delta_energy_Nmm<0&&a.original_residual>2e-5&&a.candidate_residual<2e-5,'Different line search or face gradient');}
  const newStates=f.slice(90).map(row=>{
    const doc=JSON.parse(signed({path:p.output+row.document,sha256:row.document_sha256}));check(doc.index===row.index&&doc.degree===row.degree&&doc.contract===p.contract&&doc.n_coeff===3009&&doc.h_mm===.6&&doc.source_stationarity_both&&doc.actual_previous_parent.document_sha256===f[row.index-1].document_sha256,'Different measured parent '+row.index);
    for(const rule of ['G3','G5']){const g=doc[rule+'_force'];check(g.x_sha256===doc.field.x_sha256&&g.contract===doc.node_contract&&doc[rule].stationarity_pass&&doc[rule].constraint_pose_pass,'Different force owner or KKT');}
    check(measures.every((key,i)=>doc.G5[fields[i]]===row[key]),'Different tabulated response');
    if(row.index<=126){const z=boundary.admitted[row.index-90];check(z.index===row.index&&z.degree===row.degree&&z.point_sha256===row.document_sha256&&z.x_sha256===doc.field.x_sha256&&z.x_sha256===trial.source_x,'Changed actual zero-face field');}
    return {index:row.index,degree:row.degree,x_sha256:doc.field.x_sha256,G3_inf:doc.G3.projected_inf,G5_inf:doc.G5.projected_inf,point_sha256:row.document_sha256};
  });
  const pd=JSON.parse(signed(p.pending)),cache=JSON.parse(signed(p.cache)),stop=JSON.parse(signed(p.limit));check(stop.status==='time_budget'&&pd.actual_previous_parent.document_sha256===f.at(-1).document_sha256&&pd.field.iteration===21&&pd.original.index===137&&pd.original.physical_degree===17.5&&cache.iteration===21&&cache.has_BFGS_inverse,'Different saved returning field');
  const last=pd.history.at(-1);check(last.iteration===21&&last.full_inf>2e-5&&last.retained_L1_inf<2e-5,'Different last available gradient');
  const same=[];for(const u of f.filter(x=>x.leg==='return')){const v=f.find(x=>x.leg==='out'&&x.degree===u.degree);check(v,'No first-visit angle');same.push([u,v]);}
  const shared=[];for(const u of c){const v=f.find(x=>x.leg===u.leg&&x.degree===u.degree);if(v)shared.push([u,v]);}
  const lastAccepted=f.at(-1),first=f[127];const peak=(r,key)=>r.reduce((a,b)=>Math.abs(a[key])>=Math.abs(b[key])?a:b);
  return {schema:'q151-free-H150-h060-actual-fine-return20-v1',source:p.run,measurements:{fine_csv:p.fine,previous_fine:p.previous_fine,coarse_csv:p.coarse,original_manifest:p.manifest},checked_prior_rows:90,accepted_controls:137,complete_cycle:false,latest_return:{index:lastAccepted.index,degree:lastAccepted.degree,values:Object.fromEntries(measures.map(k=>[k,lastAccepted[k]]))},new_controls:newStates,
    zero_face:{original_stalled_document:boundary.method.stopped_document,accepted_donor:boundary.method.donor,actual_step:trial.actual_step,control_count:37,first:boundary.admitted[0],last:boundary.admitted.at(-1),return_positive_again:{degree:first.degree,C_mm:first.C_mm,point:first.document_sha256},new_deformed_spectra:0},
    coarse_fine_same_leg:compare(shared),fine_return_against_own_loading:compare(same),
    full_loading_peak_responses:Object.fromEntries(measures.map(k=>{const a=peak(c.filter(x=>x.leg==='out'),k),b=peak(f.filter(x=>x.leg==='out'),k);return [k,{coarse_degree:a.degree,coarse:a[k],fine_degree:b.degree,fine:b[k],relative:b[k]===0?null:Math.abs(a[k]-b[k])/Math.abs(b[k])}];})),
    signed_torque_trapezoids_J:{loading_to180:work(f.slice(0,73)),partial_return180_to20:work(f.slice(72)),open_0_to180_to20:work(f)},
    unfinished:{index:137,degree:17.5,original_parent:pd.actual_previous_parent,field:pd.field,iteration:last,cache:cache.array,has_BFGS_inverse:cache.has_BFGS_inverse,source:stop},
    scope:'Fixed H150 0.6 mm free-shell Cartesian and F5 material space. Measured fine return through 20 degrees. The 2.5-degree path still has eight controls to reach zero.'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(root,path),'utf8');
const hash=raw=>createHash('sha256').update(raw).digest('hex');
const req=JSON.parse(read('parameters/H060_actual_fine_return20_and_positive_amplitude_history_4f20805d.json'));
const body=readFileSync(join(root,req.manifest.path));
const oid=createHash('sha1').update('blob '+body.length+'\0').update(body).digest('hex');
if(oid!==req.manifest.git_blob||body.length!==req.manifest.bytes)throw Error('Different published manifest');
const manifest=JSON.parse(body),progress=JSON.parse(read(req.pending.path));
if(manifest.source_sha!==req.run.source_commit||manifest.outputs[progress.field.member].sha256!==progress.field.npz_sha256)throw Error('Different source or pending array');
const result=receive(req,read,hash);
writeFileSync(join(root,'results/source_receipts/H060_actual_fine_return20_and_positive_amplitude_history_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
