// Use all three physical source pairs in their actual order.
'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const sources=[
  [
    "results/runs/48618051137/extension-1-read-H040-return105-after-74-accepted-steps-and-the-positive-blocks/output/actual_H040_fixed_sync_return105_current_field_and_measured_search.json",
    "e493cf8e5e29529ee8d7da12c6af55b54214360637c5c8c0ad9d948152c0f6ad"
  ],
  [
    "results/runs/48618051137/extension-1-read-H040-return105-after-74-accepted-steps-and-the-positive-blocks/output/H040_return105_actual_total_gradient_producer_and_records.json",
    "b60ca14c49ad861f993a8d9e2c54032025adb9b11edfb45c24c93fe5f2ce73d2"
  ],
  [
    "results/runs/48618051137/extension-1-read-H040-return105-after-74-accepted-steps-and-the-positive-blocks/output/actual_H040_fixed_sync_return105_current_field_and_measured_search_accepted_steps_000.json",
    "687569dc5b83bcc5e6dd41d5866dbb1f9dc6531905ae98c9f43bc6f3b6d68d96"
  ],
  [
    "results/runs/47704104686/extension-1-read-H040-return105-650-actual-1024-material-and-face-comparisons/output/H040_return105_measured_650_at_512_and_1024.json",
    "dd388115dbd377a74d872f3eecfadc9835d3d0738cedce8f7060882c224f11c9"
  ],
  [
    "results/contact_H040_fixed_sync_return105_actual_650_field_two_surface_peaks_and_independent_sources_4f20805d.json",
    "ef61da5bd24c4c5ff27b5a4169e0801e26c70374e917c981cc36a9e3c50fb108"
  ]
];
function extract(archive, audit, history, levels, earlier) {
  const check=(test,text)=>{if(!test)throw new Error(text)};
  const c=archive.current, z=history.rows, b=levels.measured;
  check(archive.source_read_complete && archive.accepted_prefix_matches && audit.block_verified &&
     !archive.source_reader_error && !audit.error && archive.accepted_steps_count===79 &&
     z.length===79 && c.reported_matches_pointer && c.x===z.at(-1).x &&
     archive.incomplete_material_cursors.length===0, 'Incomplete final field');
  check(earlier.allowed_dimensions.join()==='644,650' && earlier.face_grid.join()==='48,512' &&
     earlier.x_sha256===b.input_x && b.corrected.x_sha256===archive.original_x &&
     b.faces['512'].grid.join()==='48,512' && c.x!==archive.original_x,
     'Different displacement spaces or ancestor');
  const peakNames=['middle','exterior','interior'].map(p=>p+'_max_abs_strain');
  function row(f) {
    const v={...f.envelope};
    for(const [k,s] of Object.entries(f.coordinates))v[k]=s.strain;
    check(Object.keys(v).length===17, '11 envelope and 6 signed strains required');
    return v;
  }
  function diff(a,b) {
    const changes=Object.fromEntries(Object.keys(b).map(k=>{
      check(Number.isFinite(a[k])&&Number.isFinite(b[k])&&Math.abs(b[k])>1e-11,k);
      return [k,Math.abs((a[k]-b[k])/b[k])*100];
    }));
    const max=Math.max(...Object.values(changes));
    return {relative_percent:changes,max_percent:max,within_2_percent:max<=2};
  }
  const coarse=row(c.faces['48x512']), fine=row(c.faces['48x1024']);
  const fields=[{},{},{},{}];
  for(const key of peakNames){
    const first=earlier.adjacent[key],second=b.faces.stationary_fields_common_grid[key];
    check(first.current===second.parent && second.current===b.faces['512'].envelope[key],key);
    [fields[0][key],fields[1][key],fields[2][key],fields[3][key]]=
      [first.parent,first.current,second.current,coarse[key]];
  }
  function physical(x) {
    const names=['membrane_J','bending_J','shell_J','total_potential_J','contact_J',
                 'drive_torque_Nm','lower_drive_torque_Nm','upper_drive_torque_Nm','amplitude_ratio'];
    return {...Object.fromEntries(names.map(n=>[n,x[n]])),plus_N:x.finger_N[0],minus_N:x.finger_N[1]};
  }
  const principal=c.rules.g5t1024.orders[8].actual, controls=physical(principal);
  const rules=[];
  for(const k of ['g3t1024','g5t1024'])for(const q of [4,8]){
    const source=c.rules[k].orders[q],v=source.actual;
    check(v.x_sha256===c.x&&v.d_sha256===c.d&&v.source_rule===k+'_rect'+q&&
          source.arrays.projected_total.shape.join()==='650'&&v.proper_pose&&source.stationary&&
          v.projected_inf<=2e-5&&v.constraint_residual<1e-7,'Not the same stationary endpoint');
    rules.push({rule:v.source_rule,residual:v.projected_inf,control:v.constraint_residual,
                differences:diff(physical(v),controls)});
  }
  return {preceding_steps:archive.earlier_accepted_count,
      accepted:z.slice(74).map(r=>[r.i+1,r.alpha,r.residual,r.measured_decision.difference_Nmm]),
      controls,rules,face_levels:diff(coarse,fine),fine,
      previous_644_to_650_G5_512:diff(fields[0],fields[1]),
      previous_650_G5_512_to_1024:diff(fields[1],fields[2]),
      from_650_uniform_to_positive_1024:diff(fields[2],fields[3]),
      common_positive_rule_644_to_650_not_assessed_here:true};
}
const fields=sources.map(([file,id])=>{
  const data=fs.readFileSync(file);
  if(crypto.createHash('sha256').update(data).digest('hex')!==id)throw Error('Changed source: '+file);
  return JSON.parse(data.toString('utf8'));
});
process.stdout.write(JSON.stringify({sources,...extract(...fields)},null,2)+'\n');
