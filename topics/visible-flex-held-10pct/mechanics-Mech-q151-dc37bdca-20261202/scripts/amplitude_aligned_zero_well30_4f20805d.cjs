function compare(zero,well,receipts,sha) {
  const inputs = [zero,well];
  const digests = ['5897f2714106025ea6de82ad641eca4da4d2c7146c4434e85df497be239dedd6','6f0dbb825daea0e1e91bab25eff8365d11087aad5a083269831248e499df28ea'];
  const receiptSha = ['6d6d0b21fb53a7cbf04dfcdfe0727716e848ef25250a970401619a717fe65ce1','8b61f8cc99fdcda60d36917ef05fcb5e37a7db0ef301aaa49a4e1073ca393a78'];
  const requireTrue = (v,m) => {if (!v) throw Error(m)};
  const physical = inputs.map((raw,i) => {
    requireTrue(sha(raw) === digests[i] && sha(receipts[i]) === receiptSha[i], 'Source JSON or run receipt changed');
    const d=JSON.parse(raw), r=JSON.parse(receipts[i]), state=r.outputs['states/radial_equilibrium.npz'];
    requireTrue(r.source_sha === 'cb7c0f6fa433969303214929f76c204219f79c0f' && r.solver_step === 'success' &&
      d.accepted_radial_correction && d.changed_parent && d.source.x_sha256!==d.corrected_x_sha256 &&
      r.outputs['radial_equilibrium.json'].sha256 === digests[i] &&
      state.sha256 === d.checkpoint_sha256 && state.npy_raw_payload_sha256['x.npy'] === d.corrected_x_sha256 &&
      r.outputs['states/radial_parent.npz'].npy_raw_payload_sha256['x.npy'] === d.source.x_sha256,'Producer state identity differs');
    for (const level of [d.coarse,d.fine]) requireTrue(level.stationarity_gate===2e-5 && level.projected_inf<=2e-5 &&
      level.constraint_pose_pass && level.min_area_ratio>0, 'Physical gate failed');
    for (const [k,v] of Object.entries(d.adjacent_2pct)) {
      const rel=Math.abs(d.coarse[k]-d.fine[k])/Math.abs(d.fine[k]);
      requireTrue(Number.isFinite(rel) && rel===v.relative_to_abs_fine && rel<=.02,'Fine denominator metric differs');
    }
    return d;
  });
  const [z,w]=physical;
  for (const k of ['rules','original_mode_counts','original_C0_mm','phase_carriers_deg']) {
    requireTrue(JSON.stringify(z[k])===JSON.stringify(w[k]),'Physical trial space or integration differs');
  }
  requireTrue(z.source.fixed_target_C_mm===0 && w.source.fixed_target_C_mm===null && w.source.angle_deg===30 &&
    !w.fine.active_C_nonnegative && Math.abs(w.fine.S_mm)<1e-8 && w.fine.C_mm>0 &&
    z.source.archive_sha256===w.source.archive_sha256 &&
    JSON.stringify(z.transfer.original_ring_q)===JSON.stringify(w.transfer.original_ring_q),'Physical controls differ');
  const energyGap={};
  for (const k of ['total_J','membrane_J','bending_J']) {
    const G3=z.coarse[k]-w.coarse[k],G5=z.fine[k]-w.fine[k],absolute=Math.abs(G3-G5);
    energyGap[k]={G3,G5,absolute_difference_J:absolute,relative_to_abs_G5:G5?absolute/Math.abs(G5):null};
  }
  const obs=physical.map((d,i)=>({
    case:d.case, original_source_ordinal:d.source.ordinal, original_parent_x_sha256:d.source.x_sha256,
    corrected_x_sha256:d.corrected_x_sha256, corrected_npz_sha256:d.checkpoint_sha256, producer_result_sha256:digests[i],
    producer_run_receipt_sha256:receiptSha[i], projected_inf_G3_G5:[d.coarse.projected_inf,d.fine.projected_inf],
    projected_l2_G3_G5:[d.coarse.projected_l2,d.fine.projected_l2], original_native_residual_at_new_field:d.old_native_corrected.projected_inf,
    C_mm:d.fine.C_mm,C_over_C0:d.fine.C_over_C0,S_mm:d.fine.S_mm, torque_Nm:d.fine.torque_Nm,
    fixed_C_reaction_N:d.fine.C_reaction_N, G5_total_membrane_bending_J:[d.fine.total_J,d.fine.membrane_J,d.fine.bending_J],
    G5_mid_outer_inner_node_peak_strain:[d.fine.quadrature_mid_abs,d.fine.quadrature_exterior_abs,d.fine.quadrature_interior_abs],
    largest_six_metric_relative_to_fine:Math.max(...Object.values(d.adjacent_2pct).map(v=>v.relative_to_abs_fine))
  }));
  return {schema:'q151-h060-zero-to-free-amplitude-30-source-radial-comparison-v1',run_id:47016983500,H_mm:150,h_mm:.6,
    original_material_ring_q:z.transfer.original_ring_q,original_C0_mm:z.original_C0_mm,
    original_grid:z.original_mode_counts,source_rule_orders:[3,5],source_shoulder_spans:855,angular_points:128,cap_panels:[16,32],
    states:obs,zero_minus_30_at_actual_fields_J:energyGap,free30_full_projected_dimension:569,
    old_to_new_free30_C_shift_mm:w.fine.C_mm-w.source.C_mm,
    physical_scope:'Independent radial first-variation and six observable checks for two K17/M5 states. The 30-degree amplitude is free. At zero both harmonics are constrained and the geometric orientation is undefined. The energy difference does not locate a saddle or an activation barrier. The true corrected Hessians and trial-space convergence remain open.',
    independently_opened_new_npz:false};
}
if (require.main===module) {
  const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
  const dirs=['zero90','well30'].map(c=>path.join(__dirname,'..','results','runs','47016983500','extension-1-radial-K17-H060-'+c));
  const raw=dirs.map(d=>fs.readFileSync(path.join(d,'output','radial_equilibrium.json'),'utf8'));
  const receipts=dirs.map(d=>fs.readFileSync(path.join(d,'run.json'),'utf8'));
  const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
  process.stdout.write(JSON.stringify(compare(...raw,receipts,sha),null,2)+'\n');
}
