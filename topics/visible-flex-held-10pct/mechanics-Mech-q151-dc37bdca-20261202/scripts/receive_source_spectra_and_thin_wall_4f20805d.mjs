#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function summarize(inputs, documents) {
  const data = Object.fromEntries(inputs.map((entry, i) => [entry.key, documents[i]]));
  const pick = (object, names) => Object.fromEntries(names.map(name => {
    if (!Object.hasOwn(object, name)) throw new Error('Missing source field ' + name);
    return [name, object[name]];
  }));
  const check = (ok, label) => { if (!ok) throw new Error(label); };
  const spectra = {};
  for (const [name, n] of [['well30_M11',7184],['zero90_M11',7183],['full90_M13',9079]]) {
    const doc = data[name];
    check(doc.complete && doc.new_equilibria === 0, name);
    const rules = {};
    for (const rule of ['G3_128','G5_256']) {
      const s = doc.sections[rule], g = s.generalized;
      check(s.complete && g.all_modes_assembled && g.n === n, name + ' ' + rule);
      const row = {
        tangent_sha256:s.sha256, classification:s.classification,
        spectrum:pick(g,['n','lambda_min','lambda_max','negative','near_zero','lowest_eigenpair_residual','sign_gate']),
        stationarity:s.source_stationarity
      };
      if (s.phase_only_interior) row.free_amplitude = s.phase_only_interior;
      if (s.amplitude_release) row.amplitude_release = s.amplitude_release;
      if (s.zero_harmonics) {
        const z = s.zero_harmonics;
        row.zero = pick(z,['canonical_reaction_N','relaxed_force_N','free_registered_projected_inf','free_registered_projected_l2','free_registered_stationarity_pass','focused_45_degree']);
        row.zero.rays = Object.fromEntries(Object.entries(z.rays).map(([angle,v]) => [angle,
          pick(v,['classification','raw_one_sided_derivative_N','relaxed_one_sided_derivative_N','relaxed_ray_stiffness_N_per_mm','finite_section_force_error_bound_N'])]));
      }
      rules[rule] = row;
    }
    spectra[name] = {contract:doc.contract, rules, scope:'Measured fixed section in its original F15 trial space.'};
  }
  const fold_progress = {};
  for (const name of ['fold30_M7','fold45_M7']) {
    const d = data[name], c = d.centers.G3;
    check(!d.both_center_equations_solved && !d.centers.G5 && c.status === 'outer_iteration_budget', name);
    fold_progress[name] = {contract:d.contract, original_M5:d.original,
      G3:{...pick(c,['status','order','K','M','h_mm','C_mm','x_sha256','checkpoint_file','checkpoint_sha256']),
        observation:pick(c.observation,['outer','projected_inf','force_N','k_N_per_mm','fixed_section_lambda_min','negative','near_zero'])},
      center_qualified:false, G5_evaluated:false};
  }
  const w = data.thin005_K81, wall = w.common_wall_barrier;
  check(w.actual_h_mm === .005 && w.M === 5 && w.target_K === 81 && wall.real_pair_both_rules, 'Wall identity');
  const thin005_K81 = {contract:w.contract, h_mm:w.actual_h_mm, M:w.M,
    G3:wall.G3, G5:wall.G5, prescribed_bending_J:wall.prescribed_bending_J,
    source_comparison:pick(wall,['barrier_G3_G5_absolute_J','barrier_G3_G5_relative_to_abs_G5','barrier_source_2pct']),
    same_h_K65_K81_G5:w.same_wall_K65_K81_comparison.G5, thin_limit_verified:w.thin_limit_established};
  const peakDoc = data.thin010_K65_peak;
  check(peakDoc.complete && peakDoc.new_equilibria === 0, 'Membrane peak');
  const thin010_K65_peak = {contract:peakDoc.contract, physical_blocks:peakDoc.physical_blocks,
    states:Object.fromEntries(Object.entries(peakDoc.points).map(([name, v])=>[name,
      pick(v,['h_mm','field','actual_128_256_relative','source_G5_sampled_peak','G5_plus_exact_traces'])]))};
  const d = data.H040_H080_path, histories = [];
  check(d.complete && d.requested === 60 && Object.keys(d.states).length === d.requested, 'Positive path coverage');
  for (const h of ['040','080']) for (const angle of [0,30,45,60,90]) {
    const ids = [3,4,5,6,7,8].map(i => 'H150_h' + h + '-a' + angle + '-i' + String(i).padStart(2,'0'));
    const selected = ids.map(id => d.states[id]);
    check(selected.every(Boolean), 'Missing signed history');
    histories.push({h_mm:Number(h)/100, angle_deg:angle, first_index:3, last_index:8,
      qualified_chain_states:selected.filter(v=>v.chain_source_qualified).length,
      source_observables_2pct:selected.filter(v=>v.rule_2pct).length,
      membrane_and_max_surface_2pct:selected.filter(v=>v.mid_and_both_2pct).length,
      each_surface_2pct:selected.filter(v=>v.each_surface_2pct.quadrature_exterior_abs && v.each_surface_2pct.quadrature_interior_abs).length,
      terminal_x_sha256:selected.at(-1).field.x_sha256});
  }
  return {inputs, spectra, fold_progress, thin005_K81, thin010_K65_peak,
    fixed_C_path:{contract:d.contract, histories, displacement_space_or_stability_assumed:d.source_displacement_space_or_stability_assumed},
    additional_equilibria_or_integrals_by_this_reception:0};
}

const [project,plan,output] = process.argv.slice(2);
if (!project || !plan || !output) throw new Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const inputs = JSON.parse(readFileSync(plan,'utf8')).inputs;
const documents = inputs.map(entry => {
  const raw = readFileSync(resolve(project,entry.path));
  const digest = createHash('sha256').update(raw).digest('hex');
  if (raw.length !== entry.bytes || digest !== entry.sha256) throw new Error('Changed source ' + entry.path);
  return JSON.parse(raw.toString('utf8'));
});
writeFileSync(output,JSON.stringify(summarize(inputs,documents),null,2) + '\n');
