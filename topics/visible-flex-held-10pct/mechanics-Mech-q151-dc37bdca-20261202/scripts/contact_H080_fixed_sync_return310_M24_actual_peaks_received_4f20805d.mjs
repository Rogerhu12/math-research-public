import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function received(r,cmp,t,meta){
 const require=(a,m)=>{if(!a)throw Error(m);};
 require(r.case===meta.case&&String(r.run_id)===String(meta.run)&&r.solver_step==='success'&&r.script_sha256===meta.producer,'Different completed 310-degree run');
 require(cmp.stage==='complete'&&t.stage==='complete'&&cmp.terminal_sha256===r.outputs['field/terminal.json'].sha256&&t.spectrum_sha256===r.outputs['field/spectrum.json'].sha256,'Incomplete actual field');
 const o=t.final,e=t.endpoint_sha256,head=t.spectrum_head,f=t.face,hand=t.hand.fingers,v=t.finger_vectors.actual.fingers;
 require(r.outputs['field/'+t.endpoint].sha256===e&&cmp.endpoint_sha256===e&&t.full_allowed===3548&&head.dimension===3548&&cmp.old_spectrum.dimension===2972&&cmp.final.x_sha256===o.x_sha256&&t.origin.index===82,'Different material states');
 require(f.grid[0]===96&&f.grid[1]===512&&o.finger_travel_mm.every(a=>a===0)&&t.finger_vectors.checked&&v.length===2&&hand.length===2,'Different polar or finger fixture');
 const pair=hand.map((x,i)=>({finger:v[i].label,area_mm2:x.active_area_mm2,pressure_center:x.peak_material,current_skin_body_mm:x.current_skin_body_mm,peak_penalty_overlap_mm:x.peak_overlap_mm,opening_N:v[i].opening_axis_reaction_N,world_resultant_N:v[i].resultant_on_finger_world_N,magnitude_N:v[i].magnitude_N,integrated_pressure_N:v[i].integrated_normal_pressure_N,equivalent_active_disk_radius_mm:Math.sqrt(x.active_area_mm2/Math.PI),trial_radius_factor_five_mm:5*Math.sqrt(x.active_area_mm2/Math.PI)}));
 const hotspots={};
 for(const [k,point] of Object.entries(f.coordinates)){
  const offsets=pair.map(x=>{const p=x.pressure_center,angle=point.u_rad-p.u;return {finger:x.finger,delta_material_sigma:point.side*point.q-p.side*p.q,delta_material_u_rad:Math.atan2(Math.sin(angle),Math.cos(angle))};});
  hotspots[k]={point,pressure_center_offsets:offsets};
 }
 for(const [key,rec] of Object.entries(t.gradient_arrays))require(r.outputs['field/'+rec.path].sha256===rec.npz_sha256,'Different archived derivative '+key);
 return {source:meta,source_members:r.outputs['field/spectrum.json'],historical_controls:{thickness_mm:0.8,gap:'fixed',end:'sync',fixed_finger_travel_mm:[0,0],index:82,direction:'decreasing',theta_deg:310},source_field:t.final,restricted_spectrum_summary:head,full_spectrum_member:{path:'field/spectrum.json',...r.outputs['field/spectrum.json']},independent_source:cmp.source_axes,source_field_endpoint:{path:cmp.endpoint,sha256:e,x:o.x_sha256,d:o.d_sha256},same_chart_M20_to_M24:{prior:cmp.actual_parent,old_allowed:2972,new_allowed:3548,physical_quantities:cmp.physical_adjacent,upper_and_lower_torques:cmp.split_torques_adjacent,common_96x512_peak_comparison:cmp.same_96x512_envelope},current_face_sampling:cmp.current_face_sampling,current_face_envelope:f.envelope,pressure_and_resultants:pair,material_hotspots:hotspots,derivative_members:t.gradient_arrays,scope:'The reported minimum eigenvalue and classification are from the registered terminal summary. The full eigenvalue member is identified by its original archive SHA-256 and byte count. Material offsets are differences in the signed shoulder coordinate and wrapped angular coordinate. The two proposed radii use the measured active areas. Their physical coverage requires evaluating the current basis functions. All controlling face peaks retain a global sampling comparison.'};
}

const [task,registration,out]=process.argv.slice(2);
if(!out)throw Error('Expected task directory, registration JSON and destination JSON');
const q=JSON.parse(readFileSync(registration,'utf8'));
const docs={};
for(const [path,identity] of Object.entries(q.members)){
 const bytes=readFileSync(resolve(task,q.result_directory,path));
 if(bytes.length!==identity.bytes||createHash('sha256').update(bytes).digest('hex')!==identity.sha256)throw Error('Different source member '+path);
 docs[path]=JSON.parse(bytes.toString('utf8'));
}
writeFileSync(out,JSON.stringify(received(docs['run.json'],docs['output/comparison.json'],docs['output/field/terminal.json'],q),null,2)+'\n');
