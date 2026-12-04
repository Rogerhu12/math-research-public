import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';

function receive(r, load, hash) {
  const [run,attempt,caseName]=r.producer.split('/');
  const raw=load('run.json'), manifest=JSON.parse(raw);
  function check(ok, note) { if (!ok) throw new Error(note); }
  check(hash(raw)===r.manifest_sha256 && String(manifest.run_id)===run && manifest.attempt===attempt &&
    manifest.source_sha===r.source_sha && manifest.case===caseName && manifest.script_sha256===r.entry_sha256 &&
    manifest.solver_step==='success','Different continuation producer');
  function get(name) {
    const text=load('output/'+name);
    check(hash(text)===manifest.outputs[name].sha256,'Different signed terminal record '+name);
    return JSON.parse(text);
  }
  const source=get('source.json'), budget=get('incomplete.json'), fields={};
  check(source.size===r.size && source.h_mm===r.h_mm && source.scale===1 && budget.status==='time_budget' &&
    source.new_accepted_common_zero_equilibrium_solves===0 && source.actual_common.complete_G5_source_blocks===556 &&
    !Object.keys(manifest.outputs).some(n=>n.startsWith('G5/')||n.endsWith('/connection.json')||n==='terminal_connections.json'),
    'Different actual budget, restraints or completed connections');
  for (const [name,incoming] of Object.entries(source.incoming)) {
    const degree=Number(name.split('-a').at(-1).split('-')[0]);
    const member='points/a'+degree+'/progress.json';
    if (!manifest.outputs[member]) {
      check(r.unstarted_degrees.includes(degree),'Missing measured history');
      fields[degree]={degree,incoming:incoming.field,started:false}; continue;
    }
    const doc=get(member), field=doc.field, w=doc.sample_witness, last=doc.history.at(-1);
    const file=manifest.outputs[field.member];
    check(doc.actual_history_angle_deg===degree && doc.original.x_sha256===incoming.field.x_sha256 &&
      doc.original.npz_sha256===incoming.field.npz_sha256 &&
      doc.actual_previous_parent.x_sha256===incoming.field.x_sha256 && doc.actual_previous_parent.npz_sha256===incoming.field.npz_sha256 &&
      file.sha256===field.npz_sha256 && file.npy_raw_payload_sha256['x.npy']===field.x_sha256 &&
      w.x_sha256===field.x_sha256 && w.sha256===manifest.outputs[w.file].sha256 && last.iteration===field.iteration,
      'Different signed predecessor or latest field');
    const done=r.completed_G3_degrees.includes(degree);
    if (done) check(doc.status==='G3_assessed' && doc.G3_valid && doc.G3.stationarity_pass &&
      Math.max(last.full_inf,last.retained_L1_inf)<=doc.G3.stationarity_gate && doc.G3.constraint_pose_pass &&
      manifest.outputs['points/a'+degree+'/G3_force.npz'],'Invalid accepted G3');
    else check(degree===r.partial_degree && doc.status==='correcting' && field.iteration===r.partial_step,'Unexpected partial state');
    fields[degree]={degree,incoming:incoming.field,state:field,material_witness:w,progress_sha256:manifest.outputs[member].sha256,
      status:doc.status,G3_qualified:done,last_source_iteration:last};
  }
  check(Object.keys(fields).length===5,'Wrong number of histories');
  const job={...manifest.job,args:[...manifest.job.args]}, i=job.args.indexOf('--resume');
  check(job.name===caseName && i>=0 && job.args.lastIndexOf('--resume')===i && job.args[i+1]===r.restored_previous &&
    job.args[job.args.indexOf('--plan')+1]===r.original_plan && job.args[job.args.indexOf('--plan-sha')+1]===r.plan_sha256,
    'Wrong previous resume or numerical parameters');
  job.name=r.new_name; job.args[i+1]=r.producer;
  return {job:{jobs:[job]},receipt:{producer:r,status:budget,source_contract:source.contract,
    measured_own_zero:source.actual_common,latest_terminal_G3:fields,completed_terminal_G5:0,verified_terminal_connections:0,
    preserved_positive_fields:120,original_common_zero_reoptimized:false}};
}
const [project, registration, receiptPath, jobPath]=process.argv.slice(2);
if(!project||!registration||!receiptPath||!jobPath) throw new Error('Usage: node receive.mjs <project-root> <registration> <receipt-output> <job-output>');
const p=JSON.parse(readFileSync(resolve(project,registration),'utf8'));
const [run,attempt,caseName]=p.producer.split('/');
const out=receive(p,name=>readFileSync(resolve(project,'results/runs',run,'extension-'+attempt+'-'+caseName,name),'utf8'),
  text=>createHash('sha256').update(text,'utf8').digest('hex'));
writeFileSync(receiptPath,JSON.stringify(out.receipt,null,2)+'\n');
writeFileSync(jobPath,JSON.stringify(out.job,null,2)+'\n');
