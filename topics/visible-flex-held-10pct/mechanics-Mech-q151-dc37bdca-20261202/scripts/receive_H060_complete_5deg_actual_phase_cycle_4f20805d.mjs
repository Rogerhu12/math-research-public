import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

export function receive(p,read,sha){
 const need=(ok,msg)=>{if(!ok)throw Error(msg)};
 const signed=(path,hash)=>{const s=read(path);need(sha(s)===hash,'Changed source '+path);return s};
 const m=JSON.parse(signed(p.path+'/run.json',p.manifest_sha256));
 const get=n=>signed(p.path+'/output/'+n,m.outputs[n].sha256),doc=n=>JSON.parse(get(n));
 const original=doc('source.json'),curve=doc('phase_summary.json'),join3=doc('outgoing_A_and_low_branch_actual_shape_meetings.json');
 const w=doc('cycle_5deg_work.json'),drawing=doc('cycle_figure.json'),csv=get('actual_phase_cycle_5deg.csv');
 const before=JSON.parse(signed(p.previous_path+'/run.json',original.source.manifest_sha256));
 need(m.source_sha===p.source_revision&&m.script_sha256===p.script_sha256&&m.solver_step==='success'&&
      m.case===p.case&&String(m.run_id)===String(p.run)&&w.G5_table_sha256===sha(csv)&&
      before.solver_step==='success'&&before.case===original.source.producer.split('/')[2]&&
      curve.true_return_starts_from_180&&curve.history_on_sampled_grid_reached_zero&&
      curve.cumulative_source_observables_through_zero&&curve.outgoing_sampled_shape_meetings&&
      join3.all_three_sampled_meetings&&join3.real_material_G5_blocks===556,'Wrong signed branch histories');
 const lines=csv.trimEnd().split(/\r?\n/),columns=lines.shift().split(',');
 const data=lines.map(row=>{const v=row.split(',');need(v.length===columns.length,'Malformed cycle row');
   return Object.fromEntries(columns.map((k,i)=>[k,['direction','x_sha256'].includes(k)?v[i]:Number(v[i])]));});
 const returning=data.filter(r=>r.direction==='returning'),outgoing=data.filter(r=>r.direction==='outgoing');
 need(data.length===74&&returning.length===37&&outgoing.length===37,'Wrong sampled angle coverage');
 for(let i=0;i<37;i++)need(outgoing[i].degree===5*i&&returning[i].degree===180-5*i,'Wrong actual angle order');
 let prev=original.source.field.x_sha256;
 const counts={},stationarity={G3:0,G5:0},maxResidual={G3:0,G5:0},maxShape={degree:null,RMS_mm:0};
 const same=(a,b,eps=1e-14)=>Math.abs(a-b)<=eps*Math.max(1,Math.abs(a),Math.abs(b));
 for(let i=0;i<curve.states.length;i++){
   const v=curve.states[i],d=doc(v.source_result),angle=130-5*i,row=returning.find(x=>x.degree===angle);
   need(m.outputs[v.source_result].sha256===v.sha256&&v.degree===angle&&d.degree===angle&&
        v.incoming_x_sha256===prev&&d.incoming.x_sha256===prev&&d.field.x_sha256===row.x_sha256&&
        d.field.x_sha256===v.x_sha256&&d.source_stationarity&&d.source_relative_observables&&v.stationary_prefix&&
        v.relative_observables_prefix&&d.G3_status===v.G3_status,'Invalid true return link');
   const verify=(ptr,owner,key,hash)=>{
     need(owner==='current_output'||owner===original.source.producer,'Unidentified field storage');
     const e=(owner==='current_output'?m:before).outputs[ptr.member];
     need(e.sha256===ptr.npz_sha256&&e.npy_raw_payload_sha256[key]===hash,'Changed archived field or force');
   };
   verify(d.field,d.field_storage,'x.npy',d.field.x_sha256);
   for(const k of ['G3','G5']){
     verify(d[k+'_force'],d[k+'_force_storage'],'g.npy',d[k+'_force'].g_payload_sha256);
     const q=d[k],r=Math.max(q.projected_inf,q.old_L1_reference_projected_inf);
     need(q.stationarity_pass&&r<=2e-5&&q.constraint_pose_pass,'Unresolved source residual');
     stationarity[k]++;maxResidual[k]=Math.max(maxResidual[k],r);
   }
   for(const k of ['C_mm','S_mm','torque_Nm','total_J','membrane_J','bending_J','quadrature_mid_abs',
                   'quadrature_exterior_abs','quadrature_interior_abs'])need(row[k]===d.G5[k],'Wrong measured curve member '+k);
   counts[d.kind]=(counts[d.kind]||0)+1;prev=d.field.x_sha256;
   if(v.registered_vs_outward_mm>maxShape.RMS_mm){maxShape.RMS_mm=v.registered_vs_outward_mm;maxShape.degree=angle;}
 }
 need(curve.states.length===27&&returning[0].x_sha256===original.signed_180.x_sha256&&
      returning.at(-1).x_sha256!==outgoing[0].x_sha256&&w.complete_sampled_work_path&&w.measured_three_outgoing_meetings,
      'Unexpected starting or ending physical history');
 function step(a,b){return (b.degree-a.degree)*(Math.PI/180)*.5*(a.torque_Nm+b.torque_Nm)}
 const signedWork={},diagnostic={};
 for(const [name,rows] of Object.entries({outgoing,returning})){
   const work=rows.slice(1).map((r,i)=>step(rows[i],r)),fine=work.reduce((a,b)=>a+b,0),coarse=[],local=[];
   for(let i=0;i<36;i+=2){
     coarse.push(step(rows[i],rows[i+2]));local.push({angle_interval_deg:[rows[i].degree,rows[i+2].degree],
       absolute_10deg_minus_two_5deg_work_J:Math.abs(coarse.at(-1)-work[i]-work[i+1])});}
   const delta=rows.at(-1).total_J-rows[0].total_J;
   need(same(fine,w.signed_trapezoid_in_radians_by_direction[name].trapezoidal_work_J)&&
        same(delta,w.signed_trapezoid_in_radians_by_direction[name].last_minus_first_potential_J),'Signed work or potential mismatch');
   signedWork[name]={trapezoidal_5deg_J:fine,delta_U_J:delta,work_minus_delta_U_J:fine-delta,
                     sum_absolute_sampled_work_J:work.reduce((z,v)=>z+Math.abs(v),0)};
   diagnostic[name]={trapezoidal_10deg_subsample_J:coarse.reduce((a,b)=>a+b,0),
                     largest_local_subsampling_differences:local.sort((a,b)=>b.absolute_10deg_minus_two_5deg_work_J-a.absolute_10deg_minus_two_5deg_work_J).slice(0,3)};
 }
 const all=signedWork.outgoing.trapezoidal_5deg_J+signedWork.returning.trapezoidal_5deg_J;
 const all10=Object.values(diagnostic).reduce((s,v)=>s+v.trapezoidal_10deg_subsample_J,0);
 const delta=returning.at(-1).total_J-outgoing[0].total_J;
 need(same(all,w.complete_cycle_work_J)&&same(delta,w.final_minus_initial_potential_J)&&
      same(all-delta,w.full_cycle_work_minus_final_minus_initial_J),'Wrong complete loop residual');
 const meetings={};
 for(const [angle,d] of Object.entries(join3.actual_source_points)){
   need(d.sampled_engineering_meeting&&d.registered_gap_over_true_step<=.02&&
        same(d.same_angle_G5.registered_RMS_mm/d.incoming_step_G5.registered_RMS_mm,d.registered_gap_over_true_step),
        'Independent going path failed the measured shape comparison');
   meetings[angle]={from_A_x:d.from_A_field.x_sha256,from_low_x:d.independent_low_field.x_sha256,
     registered_RMS_mm:d.same_angle_G5.registered_RMS_mm,ratio_to_incoming_shape_step:d.registered_gap_over_true_step};
 }
 need(Object.keys(meetings).length===3&&drawing.rendered&&drawing.sha256===m.outputs[drawing.file].sha256,'Missing path joins or image receipt');
 const maxima={};for(const k of Object.keys(w.maximum_same_angle_absolute_differences)){
   const x=Math.max(...outgoing.map((r,i)=>Math.abs(r[k]-returning[36-i][k])));
   need(same(x,w.maximum_same_angle_absolute_differences[k]),'Wrong returning difference '+k);maxima[k]=x;
 }
 return JSON.stringify({producer:p,actual_true_135:original.source.field,actual_true_180:original.signed_180,
   final_0_x_sha256:prev,measured_positive_and_decreasing_angles:[37,37],new_returning_history_positions:27,
   return_continuation_counts:counts,return_residual_counts:stationarity,maximum_return_residual_inf:maxResidual,
   return_130_to_zero_maximum_registered_gap_to_outgoing_G5:maxShape,three_actual_outgoing_G5_shape_joins:meetings,
   signed_work_by_direction:signedWork,complete_5degree_work_J:w.complete_cycle_work_J,final_minus_initial_potential_J:delta,
   complete_5degree_work_minus_potential_J:w.full_cycle_work_minus_final_minus_initial_J,
   fixed_history_trapezoid_subsampling:diagnostic,
   complete_10degree_subsample_minus_5degree_J:all10-all,relative_integral_difference_to_abs_5degree:Math.abs((all10-all)/all),
   maximum_same_angle_differences:maxima,actual_74point_table_sha256:sha(csv),
   figure:{path:p.path+'/output/'+drawing.file,sha256:drawing.sha256,bytes:m.outputs[drawing.file].bytes},
   measured_angular_step_convergence:false,complete_deformed_stability_or_other_displacement_space_verified:false,
   archived_binary_fields_reopened_by_this_reducer:false},null,2)+'\n';
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [spec,base,out]=process.argv.slice(2),p=JSON.parse(readFileSync(spec,'utf8'));
 writeFileSync(out,receive(p,n=>readFileSync(join(base,n),'utf8'),s=>createHash('sha256').update(s).digest('hex')));
}
