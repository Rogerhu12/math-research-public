// node this.mjs TASK_DIRECTORY REGISTRATION_JSON DESTINATION_JSON
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function collect(reg,rows,adjacent,old){
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const check=x=>{if(!x)throw Error('A registered physical state, source vector or comparison differs')};
  const diff=(a,b)=>({coarse:a,fine:b,absolute:Math.abs(a-b),relative_to_fine:b!==0?Math.abs(a-b)/Math.abs(b):null});
  const points=rows.map(([r,t,p,s],i)=>{
    const q=reg.fields[i],f=t.final,sp=s.spectrum;
    check(r.run_id===q.run && r.source_sha===q.source_sha && r.case===q.case && r.script_sha256===q.producer &&
          r.solver_step==='success' && same(q.job,r.job));
    for(const [path,h] of Object.entries(q.members))check(r.outputs[path].sha256===h);
    check(t.stage==='complete' && t.full_allowed===q.allowed && sp.dimension===q.allowed && t.origin.index===q.index &&
          t.origin.theta_deg===q.theta && f.source_rule===q.source_rule && t.origin.index<72 &&
          same(p.origin,t.origin)&&same(p.observed,f)&&t.endpoint===p.file&&t.endpoint_sha256===p.state_sha256&&
          t.endpoint_sha256===q.members['field/'+t.endpoint]&&same(s.owner,[f.x_sha256,f.d_sha256,f.operator_identity])&&
          p.x_sha256===f.x_sha256&&p.d_sha256===f.d_sha256&&same(t.face.grid,[48,512])&&
          t.spectrum_sha256===q.members['field/spectrum.json']&&sp.sorted_eigenvalues.length===q.allowed&&
          sp.active_side_lowest===sp.sorted_eigenvalues[0]&&sp.sorted_eigenvalues.every((v,k,a)=>Number.isFinite(v)&&(!k||v>=a[k-1]))&&
          Object.entries(t.spectrum_head).every(([k,v])=>sp[k]===v));
    const axes={};
    for(const [key,axis] of Object.entries(t.source_axes)){
      const ob=axis.actual;
      check(ob.x_sha256===f.x_sha256&&ob.d_sha256===f.d_sha256&&ob.source_rule===key);
      if(axis.shell_gradient)check(r.outputs['field/independent/'+key+'/'+axis.shell_gradient.path].sha256===axis.shell_gradient.npz_sha256);
      axes[key]={stationary:axis.stationary,residual:ob.projected_inf,physical_shell_gradient:axis.shell_gradient||null};
    }
    for(const [key,v] of Object.entries(t.gradient_arrays))check(q.members['field/'+v.path]===v.npz_sha256);
    return {source:q,actual:f,endpoint:t.endpoint,endpoint_sha256:t.endpoint_sha256,gradients:t.gradient_arrays,hand:t.hand,
            world_force:t.per_finger_world_force||null,source_axes:axes,face:t.face,spectrum:t.spectrum_head};
  });
  const m8=points[0],m12=old.find(x=>x.source.name==='h040_fixed_free_out75_M12'),soft=points[1];
  check(m12.source.id===15908582130&&m12.origin.index===15&&same(m12.face.grid,m8.face.grid)&&
        m12.spectrum.dimension===1821&&m12.field.source_rule===m8.actual.source_rule&&
        same(m12.source.contact,reg.fields[0].contact)&&m8.actual.finger_travel_mm.every(x=>x===0)&&
        m12.field.finger_travel_mm.every(x=>x===0));
  const mcheck={};
  for(const k of ['membrane_J','bending_J','shell_J','contact_J','total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio'])
    mcheck[k]=diff(m8.actual[k],m12.field[k]);
  for(let j=0;j<2;j++)mcheck['opening_force_N_'+j]=diff(m8.actual.finger_N[j],m12.field.finger_N[j]);
  const faces={};
  for(const k of Object.keys(m8.face.envelope))faces[k]=diff(m8.face.envelope[k],m12.face.envelope[k]);
  check(same(adjacent.final,soft.actual)&&same(adjacent.matched_grid,soft.face.grid)&&
        adjacent.terminal_sha256===reg.fields[1].members['field/terminal.json']&&
        adjacent.parent_512.source_rule==='g5t512'&&soft.actual.source_rule==='g5t1024');
  return {points,held75_displacement_space:{coarse_M:8,fine_M:12,K:24,phase_columns:27,fine_source:reg.old_75,
        fine_x:m12.field.x_sha256,fine_d:m12.field.d_sha256,scalars:mcheck,common_face_grid:m8.face.grid,common_face_differences:faces,
        fine_radial_peak_status:m12.face.radial,scope:'Adjacent azimuthal spaces at the actual outgoing 75 degree equilibria. The M12 mid-surface radial sampling difference remains separate.'},
      held270_source_angle:{actual_parent_512:adjacent.parent_512,matched_grid:adjacent.matched_grid,quantities:adjacent.angular_quantities_512_to_1024,
      faces:adjacent.angular_face_512_to_1024,source_axes:soft.source_axes,classification:adjacent.classification,
      scope:'One outgoing 270 degree compliant/free equilibrium, with 36 pressure-patch directions and two spring coordinates. All listed 512/1024 field comparisons retain the same displacement space.'}};
}
const [base,registration,out]=process.argv.slice(2);
if(!base||!registration||!out)throw Error('Pass the task directory, registration JSON and output JSON');
function read(path,h){
 const data=readFileSync(path);if(createHash('sha256').update(data).digest('hex')!==h)throw Error('Different bytes '+path);return JSON.parse(data);
}
const q=JSON.parse(readFileSync(registration,'utf8'));let adjacent;
const cases=q.fields.map(v=>{
 const path=join(base,v.manifest),r=read(path,v.manifest_sha256);
 const member=k=>read(join(dirname(path),'output',k),v.members[k]);
 if(v.members['angular_summary.json'])adjacent=member('angular_summary.json');
 return [r,member('field/terminal.json'),member('field/progress.json'),member('field/spectrum.json')];
});
const product=collect(q,cases,adjacent,read(join(base,q.old_75.path),q.old_75.sha256));
mkdirSync(dirname(out),{recursive:true});writeFileSync(out,JSON.stringify(product,null,2)+'\n');
