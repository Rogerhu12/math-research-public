/** node scripts/contact_received_fixed_penalty_field_4f20805d.mjs ENGINEERING_ROOT REGISTERED_M_PLAN [OUTPUT] */
import {readFileSync,writeFileSync} from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
const [root,planFile,out]=process.argv.slice(2);
const q=JSON.parse(readFileSync(planFile,'utf8')).anchor;
const runFile=path.join(root,q.receipt_path);
function read(file,hash) {
  const b=readFileSync(file);
  if(createHash('sha256').update(b).digest('hex')!==hash) throw new Error('Unexpected file / member ' + file);
  return JSON.parse(b);
}
const r=read(runFile,q.receipt_sha256);
function output(name,hash) {
  if(r.outputs[name].sha256!==hash) throw new Error('Different actual member '+name);
  return read(path.join(path.dirname(runFile),'output',name),hash);
}
const s=output('penalty_summary.json',q.summary_sha256);
const sp=output('current_fixed_spectrum.json',q.spectrum_sha256).spectrum;
if(r.case!==q.case || r.source_sha!==q.source_sha || r.solver_step!=='success' || s.stage!=='complete' ||
   s.final.x_sha256!==q.x_sha256 || sp.sorted_eigenvalues.length!==q.declared_spectrum.dimension ||
   sp.active_side_lowest!==q.declared_spectrum.active_side_lowest || s.endpoint!==q.endpoint ||
   q.h_mm!==.4 || q.theta_deg!==75 || q.index!==15 || q.direction!=='increasing') throw new Error('Different measured point');
const record={registered_parent:q,actual_fixed_pad:s.fixed_pad,penalties:s.penalties,control:s.parent,
  frame:s.frame_parent,final:s.final,space_checked_in_this_run:false,measured_physics:s.quantities_adjacent,
  physical_hand:s.hand,hand_changes:s.hand_adjacent,matched_face_grid:s.face_comparison_grid,matched_surfaces:s.face_adjacent,
  independent_source_residuals:Object.fromEntries(Object.entries(s.source_axes).map(([k,z])=>[k,z.projected_inf])),
  complete_spectrum:s.spectrum_head,
  scope:'The common K24/M8 field family, two fixed fingertips, and 96 by 3072 pads compare penalty 128 to 256 at this one outgoing 75 degree state. Patch area and numerical penalty energy are stated separately from the finger opening force, shell energy and surface strain.'};
const text=JSON.stringify(record,null,2)+'\n';
if(out) writeFileSync(out,text);
else process.stdout.write(text);
