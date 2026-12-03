function derive(pair, official, ids, hashes) {
  const c0=8.977422205948898, centers={}, compare={};
  for (const name of ["G3","G5"]) {
    const c=pair.centers[name],o=c.observation;
    centers[name]={status:c.status,x_sha256:c.x_sha256,
      checkpoint_file:c.checkpoint_file,checkpoint_sha256:c.checkpoint_sha256,
      progress_sha256:c.progress_sha256,projected_inf:o.projected_inf,
      force_N:o.force_N,relaxed_radial_force_N:o.relaxed_radial_force_N,
      curvature_N_per_mm:o.k_N_per_mm,fixed_section_dimension:o.all_fixed_coefficients,
      physical_dimension:o.physical_coefficients,lambda_min:o.fixed_section_lambda_min,
      lambda_max:o.fixed_section_lambda_max,positive_fixed_section:o.fixed_section_minimum_resolved,
      dr_dh:o.dr_dh_N_per_mm,dk_dC:o.transversality_observed.dk_dC_N_per_mm2,
      fold_rank_resolved:o.directional_condition.fold_rank_resolved};
  }
  for (const k of ["energy_J","membrane_J","bending_J","mid_abs","exterior_abs","interior_abs"]) {
    const a=pair.centers.G3.observation[k],b=pair.centers.G5.observation[k];
    compare[k]={G3:a,G5:b,relative_to_G5:Math.abs(a-b)/Math.abs(b)};
  }
  return {schema:"q151-actual-native-angle-K21-source-G3-G5-receipt-v1",
    producer:[official.run_id,official.attempt,official.case,ids.artifact_id,ids.zip_sha256].join("/"),
    source_sha:official.source_sha,source_script_sha256:official.script_sha256,
    receipt_sha256:hashes.official,pair_document_sha256:hashes.pair,
    source_plan_sha256:pair.plan_sha256,original_control_grid:[48,128,21,5],
    native_reference_h_mm:ids.reference_h_mm,angle_deg:pair.angle_deg,
    h_mm:pair.centers.G5.h_mm,C_mm:pair.centers.G5.C_mm,
    C_over_C0:pair.centers.G5.C_mm/c0,actual_natural_C_mm:c0,
    same_source_field:pair.same_physical_field,centers,G3_G5_comparisons:compare,
    maximum_primary_radial_relative:Math.max(...Object.values(compare).map(v=>v.relative_to_G5)),
    independent_source_rule_center_qualified:pair.both_center_equations_solved &&
      Math.max(...Object.values(compare).map(v=>v.relative_to_G5))<=.02 &&
      Object.values(centers).every(c=>c.projected_inf<=2e-5 && c.positive_fixed_section),
    original_native_field_recomputed:false,displacement_space_convergence_verified:false,
    source_side_brackets_verified:false,
    scope:"Actual original-48-ring K21 source-rule fold center. Native K25 uses 64 rings and is not its same-control spatial successor. This receipt does not supply a converged critical thickness or source side brackets."};
}

import fs from "node:fs";
import crypto from "node:crypto";
import {pathToFileURL} from "node:url";
export {derive};
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
 const [pairPath,officialPath,idsPath,out]=process.argv.slice(2);
 if(!out)throw new Error("Usage: node reducer.mjs pair.json run.json identity.json output.json");
 const p=fs.readFileSync(pairPath),r=fs.readFileSync(officialPath);
 const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 const ids=JSON.parse(fs.readFileSync(idsPath,"utf8"));
 if(ids.pair_sha256!==hash(p)||ids.official_sha256!==hash(r))throw new Error("Source identity mismatch");
 fs.writeFileSync(out,JSON.stringify(derive(JSON.parse(p),JSON.parse(r),ids,{pair:hash(p),official:hash(r)}),null,2)+"\n");
}
