import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
export function receive(reg,read){
  const readChecked=(name,sha)=>{const b=read(name);if(createHash('sha256').update(b).digest('hex')!==sha)throw Error('Different member '+name);return JSON.parse(b);};
  const run=readChecked('run.json',reg.receipt_sha256);
  if(run.script_sha256!==reg.producer||run.case!==reg.case||run.source_sha!==reg.source_sha||run.run_id!==reg.run||run.solver_step!=='success')throw Error('Different source');
  const get=path=>{
    const r=reg.members[path];
    if(r.sha256!==run.outputs[path].sha256||r.bytes!==run.outputs[path].bytes)throw Error('Different release member '+path);
    return readChecked('output/'+path,r.sha256);
  };
  const s=get('releases.json'),out={};
  for(const name of ['waist']){
    const t=s.releases[name],dir='release_source/126-'+name+'/',p=get(dir+'progress.json');
    const n=632;
    if(t.upper_gauge_rows!==6||t.lower_yaw_rows!==1||!t.retained_lower_yaw||p.origin.parent_index!==126||p.origin.theta_deg!==90||
       t.final.finger_N.length||t.final.finger_travel_mm.length||t.final.contact_J!==0||t.final.finger_J!==0)throw Error('Different released controls');
    if(t.progress_sha256!==reg.members[dir+'progress.json'].sha256||!t.complete||!p.complete||!p.stationary||
       t.final.x_sha256!==p.observed.x_sha256||t.final.extra_sha256!==p.observed.extra_sha256||
       p.origin.parent_endpoint!==s.parent||p.origin.physical.held_operator!==s.held_operator||
       t.allowed_dimension!==n||p.attempts[p.chosen].state!==t.endpoint||p.attempts[p.chosen].spectrum.dimension!==n)throw Error('Different terminal release owner');
    const attempts={};
    for(const [key,a] of Object.entries(p.attempts)){
      const rec=reg.members[dir+a.state];
      if(!rec||run.outputs[dir+a.state].sha256!==rec.sha256||run.outputs[dir+a.state].npy_raw_payload_sha256['x.npy']!==a.x_sha256||run.outputs[dir+a.state].npy_raw_payload_sha256['extra.npy']!==a.extra_sha256||a.state!==rec.sha256+'.npz'||a.x_sha256!==a.final.x_sha256||a.extra_sha256!==a.final.extra_sha256)throw Error('Different candidate '+key);
      if(a.lowest_mode&&reg.members[dir+a.lowest_mode].sha256+'.npz'!==a.lowest_mode)throw Error('Different released mode '+key);
      attempts[key]={actual_state_sha256:rec.sha256,x:a.x_sha256,extra:a.extra_sha256,energy_J:a.final.total_potential_J,
        shell_J:a.final.shell_J,contact_J:a.final.contact_J,springs_J:a.final.finger_J,rho:a.final.amplitude_ratio,
        force_N:a.final.finger_N,travel_mm:a.final.finger_travel_mm,translation_mm:a.final.pose_translation_mm,
        rotation_vector_rad:a.final.pose_rotation_rad,projected_inf:a.projected_inf,active_nodes:a.final.fingers.map(f=>f.active_nodes),
        spectrum:a.spectrum?{dimension:a.spectrum.dimension,classification:a.spectrum.classification,tolerance:a.spectrum.tolerance,
          first_eight:a.spectrum.complete_eigenvalues.slice(0,8),negative:a.spectrum.complete_eigenvalues.filter(v=>v < -a.spectrum.tolerance).length,
          inside_zero_band:a.spectrum.complete_eigenvalues.filter(v=>Math.abs(v)<=a.spectrum.tolerance).length}:null};
    }
    out[name]={initial:t.initial,origin:p.origin,chosen:p.chosen,attempts,terminal:t.final,shape:t.shape,common_face_grid:t.grid,common_strain:t.face_peaks,
      independent_sources:Object.fromEntries(Object.entries(t.source_axes).map(([k,r])=>[k,{rule:r.rule,projected_inf:r.projected_inf,stationary:r.stationary,
          above_two_percent:r.observables.above_two_percent}])),face_comparisons:{radial:p.radial_faces,angular:p.angular_faces},pose_orbit:t.pose_orbit};
  }
  return {source:reg,held:{source:s.held,operator:s.held_operator,endpoint:s.parent,spectrum:s.held_spectrum,observed:s.held_source},releases:out,
    scope:'Waist release from the independently attained synchronous return-90 held field. Both fingertip terms are removed and seven polar controls remain. The path from natural A and release of the polar grip are separate observations.'};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  const [q,folder,out]=process.argv.slice(2);writeFileSync(out,JSON.stringify(receive(JSON.parse(readFileSync(q)),n=>readFileSync(join(folder,n))),null,2)+'\n');
}
