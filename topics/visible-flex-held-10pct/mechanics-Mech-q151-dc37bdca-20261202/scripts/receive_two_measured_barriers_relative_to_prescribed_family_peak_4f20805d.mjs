import fs from 'node:fs';
import crypto from 'node:crypto';

function receive(plan, documents) {
  const {family, a45, a90} = documents;
  function require(check, message) {
    if (!check) throw Error(message);
  }
  function same(a,b) {
    return Number.isFinite(a) && Number.isFinite(b) &&
      Math.abs(a-b) <= 32*Number.EPSILON*Math.max(Math.abs(a), Math.abs(b),Number.MIN_VALUE);
  }
  const peak = family.reduce((best,row)=>row.Ub_Nmm>best.Ub_Nmm?row:best);
  require(plan.reference_wall_mm===.6 && peak.alpha_deg===90 && a45.angle_deg===45 && a90.angle_deg===90,
          'Different family or solved angles');
  require(a45.h_mm===.00285 && a90.h_mm===.00218 &&
          a45.source_status==='solved_on_traced_finite_material_branch' &&
          a90.roots.saddle.common_starting_checkpoint===a90.roots.minimum.common_starting_checkpoint,
          'Different connected branches');
  const reduced = [];
  for (const [angle,source] of [[45,a45],[90,a90]]) {
    const bend = family.find(row=>row.alpha_deg===angle).Ub_Nmm;
    const scale = (source.h_mm/plan.reference_wall_mm)**3/1000;
    const localDenom = bend*scale, familyDenom=peak.Ub_Nmm*scale;
    const pair = angle===45?a45.paired_barrier:null;
    const modes = {};
    for(const tag of ['G3','G5']) {
      const wells = angle===45?pair.by_rule[tag]:a90.barrier[tag];
      const minOb = angle===45?null:a90.roots.minimum.source_levels[tag].observables;
      const sadOb = angle===45?null:a90.roots.saddle.source_levels[tag].observables;
      const minE = angle===45?wells.minimum_J:minOb.energy_J;
      const sadE = angle===45?wells.saddle_J:sadOb.energy_J;
      const dE = sadE-minE;
      const dM = angle===45?wells.saddle_membrane_J-wells.minimum_membrane_J:sadOb.membrane_J-minOb.membrane_J;
      const dB = angle===45?wells.saddle_bending_J-wells.minimum_bending_J:sadOb.bending_J-minOb.bending_J;
      const originalE = angle===45?wells.delta_U_J:wells.saddle_minus_well_J;
      const originalR = angle===45?wells.delta_U_over_reference:wells.fraction_of_prescribed_isometric_bending;
      require(dE>0 && same(dE,originalE) && same(dM,angle===45?wells.delta_membrane_J:wells.membrane_difference_J) &&
              same(dB,angle===45?wells.delta_bending_J:wells.bending_difference_J) &&
              same(originalR,dE/localDenom) && same(localDenom,angle===45?pair.bending_reference_J:
                    a90.reference.isometric_bending_J_at_this_wall), 'Different measured energies or reference');
      const localUncertainty = angle===45?Object.values(wells.minimum_local_energy_correction_scales_J)
          .concat(Object.values(wells.saddle_local_energy_correction_scales_J)).reduce((x,y)=>x+y,0):
          wells.summed_local_energy_correction_scales_J;
      modes[tag]={well_J:minE,saddle_J:sadE,saddle_minus_well_J:dE,membrane_difference_J:dM,
          bending_difference_J:dB,angular_ratio:dE/localDenom,angular_percent:100*dE/localDenom,
          whole_family_ratio:dE/familyDenom,whole_family_percent:100*dE/familyDenom,
          angular_local_d_ratio_d_log_h:-2*dM/localDenom,whole_family_local_d_ratio_d_log_h:-2*dM/familyDenom,
          local_total_energy_correction_scale_J:localUncertainty,
          local_correction_scale_divided_by_whole_family_reference:localUncertainty/familyDenom};
    }
    reduced.push({angle_deg:angle,h_mm:source.h_mm,material_space:angle===45?source.scope:a90.material,
        common_middle_checkpoint_or_field:angle===45?a45.common_middle_field:a90.roots.minimum.common_starting_checkpoint,
        C_minimum_mm:angle===45?pair.minimum_C_mm:a90.roots.minimum.C_mm,
        C_saddle_mm:angle===45?pair.saddle_C_mm:a90.roots.saddle.C_mm,
        local_position_resolution_mm:angle===45?[pair.minimum_position_resolution_mm,pair.saddle_position_resolution_mm]:
          [a90.roots.minimum.local_resolution.linearized_distance_mm,a90.roots.saddle.local_resolution.linearized_distance_mm],
        angular_reference_Nmm_at_reference_wall:bend,angular_reference_J:localDenom,
        whole_family_reference_J:familyDenom,source_modes:modes});
  }
  return {source_ref:plan.source_ref,inputs:plan.original_inputs,reference_wall_mm:plan.reference_wall_mm,
      whole_family_maximum_angle_deg:peak.alpha_deg,whole_family_maximum_bending_Nmm_at_reference_wall:peak.Ub_Nmm,
      definitions:{barrier:'U(saddle)-U(well) on the connected stationary finite-dimensional branch',
         denominators:'B(angle,h) = Ub(angle,0.6 mm) * (h/0.6 mm)^3. Bmax(h) uses the maximum of the registered family.',
         derivative:'At a stationary free-amplitude root, dU/dln(h)=Um+3Ub with the same fixed-phase constraint. For R=DeltaU/B with B proportional to h^3, dR/dln(h)=-2 DeltaUm/B.',
         scope:'Each ratio and derivative belongs to its own angle, positive wall thickness and finite displacement space. The energy and position correction scales describe local numerical resolution.'},
      results:reduced};
}

const plan = JSON.parse(fs.readFileSync(process.argv[2]));
const documents = {};
for (const [key, item] of Object.entries(plan.original_inputs)) {
  const data = fs.readFileSync(item.path);
  if (data.length !== item.bytes || crypto.createHash('sha256').update(data).digest('hex') !== item.sha256) throw Error('Changed source '+item.path);
  documents[key] = JSON.parse(data);
}
const output = JSON.stringify(receive(plan,documents),null,2)+'\n';
if (process.argv[3]) fs.writeFileSync(process.argv[3],output); else process.stdout.write(output);
