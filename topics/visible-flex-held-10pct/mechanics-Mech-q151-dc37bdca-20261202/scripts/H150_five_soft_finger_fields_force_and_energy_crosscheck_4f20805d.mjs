import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function compare(data,refs) {
  function ok(v){if(!v)throw Error("Unexpected source or units");}
  const points=data.map((a,i)=>{
    const row=refs[i];
    const u=row.pointer.reduce((v,k)=>v[k],a);
    const d=u.finger_travel_mm,f=u.finger_N,A=u.finger_area_mm2??null;
    const k=1,gate=2e-5,ec=u.contact_J,es=u.finger_J,t=u.total_potential_J;
    ok(d.length===2&&f.length===2&&(i===0?A===null:A.length===2&&A.every(z=>z>0)));
    const r=f.map((v,l)=>k*d[l]-v),rmax=Math.max(...r.map(Math.abs));
    const spring=k*(d[0]**2+d[1]**2)/2000;
    const balance=u.membrane_J+u.bending_J+spring+ec-t;
    ok(ec>0&&Math.abs(spring-es)<5e-14&&Math.abs(balance)<5e-14);
    ok(rmax<=u.projected_inf+1e-14);
    if(u.original_scale?.details?.travel_total)
      ok(r.every((v,j)=>v===u.original_scale.details.travel_total[j]));
    const split=[(r[0]+r[1])/2,(r[0]-r[1])/2];
    const direct=A===null?null:f.map((v,l)=>Math.abs(v)/A[l]);
    const penaltyFloor=A===null?null:f.reduce((s,v,l)=>s+v*v/A[l],0)/(2000*ec);
    return {...row,travel_mm:d,opening_N:f,active_reference_mm2:A,
      travel_gradient_N:r,common_and_antisymmetric_N:split,
      travel_inf_N:rmax,travel_over_gate:rmax/gate,projected_inf:u.projected_inf,
      travel_alone_above_gate:rmax>gate,absolute_opening_per_reference_area_MPa:direct,
      necessary_penalty_N_per_mm3:penaltyFloor,amplitude_over_C0:u.amplitude_ratio,
      upper_torque_Nm:u.upper_drive_torque_Nm,
      membrane_J:u.membrane_J,bending_J:u.bending_J,contact_J:ec,fingers_J:es,
      total_J:t,spring_energy_formula_difference_J:spring-es,
      four_term_difference_J:balance,finger_fraction:es/t};
  });
  return {schema:"q151-saved-soft-grip-components-v1",input_states:"Historical iterates, not stationary fields",
          stiffness_N_per_mm:1,original_inf_gate:2e-5,new_material_integrations:0,points};
}
const refs=[
  {
    "tag": "H020-free295-13",
    "file": [
      "results/runs/48463587202/extension-1-read-H020-free295-after-590-thirteen-steps-and-432-paired-material-tiles/output/actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json",
      82510,
      "bbdc13c3459ae6fcbfe75a84068da2829ef615b58e83027b88a68574a3522a8d"
    ],
    "commit": "2044d5d23ba9aec5a19326fa1ee4af473e879707",
    "pointer": [
      "current_field",
      "actual"
    ]
  },
  {
    "tag": "H040-free270-10",
    "file": [
      "results/runs/48495121243/extension-1-read-H040-soft-free270-after-601-original-spline-value-continuation/output/actual_held_curvature_field_and_fine_gram_search_registration.json",
      73438,
      "6538f59cca05adcb1583c3ceff7dd9f4c20de88d9017a0451024ad547b56020a"
    ],
    "commit": "6c9c5df9204dfad495aae31bdbe1181a81855133",
    "pointer": [
      "current_sources",
      "g5t4096",
      "actual"
    ]
  },
  {
    "tag": "H080-sync90-52",
    "file": [
      "results/runs/48501675991/extension-1-read-H080-sync657-after-598-with-verified-reduction-replay/output/actual_H080_sync657_saved_basis_positive32_epoch.json",
      31211,
      "ef1198bc1d8ea6bad93731f50b61cc1e0650d9325cc4f2236b37605e4df74bf9"
    ],
    "commit": "49cd6d12a93580d7609dfaabc0b28cf28d956c10",
    "pointer": [
      "current"
    ]
  },
  {
    "tag": "H080-free265-3",
    "file": [
      "results/runs/48507721446/extension-1-read-H080-free265-after-second-parent-and-505-paired-tiles/output/actual_H080_neighbour_new_coordinates_field_and_material_searches.json",
      37938,
      "4bb263da5f8ff7aaa2dd6717a5cfabff4143160fd87322a4ab781cc6f56a5fb6"
    ],
    "commit": "6ee8281cd29b53920232b9fa26238c7d8c4decbb",
    "pointer": [
      "current",
      "actual"
    ]
  },
  {
    "tag": "H080-free275-3",
    "file": [
      "results/runs/48507721446/extension-1-read-H080-free275-after-second-parent-and-3827-paired-tiles/output/actual_H080_neighbour_new_coordinates_field_and_material_searches.json",
      40305,
      "35bcdd0a29c894df44609cceb8e729a12518177626ae78ca9993371232f158e8"
    ],
    "commit": "24b32a9809936b0c937d499f6ce1fa6f0c7f89ed",
    "pointer": [
      "current",
      "actual"
    ]
  }
];
const input=refs.map(({file:[p,n,s]})=>{
  const b=readFileSync(p);
  if(b.length!==n || createHash("sha256").update(b).digest("hex")!==s) throw new Error(p);
  return JSON.parse(b);
});
console.log(JSON.stringify(compare(input,refs),null,2));
