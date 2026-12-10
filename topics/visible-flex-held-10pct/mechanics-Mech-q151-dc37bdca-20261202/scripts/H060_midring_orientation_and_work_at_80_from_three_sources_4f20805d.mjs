import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
// Run from the engineering directory. No archives or numerical solves are needed.
const inputs=[
  {
    "file": [
      "results/runs/48281265843/extension-1-read-H060-F51-complete-primary-material-work-and-projected-forces-after-545/output/actual_H060_F51_original_allowed_forces_at_the_embedded_point.json",
      19986,
      "a1001f4612b938a49eb133a0d9d201ac2936700f7b659323362dd3101df40b9f"
    ],
    "git_blob": "f17e4deb802fb9995d169364b2bebab8e884b7db",
    "ref": "8c09de9e4fc2c2862d89df24608cd1e143b7be8e"
  },
  {
    "file": [
      "results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json",
      35157,
      "5162be1947c4e136f9b5fc3b5f352d9431eaa285a8d0e96da162b0e28c52e2cf"
    ],
    "git_blob": "4cab37ead2926ccf2d3dfa681405140ebffc90ec",
    "ref": "09611e023a599e1bec694642aa3dd982219cc212"
  },
  {
    "file": [
      "results/runs/48021038067/extension-1-read-H060-fixed-free80-after-the-461-signed-replay-and-independent-sources/output/actual_H060_replayed_8192_field_independent_sources_and_original_face.json",
      23345,
      "4059ef706768fb6db1fd3180255ee6a8bae83b507e4bde1e569b634f0fe4e9a5"
    ],
    "git_blob": "4ed8bf25541c107f032b32a670da5f885d7d235f",
    "ref": "917a2735855da4cce608a8023585ca73b36865c9"
  }
];
function source({file:[name,size,h]}){
 const v=readFileSync(name);
 if(v.length!==size||createHash("sha256").update(v).digest("hex")!==h)throw Error("Read original "+name);
 return JSON.parse(v.toString("utf8"));
}
function field(a,b,c){
 const need=v=>{if(!v)throw Error("inconsistent parent field")};
 const old=a.report.sources.g5t8192,now=b.current.actual,s=old.signed_field_observables;
 need(a.verified_archive_read===true&&a.accepted_displacement_updates===0&&b.archive_read_complete===true&&b.accepted.length===0);
 need(old.physical_response_verified&&old.retained_total_action_verified&&old.point===now.x_sha256&&old.travel===now.d_sha256&&s.x_sha256===old.retained_x);
 need(old.raw_total===now.physical_total&&old.raw_full_contact===now.contact_gradient&&old.raw_full_shell===now.shell_gradient&&s.projected_inf===old.original_parent_projected_inf);
 need(c.complete&&c.verified_archive_read&&c.verified_primary.receipt.original_primary_check_passed&&c.all_required_sources_stationary);
 const keys=["membrane_J","bending_J","contact_J","finger_J","shell_J","total_potential_J","upper_drive_torque_Nm","finger_N","amplitude_ratio","projected_C_mm","projected_S_mm","C_over_C0"];
 for(const name of keys)need(JSON.stringify(s[name])===JSON.stringify(now[name])&&JSON.stringify(s[name])===JSON.stringify(c.accepted.field[name]));
 const f=s.projected_C_mm,g=s.projected_S_mm,natural=f/s.C_over_C0,mag=Math.hypot(f,g),angle=Math.atan2(g,f)*90/Math.PI;
 need(Math.abs(mag/natural-s.amplitude_ratio)<1e-12&&natural>0&&Math.abs(s.shell_J-s.bending_J-s.membrane_J)<1e-15&&Math.abs(s.total_potential_J-s.contact_J-s.finger_J-s.shell_J)<1e-15);
 const rows=[c.current_sources.g3t4096.observed,c.current_sources.g5t4096.observed,c.accepted.field].map(r=>{
   need(r.x_sha256===s.x_sha256&&r.d_sha256===s.d_sha256&&r.operator_identity===s.operator_identity&&r.proper_pose&&r.projected_inf<=2e-5);
   for(const name of keys.slice(6))need(JSON.stringify(s[name])===JSON.stringify(r[name]));
   const w=r.quadrature_strain_extrema;
   return {rule:r.source_rule,r:r.projected_inf,values:[r.membrane_J,r.bending_J,r.shell_J,r.total_potential_J,w.middle_max,w.exterior_min,w.interior_max]};
 });
 const delta=(u,v)=>u.map((z,i)=>100*Math.abs((z-v[i])/v[i]));
 const errors=[delta(rows[0].values,rows[1].values),delta(rows[1].values,rows[2].values)];
 const e=c.face.receipt.envelope,face=delta([e.middle_max_abs_strain,e.surface_most_compressive_strain,e.surface_most_tensile_strain],rows[2].values.slice(4));
 const known=now.original_scale.details.known_actual_projection;
 const mx=v=>Math.max(...v.map(Math.abs));
 const old84=mx(known.slice(0,84)),extra=mx(known.slice(84));
 need(known.length===108&&old84===s.projected_inf&&extra===old.added_projected_inf&&extra>2e-5&&now.projected_inf===extra);
 return {
   rule_order:"g3t4096, g5t4096, g5t8192",columns:["membrane_J","bending_J","shell_J","total_potential_J","mid_max","outer_min","inner_max"],
   rows,adjacent_percent:errors,peak_adjacent_percent:Math.max(...errors.flat()),face_vs_last_strains_percent:face,face:e,
   finger_N:s.finger_N,torque_Nm:s.upper_drive_torque_Nm,tangential_each_10mm_N:50*Math.abs(s.upper_drive_torque_Nm),contact_J:s.contact_J,
   shell_membrane_fraction:s.membrane_J/s.shell_J,two_ring_mm:[f,g],natural_from_ratio_mm:natural,magnitude_mm:mag,amplitude_ratio:s.amplitude_ratio,
   half_harmonic_phase_deg:angle,target_deg:-80,offset_mod_180_deg:angle+80,
   same_physical_point:{old:old.retained_x,full:old.point,retained_total:old.raw_retained_total,full_total:old.raw_total},
   force_test:{old4197:s.projected_inf,old84,extra24:extra,extra_over_threshold:extra/2e-5,allowed_increment_if_using_triangle:2e-5-s.projected_inf,
   at_another_point:null,expanded_stationary:false},new_equilibria:0};
}
process.stdout.write(JSON.stringify({inputs,...field(...inputs.map(source))},null,2)+"\n");
