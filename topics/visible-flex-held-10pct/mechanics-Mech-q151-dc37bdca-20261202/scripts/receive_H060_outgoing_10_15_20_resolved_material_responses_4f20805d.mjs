import fs from 'node:fs';
import crypto from 'node:crypto';

const plan = JSON.parse(fs.readFileSync(process.argv[2]));
const inputs = plan.files.map(file => {
  const data = fs.readFileSync(file.path);
  if (data.length !== file.bytes || crypto.createHash('sha256').update(data).digest('hex') !== file.sha256) throw Error('Changed input ' + file.path);
  return JSON.parse(data.toString('utf8'));
});

const receive = function(p,documents){const [summary,...responses]=documents;const quantities=['C_mm','membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','torque_Nm'];const degrees=[10,15,20];const fields=responses.map((s,i)=>{const degree=degrees[i],reg=summary.controls[degree.toFixed(1)];if(s.degree!==degree||s.wall_mm!==0.6||s.physical_coordinates!==3045||s.fixed_S_allowed!==3038||reg.response_sha256!==p.files[i+1].sha256||!s.source_stationarity_both||!s.qualified_adjacent_responses||!reg.qualified_adjacent_responses||s.corrected_field.x_sha256!==s.field_witness.physical_x_sha256)throw Error('Material field or control mismatch '+degree);const rules={};for(const name of ['G3','G5']){const direct=s[name],ratio=s.old_to_new[name];if(!direct.qualified||!direct.positive_amplitude||!direct.constraint_pose_pass||!(direct.projected_inf<=2e-5)||!quantities.every(k=>ratio[k].passes_2pct&&ratio[k].current===direct[k]))throw Error('Source results mismatch '+degree+' '+name);rules[name]={initial_projected_inf:s['initial_'+name].projected_inf,projected_inf:direct.projected_inf,projected_l2:direct.projected_l2,S_mm:direct.S_mm,pose_inf:direct.pose_inf,responses:Object.fromEntries(quantities.map(k=>[k,ratio[k]]))};}return {degree,old_x_sha256:s.original_F5_field,corrected_field:s.corrected_field,physical_x_sha256:s.field_witness.physical_x_sha256,native_sampled_six_jet_relative:s.field_witness.native_sampled_six_jet_relative,rules,order_comparison:s.source_pair};});return {numerical_producer:{run_id:p.run_id,job_id:p.job_id,source_commit:p.source_commit,numerical_receipts_commit:p.numerical_receipts_commit,artifact:p.artifact},wall_mm:0.6,control:'fixed material phase on the outgoing history, positive free amplitude',physical_coordinates:3045,allowed_coordinates:3038,fields,scope:'Independent equilibrium comparisons at three measured outgoing controls. Each uses both source rules. Per-control responses refer to the field at that control.',full_deformed_stability_assessed:false};};
const result = JSON.stringify(receive(plan, inputs), null, 2) + '\n';
if (process.argv[3]) fs.writeFileSync(process.argv[3], result);
else process.stdout.write(result);
