import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';

function compact(reg,run,parent,progress,events) {
  const verify=(ok,msg)=>{if(!ok)throw Error(msg);};
  verify(run.case===reg.case&&run.run_id===reg.run&&run.source_sha===reg.source_sha&&run.script_sha256===reg.producer_sha256&&
    run.solver_step==='success'&&parent.stage==='complete'&&parent.new_displacement_columns===0&&parent.source_rule==='g5t1024'&&
    parent.spectrum_head.dimension===4149&&parent.spectrum_head.projected_inf<=2.e-5&&
    parent.spectrum_head.classification==='resolved_positive'&&parent.endpoint===progress.file&&
    progress.state_sha256===run.outputs[parent.endpoint].sha256&&progress.x_sha256===parent.final.x_sha256&&
    parent.spectrum_sha256===run.outputs['angular_spectrum.json'].sha256&&parent.spectrum_head.active_side_lowest>parent.spectrum_head.tolerance,
    'Different actual shell endpoint or spectrum summary');
  const axes={};
  for(const [k,y] of Object.entries(parent.independent)){
    verify(y.observed.x_sha256===parent.final.x_sha256&&y.observed.d_sha256===parent.final.d_sha256,'Different field in independent source');
    axes[k]={projected_inf:y.observed.projected_inf,stationary:y.stationary};
    if(y.arrays)axes[k].arrays=y.arrays;
  }
  verify(axes.g3t1024.stationary&&!axes.g5t512.stationary&&!axes.g5t2048.stationary&&
    axes.g5t2048.arrays.g5t2048_shell_gradient.shape[0]===4155&&axes.g5t2048.arrays.g5t2048_projected_total.shape[0]===4149,
    'Unexpected independently sampled state or missing full fine gradient');
  const held=parent.final;
  const ord=['finger_N_0','finger_N_1','drive_torque_Nm','membrane_J','bending_J','total_potential_J','amplitude_ratio'];
  const envelopes=parent.face_adjacent;
  return {schema:'q151-received-H060-80-pressure36-G5-1024',source:reg,
    operator:{shell_coefficients:4155,admissible_displacements:4149,old_K:24,old_M:28,retained_pressure_columns:36,
      finger_grid:[96,3072],penalty_N_per_mm3:256,zero_travel:held.finger_travel_mm,upper_mean_rows:6},
    signed_parent:parent.parent,initial_angular_residual:parent.first_1024_on_signed_512.projected_inf,
    final_x:held.x_sha256,final_fingers:held.finger_N,normal_pressure_resultants:parent.hand.map(f=>f.pressure_normal_force_N),
    signed_drive_torque_Nm:held.drive_torque_Nm,amp:held.amplitude_ratio,signed_c_over_reference:held.C_over_C0,
    energy_J:{membrane:held.membrane_J,bending:held.bending_J,pads:held.contact_J,total:held.total_potential_J},
    actual_updated_native_spectrum:parent.spectrum_head,independent_same_field_source:axes,source_next_moved:axes.g5t2048.stationary===false,
    matched_equilibrium_quantity_changes:Object.fromEntries(ord.map(k=>[k,parent.stationary_512_to_1024[k]])),
    common_peak_grid:parent.face_grid,common_peak_changes:Object.fromEntries(Object.entries(envelopes).filter(([k])=>!k.includes('von_mises'))),
    own_peak_grid_refinement:{radial:parent.face_sampling.radial.failed,angular:parent.face_sampling.angular.failed},
    newton_steps:events.map(o=>({rule:o.measure,accepted:o.accepted,alpha:o.alpha,material_tangent:o.direction_shell_tangent_rule})),
    actual_fingers:parent.hand,material_and_world_waist:parent.equator.levels['1024']['1'],
    peak_to_pressure:parent.peak_locations.signed_principal_extrema,
    scope:'Source angular quadrature changes at fixed 4149-direction displacement space. The adjacent matched physical quantities are independent of the outstanding finer-angle projected residual. Peak changes on introduction of the local displacement modes remain a separate spatial comparison.'};
}
const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
if(process.argv.length<4)throw Error('Expected a registration path and output path');
const r=JSON.parse(readFileSync(process.argv[2]));
function checked(p,h){const text=readFileSync(resolve(base,r.directory,p));if(createHash('sha256').update(text).digest('hex')!==h)throw Error('Different source '+p);return JSON.parse(text);}
const run=checked('run.json',r.receipt_sha256);
const name='footprint_angular_summary.json';
const result=compact(r,run,checked('output/'+name,run.outputs[name].sha256),
  checked('output/progress.json',run.outputs['progress.json'].sha256),
  checked('output/angular_iterations.json',run.outputs['angular_iterations.json'].sha256));
writeFileSync(process.argv[3],JSON.stringify(result,null,2)+'\n');
