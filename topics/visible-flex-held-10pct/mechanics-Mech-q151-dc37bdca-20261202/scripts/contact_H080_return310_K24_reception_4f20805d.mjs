/** node scripts/contact_H080_return310_K24_reception_4f20805d.mjs ENGINEERING_ROOT PLAN [OUTPUT] */
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
const [root, config, dest] = process.argv.slice(2);
const q = JSON.parse(readFileSync(config, 'utf8')).anchor;
const file = path.join(root,q.receipt_path);
const parse = (p,h) => {
  const b=readFileSync(p);
  if (createHash('sha256').update(b).digest('hex')!==h) throw new Error('Unexpected file ' + p);
  return JSON.parse(b);
};
const run=parse(file,q.receipt_sha256);
const member=(p,h) => {
  if (run.outputs[p].sha256!==h) throw new Error('Unexpected signed member ' + p);
  return parse(path.join(path.dirname(file),'output',p),h);
};
const s=member('ritz_summary.json',q.summary_sha256);
const sp=member('current_fixed_spectrum.json',q.spectrum_sha256).spectrum;
if (run.solver_step!=='success' || run.source_sha!==q.source_sha || run.case!==q.case || s.final.x_sha256!==q.x_sha256 ||
    s.stage!=='complete' || sp.dimension!==1232 || sp.sorted_eigenvalues.length!==1232 ||
    sp.active_side_lowest!==q.declared_spectrum.active_side_lowest || s.endpoint!==q.endpoint) throw new Error('Unregistered physical endpoint');
const info={registered_parent:q,old_actual_source:s.parent,actual:s.final,energy_force_torque_space:s.quantities_adjacent,
  common_face_grid:s.face_comparison_grid,common_face_peaks:s.face_adjacent,
  source_same_field_residuals:Object.fromEntries(Object.entries(s.source_axes).map(([k,z])=>[k,z.projected_inf])),
  actual_peak_locations:s.current_material_locations,
  scope:'One loaded return i82, fixed fingers and synchronous mean-pose control, F15 and M8. The small amplitude change passes the radial-order comparison, while the force, both actuator torques, membrane, bending, and several surface peaks remain above 2%. No whole-cycle classification.'};
const out=JSON.stringify(info,null,2)+'\n';
if (dest) writeFileSync(dest,out);
else process.stdout.write(out);
