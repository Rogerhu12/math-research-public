// node this.mjs TASK_DIRECTORY REGISTRATION_JSON DESTINATION_JSON
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function receive(reg,rows) {
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const requireMatch=(test,what)=>{if(!test)throw Error('Source mismatch in '+what)};
  return reg.fields.map((source,i)=>{
    const [run,summary,terminal,pointer,spectrum]=rows[i],f=terminal.final,sp=spectrum.spectrum;
    requireMatch(run.solver_step==='success'&&run.run_id===source.run&&run.case===source.case&&
      run.source_sha===source.source_sha&&run.script_sha256===source.producer&&same(run.job,source.job),'producer');
    for(const [path,h] of Object.entries(source.members))requireMatch(run.outputs[path].sha256===h,path);
    requireMatch(terminal.stage==='complete'&&summary.stage==='complete'&&same(f,summary.final)&&same(f,pointer.observed)&&
      summary.terminal_sha256===source.members['field/terminal.json']&&terminal.spectrum_sha256===source.members['field/spectrum.json']&&
      terminal.endpoint===pointer.file&&terminal.endpoint_sha256===pointer.state_sha256&&
      terminal.endpoint_sha256===source.members['field/'+terminal.endpoint]&&terminal.origin.index===source.index&&
      terminal.origin.theta_deg===source.angle_deg&&same(pointer.origin,terminal.origin)&&terminal.operator===f.operator_identity&&
      f.x_sha256===pointer.x_sha256&&f.d_sha256===pointer.d_sha256&&f.proper_pose&&f.constraint_residual<1e-7&&
      f.source_rule==='g5t512'&&same(f.finger_travel_mm,[0,0]),'loaded field');
    requireMatch(f.projected_inf<=2e-5&&terminal.full_allowed===source.allowed&&sp.dimension===source.allowed&&
      same(spectrum.owner,[f.x_sha256,f.d_sha256,f.operator_identity])&&sp.sorted_eigenvalues.length===source.allowed&&
      sp.sorted_eigenvalues.every((v,i,a)=>Number.isFinite(v)&&(i===0||v>=a[i-1]))&&
      sp.sorted_eigenvalues[0]===sp.active_side_lowest&&Object.entries(terminal.spectrum_head).every(([k,v])=>sp[k]===v),'spectrum');
    for(const [k,v] of Object.entries(terminal.gradient_arrays))
      requireMatch(source.members['field/'+v.path]===v.npz_sha256,k);
    const vectors=summary.final_vectors || summary.vectors || terminal.finger_vectors.actual;
    requireMatch(vectors.x_sha256===f.x_sha256&&vectors.d_sha256===f.d_sha256&&
      vectors.fingers.every((s,j)=>Math.abs(s.opening_axis_reaction_N-f.finger_N[j])<2e-8&&
        Math.abs(Math.hypot(...s.resultant_on_finger_world_N)-s.magnitude_N)<2e-8),'finger resultants');
    const independent={};
    for(const [k,ax] of Object.entries(terminal.source_axes)){
      const a=ax.actual;
      requireMatch(a.x_sha256===f.x_sha256&&a.d_sha256===f.d_sha256&&a.source_rule===k&&ax.stationary===(a.projected_inf<=2e-5),'independent source '+k);
      if(ax.shell_gradient)requireMatch(source.members['field/independent/'+k+'/'+ax.shell_gradient.path]===ax.shell_gradient.npz_sha256,k);
      independent[k]={stationary:ax.stationary,projected_inf:a.projected_inf,shell_J:a.shell_J,full_shell_gradient:ax.shell_gradient||null};
    }
    const scalars=summary.old_to_new||summary.held_quantities||summary.adjacent;
    const faces=summary.matched_face||summary.same_96_by_512||summary.adjacent_faces;
    const previous=summary.old || summary.original || null;
    return {source,history:source.index>72?'decreasing':'increasing',field:f,origin:terminal.origin,
      endpoint:'field/'+terminal.endpoint,endpoint_sha256:terminal.endpoint_sha256,gradients:terminal.gradient_arrays,
      fingers:vectors.fingers,force_on_both_fingers_world_N:vectors.force_on_both_fingers_world_N,
      finger_geometry:terminal.hand.fingers,family_fit:terminal.hand.fit,independent_sources:independent,
      face_grid:terminal.face.grid,face:terminal.face.envelope,locations:terminal.face.coordinates,
      surface_grid_sampling:{radial:terminal.face.radial,angular:terminal.face.angular},
      adjacent_scalars:scalars,adjacent_faces:faces,pad_quantities:summary.finger_comparison||null,
      previous_field:previous,twice_penalty_at_same_field:summary.twice_penalty_same_field||null,
      spectrum:terminal.spectrum_head,classification:terminal.effective_classification||terminal.spectrum_head.classification};
  });
}
const [base,regpath,out]=process.argv.slice(2);
if(!base||!regpath||!out)throw Error('Pass the task directory, registration and output path');
const reg=JSON.parse(readFileSync(regpath,'utf8'));
function read(path,h){
 const data=readFileSync(path);if(createHash('sha256').update(data).digest('hex')!==h)throw Error('Different bytes '+path);
 return JSON.parse(data);
}
const rows=reg.fields.map(q=>{
 const m=join(base,q.manifest);return [read(m,q.manifest_sha256),...[q.summary,'field/terminal.json','field/progress.json','field/spectrum.json'].map(
   k=>read(join(dirname(m),'output',k),q.members[k]))];
});
mkdirSync(dirname(out),{recursive:true});
writeFileSync(out,JSON.stringify(receive(reg,rows),null,2)+'\n');
