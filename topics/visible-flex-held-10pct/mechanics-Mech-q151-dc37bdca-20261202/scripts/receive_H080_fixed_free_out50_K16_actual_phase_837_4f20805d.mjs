import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
export function receive(reg,read) {
  const hash=bytes=>createHash('sha256').update(bytes).digest('hex');
  const checked=(name,expected)=>{const buf=read(name);if(hash(buf)!==expected)throw Error('Different registered content '+name);return JSON.parse(buf);};
  const run=checked('run.json',reg.receipt_sha256);
  if(run.script_sha256!==reg.producer||run.source_sha!==reg.source_sha||run.case!==reg.case)throw Error('Different measured radial source');
  for(const [k,v] of Object.entries(reg.members))if(run.outputs[k]?.sha256!==v)throw Error('Different registered file '+k);
  const get=path=>checked('output/'+path,reg.members[path]);
  const s=get('radial_space_summary.json'),t=get('field/terminal.json'),p=get('field/progress.json'),v=get('field/spectrum.json'),fr=get('natural_radial_frame.json');
  if(s.stage!=='complete'||t.stage!=='complete'||t.endpoint_sha256!==p.state_sha256||t.endpoint_sha256!==reg.members['field/'+t.endpoint]||s.final.x_sha256!==p.x_sha256||s.final.d_sha256!==p.d_sha256||s.terminal!==reg.members['field/terminal.json']||t.spectrum_sha256!==reg.members['field/spectrum.json']||t.full_allowed!==837||v.spectrum.sorted_eigenvalues.length!==837||v.owner.join('/')!==[p.x_sha256,p.d_sha256,t.operator].join('/'))throw Error('Different state, physical dimension or spectrum owner');
  for(const a of Object.values(t.gradient_arrays))if(reg.members['field/'+a.path]!==a.npz_sha256)throw Error('Different registered derivative');
  if(fr.W!==p.model_contract.W||fr.A!==p.model_contract.A||fr.H0!==p.model_contract.H0)throw Error('Different retained natural frame');
  return {source:reg,origin:t.origin,physical_coordinates:843,allowed:837,upper_constraints:6,finger_travel_mm:s.final.finger_travel_mm,
    shell_rule:'G5 x 512',face_grid:t.face.grid,pad_grid:p.model_contract.finger_grid,penalty:p.model_contract.penalty,
    x_sha256:p.x_sha256,d_sha256:p.d_sha256,frame:{A:fr.A,W:fr.W,H0:fr.H0},old_embedded_projected_inf:s.old_projection_inf,added_204_projected_inf:s.new_204_projection_inf,
    original:s.original,actual:s.final,independent_sources:t.source_axes,fingers:t.hand.fingers,finger_vectors:s.vectors.actual,
    actual_common_grid:t.face.envelope,material_locations:t.face.coordinates,face_rule_comparisons:{radial:t.face.radial,angular:t.face.angular},
    adjacent_space:s.physics,adjacent_common_grid_faces:s.faces,spectrum:t.spectrum_head,
    scope:'K12 and K16 are separately equilibrated at the outgoing 50 degree fixture. The world resultant, opening reaction and integral of pressure are per finger. The positive active-side eigenvalue has unresolved contact switching. The separate first cycle from natural A has its own chronological predecessor chain.'};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  const [q,folder,out]=process.argv.slice(2);
  writeFileSync(out,JSON.stringify(receive(JSON.parse(readFileSync(q)),name=>readFileSync(join(folder,name))),null,2)+'\n');
}
