// node this.mjs TASK_DIRECTORY REGISTRATION_JSON DESTINATION_JSON
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function extract(q,r,t,p,s){
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const ok=(b)=>{if(!b)throw Error('A registered source, load, field, derivative or spectrum differs')};
  ok(r.source_sha===q.head && r.case===q.case && r.run_id===q.run && r.solver_step==='success' &&
     r.script_sha256===q.producer && same(r.job,q.job));
  for(const [name,h] of Object.entries(q.members))ok(r.outputs[name].sha256===h);
  const z=t.final,a=s.spectrum;
  ok(t.stage==='complete' && t.full_allowed===q.dimension && t.endpoint===p.file &&
     t.endpoint_sha256===p.state_sha256 && q.members['field/'+p.file]===p.state_sha256 &&
     same(t.origin,p.origin) && t.origin.index===q.history.index && t.origin.direction===q.history.direction &&
     t.origin.theta_deg===q.history.degree && same(p.observed,z) && p.x_sha256===z.x_sha256 && p.d_sha256===z.d_sha256 &&
     same(s.owner,[z.x_sha256,z.d_sha256,z.operator_identity]) && a.dimension===q.dimension &&
     Object.entries(t.spectrum_head).every(([k,v])=>a[k]===v) && a.sorted_eigenvalues.length===q.dimension &&
     a.sorted_eigenvalues.every((v,i,l)=>Number.isFinite(v)&&(!i||v>=l[i-1])) && a.active_side_lowest===a.sorted_eigenvalues[0] &&
     q.members['field/spectrum.json']===t.spectrum_sha256 && t.face.grid[0]===48 && t.face.grid[1]===512);
  for(const [name,c] of Object.entries(t.gradient_arrays))ok(c.npz_sha256===q.members['field/'+c.path]);
  const sources={};
  for(const [name,axis] of Object.entries(t.source_axes)){
    ok(axis.actual.x_sha256===z.x_sha256 && axis.actual.d_sha256===z.d_sha256);
    sources[name]={stationary:axis.stationary,projected_inf:axis.actual.projected_inf,
                  shell_J:axis.actual.shell_J,total_potential_J:axis.actual.total_potential_J};
  }
  return {source:q,origin:t.origin,field:z,hand:t.hand,source_axes:sources,face:t.face,spectrum:t.spectrum_head,
          endpoint:t.endpoint,endpoint_sha256:t.endpoint_sha256,gradients:t.gradient_arrays,
          per_finger_world_force:t.per_finger_world_force||null,
          scope:q.name.includes('sync')?'One decreasing 105-degree fixed/synchronous equilibrium. Upper and lower moments are separate.':
               'One increasing 75-degree fixed/free equilibrium in M12. Its mid-surface strain still changes between the two radial sampling grids.'};
}
const [base,registration,out]=process.argv.slice(2);
if(!base||!registration||!out)throw Error('Pass the task directory, registration JSON and output JSON');
function read(path,h){
  const data=readFileSync(path);
  if(createHash('sha256').update(data).digest('hex')!==h)throw Error('Different source bytes '+path);
  return JSON.parse(data);
}
const values=JSON.parse(readFileSync(registration,'utf8')).map(q=>{
  const path=join(base,q.manifest),r=read(path,q.manifest_sha256);
  const member=k=>read(join(dirname(path),'output','field',k+'.json'),q.members['field/'+k+'.json']);
  return extract(q,r,member('terminal'),member('progress'),member('spectrum'));
});
mkdirSync(dirname(out),{recursive:true});
writeFileSync(out,JSON.stringify(values,null,2)+'\n');
