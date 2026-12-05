import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
function receive(reg,raw,hash){
 function ensure(p,msg){if(!p)throw Error(msg);}
 const pick=(o,keys)=>Object.fromEntries(keys.filter(k=>k in o).map(k=>[k,o[k]]));
 const results={};
 for(const [label,rec] of Object.entries(reg)){
  function get(n,meta){
   const s=raw[label][n];ensure(typeof s==='string'&&unescape(encodeURIComponent(s)).length===meta.bytes&&hash(s)===meta.sha256,'Different actual bytes '+n);
   return JSON.parse(s);
  }
  const m=get('run.json',rec.manifest),docs={};
  ensure(m.run_id===rec.run&&m.case===rec.case&&m.source_sha===rec.source&&m.script_sha256===rec.producer&&m.solver_step==='failure'&&JSON.stringify(m.job)===JSON.stringify(rec.request),'Different job or solver outcome');
  for(const [n,h] of Object.entries(rec.members)){
   ensure(m.outputs[n].bytes===h.bytes&&m.outputs[n].sha256===h.sha256,'Different output record '+n);docs[n]=get(n,h);
  }
  const p=docs['source_path_progress.json'],err=docs['failure_execute.json'],count=Object.keys(p.nodes).length;
  let last=null;
  const nodes=[];
  ensure(err.error==='TimeoutError'&&p.physical_model.shape_dimension===639&&p.physical_model.allowed_shell+p.physical_model.spring_coordinates===(label==='FS'?632:635),'Different numerical parent');
  for(let i=0;i<count;i++){
   const stem=String(i).padStart(3,'0'),name='source_step_'+stem+'.json',s=docs[name],r=p.nodes[i],a=s.actual,c=p.candidates[i+'/'+r.selected],o=m.outputs[s.endpoint];
   ensure(s.index===i&&Math.abs(s.theta_deg-5*i)<1e-12&&s.stationary_on_fine_rule&&a.proper_pose&&a.constraint_residual<1e-7&&a.projected_inf<=2e-5&&s.selected_seed===r.selected&&
    c.completed&&s.endpoint==='path_objects/'+c.state&&s.detailed_sha256+'.json'===r.detail&&r.summary===rec.members[name].sha256+'.json'&&o.sha256+'.npz'===c.state&&
    o.npy_raw_payload_sha256['x.npy']===c.x_sha256&&o.npy_raw_payload_sha256['d.npy']===c.d_sha256&&c.x_sha256===a.x_sha256&&c.d_sha256===a.d_sha256&&
    (!last||s.source_predecessor===last.endpoint),'Unverified chronological node '+i);
   const row={index:i,theta_deg:s.theta_deg,endpoint:s.endpoint,predecessor:s.source_predecessor,classification:s.selected_spectrum_classification,observed:a};
   const read=docs['physical_'+stem+'.json'],ts=docs['node_time_'+stem+'.json'];
   if(read){ensure(read.index===i&&read.endpoint===s.endpoint,'Readback belongs to a different state');row.independent={sources:Object.fromEntries(Object.entries(read.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.projected_inf,changed_quantities:v.quantities?.above_two_percent}])),shape:read.shape,face:read.face.fine_envelope,face_grid:read.face.grid,sampling:Object.fromEntries(Object.entries(read.face.face_sampling).map(([k,v])=>[k,{passes:v.passes,failed:v.failed}])),spectrum:read.spectrum};}
   if(ts){ensure(ts.index===i&&ts.accepted_x===a.x_sha256&&ts.accepted_d===a.d_sha256,'Different timer endpoint');row.timing=pick(ts,['chronological_solve_seconds_this_attempt','readback_seconds']);}
   nodes.push(row);last=row;
  }
  const pending=Object.values(p.candidates).filter(x=>x.index===count);
  ensure(pending.length&&pending.every(c=>!c.completed&&m.outputs['path_objects/'+c.state].sha256+'.npz'===c.state&&
    c.seed_x===last.observed.x_sha256&&c.seed_d===last.observed.d_sha256),'Different unfinished iterate');
  const io={};
  for(const [k,v] of Object.entries(docs['fixed_geometry_cache.json']))io[k]=pick(v,['build_s','compressed_read_s','compressed_write_s','mapped_read_setup_s','compressed_bytes_read','compressed_hits','mapped_hits','builds']);
  results[label]={source:rec,model:p.physical_model,nodes,pending,cache_timing_s_and_bytes:io,budget:pick(err,['error','message'])};
 }
 return {scope:'Two measured first-loading histories on their own 639 shell coordinates. Ordinary stationary states have the original residual check. Independent source and surface readbacks and stability classifications are attached only where actually performed.',cases:results};
}
const base=fileURLToPath(new URL('..',import.meta.url));
const reg=JSON.parse(readFileSync(join(base,'parameters/contact_H060_fixed_sync_and_soft_free_measured_prefix_25_35_4f20805d.json'),'utf8'));
const raw={};
for(const [tag,rec] of Object.entries(reg)){
 const dir=join(base,rec.dir);raw[tag]={'run.json':readFileSync(join(dir,'run.json'),'utf8')};
 for(const n of Object.keys(rec.members))raw[tag][n]=readFileSync(join(dir,'output',n),'utf8');
}
const r=receive(reg,raw,s=>createHash('sha256').update(s).digest('hex'));
writeFileSync(process.argv[2]||join(base,'results/contact_H060_fixed_sync_and_soft_free_measured_prefix_25_35_4f20805d.json'),JSON.stringify(r,null,2)+'\n');
