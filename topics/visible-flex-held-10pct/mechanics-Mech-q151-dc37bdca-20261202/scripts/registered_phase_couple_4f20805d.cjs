// Run from the mechanics directory. Reuse the two printed levels in REPORT §3.1.
'use strict';
const fs = require('node:fs');
function summarize(report, p) {
  const m=report.match(/两级总能峰分别 \$([\d.]+)\/([\d.]+)\$ J，力矩峰 \$([\d.]+)\/([\d.]+)\$ N·m。初始相位刚度 \$([\d.]+)\$/);
  if(!m || p.input_phase_run!==46709564962 || !report.includes('46709564962/phase-fine/phase_summary_n512_g4.json'))
    throw new Error('§3.1 reference changed');
  const [e0,e1,t0,t1,k]=m.slice(1).map(Number);
  if(!(e0>0&&e1>0&&t0>0&&t1>0&&k>0))throw new Error('Positive reference required');
  const both=p.h_mm.map(h=>{
    const scale=(h/p.reference_h_mm)**3;
    return {h_mm:h,energy_peak_J:[e0*scale,e1*scale],torque_peak_Nm:[t0*scale,t1*scale],
      one_driven_end_per_tip_N:[t0*scale,t1*scale].map(t=>1000*t/(2*p.pinch_radius_mm)),
      initial_phase_stiffness_Nm_per_rad:k*scale};
  });
  const part=report.split('**首圈载荷。**')[1];
  if(p.sampled_grip_controls!==604 || !part.includes('高阶共604个已接受控制') || !part.includes('固定指距、下极自由') || !part.includes('软指、下极自由'))
    throw new Error('Unexpected grip ordering');
  const rows=part.split('\n').filter(r=>/^\| \.[2468] \| /.test(r)).slice(0,4);
  const sampled_free_lower=both.map((b,i)=>{
    const cols=rows[i].split('|');
    if(+cols[1]!==b.h_mm)throw new Error('Grip row mismatch');
    const values=[cols[2],cols[4]].map(c=>c.split('；').map(Number));
    return values.map(([opening_N,upper_Nm],j)=>{
      if(!(opening_N>0&&upper_Nm>0))throw new Error('Unexpected contact peak');
      return {h_mm:b.h_mm,spacing:['fixed','spring'][j],opening_N,upper_Nm,
        per_tip_N:upper_Nm*1000/(2*p.pinch_radius_mm),
        peak_ratio:upper_Nm/b.torque_peak_Nm[1],complete_604_path:j===1&&b.h_mm===0.8};
    });
  });
  return {inputs:p,sampled_free_lower, frozen_isometry_only:true, pressure_solve:false,
      relative_energy:Math.abs(e0/e1-1),relative_torque_and_tip_force:Math.abs(t0/t1-1),both};
}
const p=JSON.parse(fs.readFileSync('parameters/registered_phase_couple_4f20805d.json','utf8'));
const result=summarize(fs.readFileSync('REPORT.md','utf8'),p);
process.stdout.write(JSON.stringify(result,null,2)+'\n');
