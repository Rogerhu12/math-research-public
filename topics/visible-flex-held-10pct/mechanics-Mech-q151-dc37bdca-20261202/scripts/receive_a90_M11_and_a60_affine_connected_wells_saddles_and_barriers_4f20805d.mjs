import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

function receive(p, d) {
  function check(ok, message) {
    if (!ok) throw Error(message);
  }
  const rules = ['G3', 'G5'];
  const quantities = ['energy_J', 'membrane_J', 'bending_J', 'mid_abs', 'exterior_abs', 'interior_abs'];
  function difference(coarse, fine) {
    const abs = Math.abs(coarse - fine);
    return {coarse, fine, absolute: abs, relative_to_fine: fine === 0 ? null : abs / Math.abs(fine),
      passes_2pct: fine === 0 ? null : abs <= .02 * Math.abs(fine)};
  }
  function series(steps, first, last, parentOf, stateOf) {
    let parent = first;
    const links = [];
    for (const step of steps) {
      const next = stateOf(step);
      check(parentOf(step) === parent && /^[a-f0-9]{64}$/.test(next), 'Discontinuous continuation checkpoint');
      links.push({parent, state:next});
      parent = next;
    }
    check(links.length > 0 && parent === last, 'Wrong final continuation checkpoint');
    return links;
  }
  function paired(kind) {
    const M11 = kind === 'M11';
    const raw = d[kind + '_saddle'];
    const well = d[kind + '_well'];
    const degree = M11 ? 90 : 60;
    const dim = M11 ? 4524 : 3745;
    const fixed = M11 ? 4516 : 3736;
    const wall = well.h_mm;
    const root = M11 ? raw.branch.accepted_root : raw.qualified_root;
    const meas = root.measurement;
    const endState = M11 ? root.source_state : root.actual_G5_checkpoint;
    const start = M11 ? raw.from_same_M11_middle : raw.original_middle;
    const wellStart = M11 ? well.original_common_middle : well.common_middle_state;
    const steps = M11 ? raw.branch.steps : raw.steps;
    const firstSaddle = M11 ? start : d.affine_sections.sections.adaptive_flank.field_and_force.G5.state_sha256;
    check(start === wellStart && wall === meas.h_mm && meas.same_x && raw.role === 'saddle', 'Unequal branch or wall');
    check(raw.status === (M11 ? 'measured_connected_root' : 'solved_on_measured_finite_material_branch'), 'Terminal state incomplete');
    check(M11 ? raw.shared_middle.G5_state === start && root.radial_sign === -1 && root.fixed_section === fixed :
      d.affine_sections.sections.adaptive_flank.parent === start &&
      raw.original_parent_tangents.adaptive_flank.state_sha256 === firstSaddle &&
      raw.preserved_chord_coordinate === well.preserved_chord_coordinate &&
      raw.unresolved_additional_chord.chord_residual_resolved === false &&
      raw.physical_coefficients === dim && raw.allowed_fixed_section === fixed && root.radial_inertia_sign === -1,
      'Wrong starting section or allowed space');
    const saddleLinks = series(steps,firstSaddle,endState,
      s => M11 ? s.parent_state : s.local_continuation.parent_checkpoint,
      s => s.measurement.by_rule.G5.state_sha256);
    for (const step of steps) {
      const m = step.measurement;
      const witness = M11 ? step : step.local_continuation;
      const low = M11 ? witness.G3_solver_parent : witness.literal_G3_parent;
      const high = M11 ? witness.G5_solver_parent : witness.literal_G5_parent;
      const parent = M11 ? witness.parent_state : witness.parent_checkpoint;
      check(step.status === 'measured' && step.continuation_accepted && m.same_x &&
        (M11 ? witness.oriented_increment : witness.oriented_actual_increment) > 0 &&
        low.state_sha256 === parent && high.state_sha256 === m.by_rule.G3.state_sha256 &&
        high.x_sha256 === m.by_rule.G3.x_sha256 && high.predicted_C_mm === m.C_mm &&
        low.incoming_h_mm === wall && high.incoming_h_mm === wall, 'Invalid two-rule continuation');
    }
    const wellLinks = M11 ? series(well.measured_steps,start,well.stationary_point.G5.state,
      s => s.actual_parent,s => s.source_states.find(v=>v.tag === 'G5').state) :
      series(well.steps,start,well.by_rule.G5.state,s => s.parent,s => s.state_G5);
    const max = d.family.reduce((a,b)=>a.Ub_Nmm >= b.Ub_Nmm ? a : b);
    const sameAngle = d.family.find(r => r.alpha_deg === degree);
    const scaling = .001 * (wall / .6) ** 3;
    const familyJ = max.Ub_Nmm * scaling;
    const angleJ = sameAngle.Ub_Nmm * scaling;
    const byRule = {};
    for (const rule of rules) {
      const t = meas.by_rule[rule], s = t.source_observables;
      const progress = d[kind + '_' + rule + '_progress'];
      const idx = d[kind + '_' + rule + '_index'].indexes.full_section;
      const coverage = progress.source_block_coverage.full_section;
      const z = progress.latest_observation;
      const n = rule === 'G3' ? 328 : 556;
      check(progress.status === 'solved' && progress.h_mm === wall && progress.C_mm === meas.C_mm &&
        progress.angle_deg === degree && progress.checkpoint_sha256 === t.state_sha256 &&
        progress.x_sha256 === t.x_sha256 && z.physical_coefficients === dim && z.all_fixed_coefficients === fixed &&
        z.negative === 0 && z.near_zero === 0 && z.fixed_section_minimum_resolved &&
        z.fixed_section_lambda_min === t.minimum_fixed_eigenvalue && t.fixed_section_positive &&
        z.projected_inf === t.section_g_inf && t.section_g_inf < 2e-5 &&
        z.k_N_per_mm === t.k_N_per_mm && z.force_N === t.force_N && t.k_N_per_mm < 0 &&
        z.source_blocks === n && idx.completed === n && idx.total === n &&
        coverage.index_sha256 === idx.sha256 && coverage.contract_sha256 === idx.contract_sha256 &&
        quantities.every(key => s[key] === z[key]), 'Saddle source state, inertia, force or matrix mismatch');
      const ws = M11 ? well.stationary_point[rule] : well.by_rule[rule];
      const w = M11 ? ws.observables : {energy_J:ws.U_J,membrane_J:ws.Um_J,bending_J:ws.Ub_J,
        mid_abs:ws.mid_abs,exterior_abs:ws.exterior_abs,interior_abs:ws.interior_abs};
      const wk = M11 ? ws.relaxed_k_N_per_mm : ws.k_N_per_mm;
      check(ws.source_blocks === n && wk > 0 &&
        (M11 ? ws.projected_inf : ws.g_inf) < 2e-5 &&
        (M11 ? ws.fixed_section_lambda_min : ws.lambda_min_fixed_C_S) > 0, 'Changed minimum classification');
      const saddleAccuracy = M11 ? root.accuracy : root.resolution;
      const wellScale = M11 ? well.local_resolution.local_energy_correction_scales[rule] : well.local_energy_correction_scales_J[rule];
      const saddleScale = saddleAccuracy.local_energy_correction_scales[rule];
      const delta = s.energy_J - w.energy_J, dm = s.membrane_J - w.membrane_J, db = s.bending_J - w.bending_J;
      const output = {well:{state:ws.state,x:ws.x,C_mm:well.C_mm,k_N_per_mm:wk,
          ...Object.fromEntries(quantities.map(k=>[k,w[k]]))},
        saddle:{state:t.state_sha256,x:t.x_sha256,C_mm:meas.C_mm,k_N_per_mm:t.k_N_per_mm,r_N:t.force_N,
          relaxed_r_N:t.relaxed_force_N,dr_dh_N_per_mm:z.dr_dh_N_per_mm,fixed_section_min_eigenvalue:t.minimum_fixed_eigenvalue,
          projected_g_inf:t.section_g_inf,source_blocks:n,full_section_index_sha256:idx.sha256,
          ...Object.fromEntries(quantities.map(k=>[k,s[k]]))},
        delta_U_J:delta,delta_Um_J:dm,delta_Ub_J:db,decomposition_roundoff_J:delta-dm-db,
        local_quadratic_energy_correction_scale_J:wellScale.fixed_face_residual_J+wellScale.radial_residual_J+
          saddleScale.fixed_face_residual_J+saddleScale.radial_residual_J,
        whole_family_ratio:delta/familyJ,angle_ratio:delta/angleJ,
        d_whole_family_ratio_d_log_h:-2*dm/familyJ,d_angle_ratio_d_log_h:-2*dm/angleJ};
      if (M11) {
        const old = d.M9_pair.roots.saddle.source_levels[rule];
        const oldC = d.M9_pair.roots.saddle.C_mm;
        output.adjacent_M9_M11 = {barrier_J:difference(d.M9_pair.barrier[rule].saddle_minus_well_J,delta),
          membrane_difference_J:difference(d.M9_pair.barrier[rule].membrane_difference_J,dm),
          bending_difference_J:difference(d.M9_pair.barrier[rule].bending_difference_J,db),
          saddle:{...Object.fromEntries(quantities.map(k=>[k,difference(old.observables[k],s[k])])),
            C_mm:difference(oldC,meas.C_mm),k_N_per_mm:difference(old.k_N_per_mm,t.k_N_per_mm)},
          well:well.adjacent_M9_M11_roots[rule]};
      }
      byRule[rule] = output;
    }
    return {degree,h_mm:wall,physical_coefficients:dim,fixed_C_S_dimensions:fixed,
      affine_chord_coordinate:M11 ? null : well.preserved_chord_coordinate,
      common_middle_G5:start,well_continuation:wellLinks,saddle_initial_checkpoint:firstSaddle,
      saddle_continuation:saddleLinks,near_full_well_C_mm:well.C_mm,saddle_C_mm:meas.C_mm,
      saddle_force_interval_N:meas.measured_force_interval_N,saddle_slope_interval_N_per_mm:meas.measured_slope_interval_N_per_mm,
      saddle_location_scale_mm:(M11 ? root.accuracy : root.resolution).linearized_distance_mm,
      well_location_scale_mm:M11 ? well.local_resolution.linearized_distance_mm : well.local_linearized_position_scale_mm,
      reference:{reference_h_mm:.6,same_angle_Nmm:sameAngle.Ub_Nmm,same_angle_J:angleJ,
        whole_family_peak_deg:max.alpha_deg,whole_family_Nmm:max.Ub_Nmm,whole_family_J:familyJ},
      by_rule:byRule,source_rule_barrier:difference(byRule.G3.delta_U_J,byRule.G5.delta_U_J),
      archive:p.archives[kind],critical_thickness_mm:null};
  }
  return {a90_M11:paired('M11'),a60_affine:paired('affine'),
    scope:'Both pairs follow measured positive-thickness continuation from their own common section. Local envelope derivatives use U=hM+h^3K and the reference proportional to h^3. The correction scales describe measured residuals at the finite-space roots. The 60 degree pair retains the measured affine chord coefficient. Its extra independent direction on the positive-weight integration nodes remains unresolved. The 90 degree critical thickness and the 60 degree unrestricted critical thickness require separate evidence.',new_physical_evaluations:0};
}

const base = process.argv[2] || '.';
const p = JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_M11_and_a60_affine_connected_wells_saddles_and_barriers_4f20805d.json'),'utf8'));
const d = Object.fromEntries(Object.entries(p.sources).map(([key,source])=>{
  const file = path.join(base,source.path);
  const raw = fs.existsSync(file) ? fs.readFileSync(file) :
    execFileSync('git',['-C',base,'show',source.ref+':./'+source.path],{maxBuffer:100000});
  if (raw.length !== source.bytes || createHash('sha256').update(raw).digest('hex') !== source.sha256) throw Error('Changed '+source.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
