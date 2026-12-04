/** node scripts/contact_H060_80_footprint_reception_4f20805d.mjs ENGINEERING_ROOT ANGULAR_PLAN [OUTPUT] */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import path from 'node:path';
const [root,config,dest]=process.argv.slice(2);
const q=JSON.parse(readFileSync(config,'utf8')).anchor;
const runFile=path.join(root,q.receipt_path);
function read(file,h) {
  const b=readFileSync(file);
  if(createHash('sha256').update(b).digest('hex')!==h) throw new Error('Unexpected source member '+file);
  return JSON.parse(b);
}
const r=read(runFile,q.receipt_sha256);
const s=read(path.join(path.dirname(runFile),'output','footprint_summary.json'),q.summary_sha256);
if(r.solver_step!=='success' || r.case!==q.case || r.source_sha!==q.source_sha ||
   r.outputs['footprint_summary.json'].sha256!==q.summary_sha256 || s.stage!=='complete' ||
   r.outputs['local_loaded_spectrum.json'].sha256!==s.spectrum_sha256 || s.spectrum_sha256!==q.spectrum_sha256 ||
   r.outputs['local_loaded_spectrum.json'].bytes!==q.spectrum_bytes || s.endpoint!==q.state_file ||
   s.final.x_sha256!==q.x_sha256 || s.final.d_sha256!==q.d_sha256 ||
   s.spectrum_head.dimension!==4149 || !s.natural_reference.joint_native_metric_resolved) throw new Error('Different registered equilibrium');
const out={registration:q,old_M28:s.original,actual_with_36:s.final,finer_sampling:s.finer_equator,
  changes:s.old_to_augmented,changed_hand:s.hand_adjacent,changed_surfaces:s.face_adjacent,
  current_peak_locations:s.current_peak_locations,source_axes:s.source_axes,initial_projected_inf:s.initial.projected_inf,
  coordinate_metrics:s.natural_reference,full_spectrum_head:s.spectrum_head,
  scope:'Fixed-gap H.6 free-bottom outgoing 80 degrees. Thirty-six physical displacements at the two measured pressure peaks are added to the full K24/M28/F15 admissible chart. Peak strains and angular source stationarity remain unresolved at the 512-angle endpoint. Full spectrum membership remains in the signed archive.'};
const rendered=JSON.stringify(out,null,2)+'\n';
if(dest) writeFileSync(dest,rendered);
else process.stdout.write(rendered);
