#!/usr/bin/env node
// Exact recovery of completed derived terminal summaries from independent full returns.
// Only JSON field copying, saved-table selection, administrative counts and byte hashes.
// No numerical model, optimization, geometry, AST or original scientific source execution.
import fs from "node:fs";
import path from "node:path";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
const cases={"144":{"target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run144-three-original-thick-dwell-terminal-returns.json","bytes":36864,"git_blob_sha":"61a582e1a17e628b2489df0b490ac187a5ca334b","sha256":"936211c8ca099c4443eea6f1b821249f0e64e1425ff1ec689a89aca2ce10c58d","restore_commit":"0d1715391ba0feb91dcd769cd4b500b96e178828"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run144-thick-dwell-spatial-spheres-alternating-twist-46402860968-1.json","bytes":40236,"git_blob_sha":"db9a577caee5fea20ad4d5e35ddcf36bc106dc46","sha256":"b5705ce02ebc4a0f609c3977a71a1a036af6f923836b8df076f81ee5714f65f8","commit":"f3c70a0ab13abdcddf77c303f6d758401e6d0d59"},{"path":"topics/visible-flex-larger-amplitude/notes/run144-thick-dwell-spatial-spheres-distributed-corrugation-46402860968-1.json","bytes":38375,"git_blob_sha":"6848993e3c1a095821afa178820682830833156d","sha256":"c2c25a30f473b92064d5b8b62c4b9f79f463f8de24f4e9a8b1b3fd3393a6d648","commit":"f3c70a0ab13abdcddf77c303f6d758401e6d0d59"},{"path":"topics/visible-flex-larger-amplitude/notes/run144-thick-dwell-spatial-spheres-travelling-front-46402860968-1.json","bytes":36262,"git_blob_sha":"5b9c2d747afb7687c1354d1d515242b67357815d","sha256":"597cfaf5579b998692660df31cbf61336537f014260fb0b05c9086d8f53f0423","commit":"f3c70a0ab13abdcddf77c303f6d758401e6d0d59"},{"path":"topics/visible-flex-larger-amplitude/computations/run144-thick-dwell-spatial-spheres-request.json","bytes":12874,"git_blob_sha":"5171acbb3c2504fcff0098bcd452715501ca7f69","sha256":"03561bbac48c5c91470e26d85bfa08a05a00e0109eb55822debb0458ad9f5d03","commit":"d548bc172f0c322adc9f49edb280539dcb1ad66c"}],"publication":{"schema":"run144-three-original-terminal-returns-v1","snapshot":"f3c70a0ab13abdcddf77c303f6d758401e6d0d59","finding":"The corrected scan returned all four quantities in all three original workers. Every requested training, fixed-word replay, and fixed-initial refit returned complete. All 207 geometry phases and 21 complete mesh identities were returned, with fitted selections for each family. The minimum over families of the terminal worst sampled original-target normalized Gram error is 0.017000900534482076. The minimum sampled focal and normal-chord radii of alternating-twist and distributed-corrugation fall below one tenth of the sampled initial diameter. Travelling-front clears one tenth on these finite diagnostics, with worst sampled fixed-original Gram 0.017288067286415517. All three terminal original-metric sampled errors exceed 1e-6.","columns":{"stages":["index","status","actual_phases","training_iterations","choice","fit_merit","incoming_merit","retained_merit","field/sha256","fit_field/sha256","whole_extrema/operator/value","retained_extrema/operator/value","identity/name","identity/bytes","identity/sha256"],"fixed":["index","status","actual_phases","same_field_quadrature/same_analytic_input","same_field_quadrature/same_coefficients","same_field_quadrature/orders/0","same_field_quadrature/orders/1","same_field_quadrature/max_abs_position_x_q_xx_xq_qq/0","same_field_quadrature/max_abs_position_x_q_xx_xq_qq/1","same_field_quadrature/max_abs_position_x_q_xx_xq_qq/2","same_field_quadrature/max_abs_position_x_q_xx_xq_qq/3","same_field_quadrature/max_abs_position_x_q_xx_xq_qq/4","same_field_quadrature/max_abs_position_x_q_xx_xq_qq/5","whole_extrema/operator/value","identity/name","identity/bytes","identity/sha256"],"refit":["index","status","actual_phases","start_field/sha256","field/sha256","whole_extrema/operator/value","whole_extrema/meridian/value","whole_extrema/mixed/value","whole_extrema/hoop/value","identity/name","identity/bytes","identity/sha256"]},"jobs":[{"name":"Run144 alternating-twist complete physical family","id":141793545107,"host_start":"2026-11-30T10:44:53Z","host_end":"2026-11-30T11:11:54Z","host_conclusion":"success"},{"name":"Run144 distributed-corrugation complete physical family","id":141793545683,"host_start":"2026-11-30T10:44:53Z","host_end":"2026-11-30T11:11:50Z","host_conclusion":"success"},{"name":"Run144 travelling-front complete physical family","id":141793545630,"host_start":"2026-11-30T10:44:54Z","host_end":"2026-11-30T11:15:07Z","host_conclusion":"success"}]}},"145":{"target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run145-three-original-corrected-parallel-terminal-returns.json","bytes":64099,"git_blob_sha":"529864a6becdae1009cc6898e62417ab7bc4d588","sha256":"ee9b971e9cc28e69a3a83ccbe272a6fbbb6bcf69fa499a19f5b8172be9a0b45e","restore_commit":"0d1715391ba0feb91dcd769cd4b500b96e178828"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run145-r1152-moving-parallel-callback-repair-cap-and-rim-46402887409-1.json","git_blob_sha":"5bf2063a09f57bc4c0b2598e266942d6862c916c","bytes":59103,"sha256":"610c3bcafdcdc4ece68a17bb5756c2e834f2fc902ea15512438d9c815bd5dc4a","commit":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a"},{"path":"topics/visible-flex-larger-amplitude/notes/run145-r1152-moving-parallel-callback-repair-joint-cartesian-46402887409-1.json","git_blob_sha":"56f62176b0a3fa6e92bba3d9998731bbe2f2dfae","bytes":61016,"sha256":"b55128d28d9826b24ee9cac6cc86cf2d02fca6f23e7a5468364747ab056fa895","commit":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a"},{"path":"topics/visible-flex-larger-amplitude/notes/run145-r1152-moving-parallel-callback-repair-signed-sheets-46402887409-1.json","git_blob_sha":"c19d0d85fa2e5db19d0245968eaa9f1373525a90","bytes":59248,"sha256":"69aeeca2f1071aa4d41df280fcdb579f27b859b89a7ed9945d7098a2ef51d078","commit":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a"},{"role":"complete Run145 repaired R1152 scientific trigger","path":"topics/visible-flex-larger-amplitude/computations/run145-r1152-moving-parallel-callback-repair-request.json","name":"run145-r1152-moving-parallel-callback-repair-request.json","bytes":21123,"sha256":"7ec937e436e4a46bed91f9febee3ee7eefb305e0be65a136096cdcb0a5bfb402","git_blob_sha":"b6a70a00b2520bacf345bddaa3ffe49f47173cc3","commit":"4a6b902be0435d828ebd3b4034ddeda1a48f6693"},{"path":"topics/visible-flex-larger-amplitude/computations/run145-r1152-moving-parallel-callback-repair-complete-delivery.json","bytes":12902,"git_blob_sha":"36bdbdfd9b8c3c1de8378ee20856e1f5d4cfc143","sha256":"5cd084117f6b9e98269b1d0898de927c66c944e86115f30d50374a81b02390a2","commit":"4a6b902be0435d828ebd3b4034ddeda1a48f6693"}],"publication":{"schema":"run145-original-three-corrected-moving-parallel-family-terminal-returns-v1","note_snapshot":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a","request_keys":["role","path","name","bytes","sha256","git_blob_sha"],"delivery_keys":["path","bytes","git_blob_sha","sha256"],"conclusion":"The repaired progress callback allowed the original full physical fits to return. Each family accepted all 5/5/5/6/8/10 training steps and 6/8/10 refit steps. The smallest terminal worst doubled fixed-target Gram error, 0.43578750024610224, occurs on joint-cartesian. All three fitted fields also show sampled focal and normal-chord obstructions and positive normal-ball shortfalls at radius .865, despite macroscopic sampled held ratios and no reported mesh triangle contacts. These original fitted fields miss the target metric tolerance. The exact R1152 zero carrier and the separate R1155 carrier retain their independent mathematical statements.","jobs":[{"id":141793635548,"name":"Run145 cap-and-rim complete physical family","started":"2026-11-30T10:45:04Z","completed":"2026-11-30T11:20:25Z","host_conclusion":"success"},{"id":141793635164,"name":"Run145 joint-cartesian complete physical family","started":"2026-11-30T10:45:04Z","completed":"2026-11-30T11:12:18Z","host_conclusion":"success"},{"id":141793635476,"name":"Run145 signed-sheets complete physical family","started":"2026-11-30T10:45:04Z","completed":"2026-11-30T11:24:08Z","host_conclusion":"success"}],"include_argv":false}},"146":{"target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run146-three-original-r1155-neutral-rail-physical-family-returns.json","bytes":67288,"git_blob_sha":"5e98a2d0dc722ebe9af89da1649cec7dedaeab25","sha256":"f4ffbb4c8a3c30e878b511dda96a6539015ca596f7b56cb0df293bfd6cf77103","restore_commit":"0d1715391ba0feb91dcd769cd4b500b96e178828"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run146-r1155-neutral-rail-cap-and-rim-46414563513-1.json","git_blob_sha":"87092df65a83687f69472bf8ff4576003e8caec4","bytes":60214,"sha256":"0d7e53f28cbb61c4bb657de23302b8f880c3f3c55e702e936c0d3f83dc052194","commit":"2656ef760641c74bcc82de5edc3f4a4523816462"},{"path":"topics/visible-flex-larger-amplitude/notes/run146-r1155-neutral-rail-joint-cartesian-46414563513-1.json","git_blob_sha":"4b406c6edf243156cf0af103ae061ab7fdd0c77e","bytes":59849,"sha256":"05a41c7541770d311176c3e8e5ae2459cb266601deca4d0ce5deb8904a06e535","commit":"2656ef760641c74bcc82de5edc3f4a4523816462"},{"path":"topics/visible-flex-larger-amplitude/notes/run146-r1155-neutral-rail-signed-sheets-46414563513-1.json","git_blob_sha":"3b5e0ed23ec93f1e93900b199b7861f6f2a8cb45","bytes":61163,"sha256":"5b494644b562d8a433c5e09c6d9b4aed77424478ecfb329154745d0df9328287","commit":"2656ef760641c74bcc82de5edc3f4a4523816462"},{"role":"request","path":"topics/visible-flex-larger-amplitude/computations/run146-r1155-neutral-rail-request.json","name":"run146-r1155-neutral-rail-request.json","bytes":18298,"sha256":"ae98f63f60f775e1ddec9cd683d3e01e0bcd25ee320e69c7f9436545f5758060","git_blob_sha":"be6a88fc9e9707a0aa5be804104a1eb06e298969","commit":"10ecbad76a9e29bce0039d08d772eb194cc70ed8"},{"role":"complete-delivery","path":"topics/visible-flex-larger-amplitude/computations/run146-r1155-neutral-rail-complete-delivery.json","name":"run146-r1155-neutral-rail-complete-delivery.json","bytes":14612,"sha256":"4712b8f0e8e30710b77dc84d6b643f19ea7c24b9064ecc7c57df0aaac0e98f88","git_blob_sha":"955c12e1cc9ad1e759a6ceafc9dc47ef4353d116","commit":"10ecbad76a9e29bce0039d08d772eb194cc70ed8"}],"publication":{"schema":"run146-original-three-physical-family-terminal-returns-v1","note_snapshot":"2656ef760641c74bcc82de5edc3f4a4523816462","request_keys":["role","path","name","bytes","sha256","git_blob_sha"],"delivery_keys":["role","path","name","bytes","sha256","git_blob_sha"],"conclusion":"All three original R1155-carrier fits returned from the full fixed-R1152-metric budget. Their finest terminal doubled-grid maximum fixed Gram errors are 0.389841314457528 (cap-and-rim), 0.38958736756507883 (joint-cartesian) and 0.3906338380949842 (signed-sheets). Each returned fit has sampled principal curvature and ordered normal-chord values above 1/.865 and a positive .865 signed-ball shortfall. The maximum registered finite held lower ratios are 0.17751119182029793, 0.1774969423886577 and 0.17748444145009795. These lower bounds do not decide the smooth held distance. All 21 original whole meshes match their index. The numerical fixed-metric discrepancies exclude these fitted words; they do not settle existence.","jobs":[{"id":141833825709,"name":"Run146 cap-and-rim complete physical family","started":"2026-11-30T12:01:06Z","completed":"2026-11-30T12:58:40Z","host_conclusion":"success"},{"id":141833825294,"name":"Run146 joint-cartesian complete physical family","started":"2026-11-30T12:01:06Z","completed":"2026-11-30T13:11:14Z","host_conclusion":"success"},{"id":141833825975,"name":"Run146 signed-sheets complete physical family","started":"2026-11-30T12:01:06Z","completed":"2026-11-30T13:38:10Z","host_conclusion":"success"}],"include_argv":true}},"147":{"target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run147-three-original-finite-geometry-terminal-results.json","bytes":19887,"git_blob_sha":"8b7bd636852a4140fccb8dcefff8ef9a7055810c","sha256":"4fe6cdf78370b9d317d38f4fc9cb3de553b5b66739b2f5ff94be0eeeecba5dec","restore_commit":"0d1715391ba0feb91dcd769cd4b500b96e178828"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run147-r1155-finite-geometry-cap-and-rim-46418667512-1.json","bytes":75568,"git_blob_sha":"ab97c9e44246066b576b2237dee2ab8e63a8c39f","sha256":"3b0274dfaf41af3ee9c803acf02953b03bb8e2f544ed3f9080b09444767547ac","commit":"9006dc4481320825568968b5a969a15e80415fd7"},{"path":"topics/visible-flex-larger-amplitude/notes/run147-r1155-finite-geometry-joint-cartesian-46418667512-1.json","bytes":72235,"git_blob_sha":"6edb35fe18b41fecc296951e5652d2a576bca819","sha256":"a30e8627cfe89f71ee869c7ecb671efdfb7726108ed65e8430ce933f31c2c7ad","commit":"9006dc4481320825568968b5a969a15e80415fd7"},{"path":"topics/visible-flex-larger-amplitude/notes/run147-r1155-finite-geometry-signed-sheets-46418667512-1.json","bytes":72355,"git_blob_sha":"7a2ef9c73db18e13eb73d83f49588a3f076398a2","sha256":"b1898d5d1a9315f836c1f0fb4aaf79e39e7567acef44d2fe161658b3e5505644","commit":"9006dc4481320825568968b5a969a15e80415fd7"},{"path":"topics/visible-flex-larger-amplitude/computations/run147-r1155-finite-geometry-request.json","bytes":18948,"sha256":"c9617ed578b2bc995a5dc14c6ea1a1158f26dd707be7303b5ba0a94342fb9304","git_blob_sha":"a476a02b1ad8c1375aebf0e1788145a35614bd7a","commit":"fdd44b1857003921c218a457a02f027dbf73fe91"},{"path":"topics/visible-flex-larger-amplitude/computations/run147-r1155-finite-geometry-complete-delivery.json","bytes":16609,"git_blob_sha":"a40715d3160abf7b4b08adc8a058e75501d50fd2","sha256":"9376711625e6aa5c728e2525c6526952d1dd92848fc47221b343587c6916422d","commit":"fdd44b1857003921c218a457a02f027dbf73fe91"}],"publication":{"schema":"run147-three-original-physical-family-terminal-results-and-complete-source-references-v2","snapshot":"9006dc4481320825568968b5a969a15e80415fd7","scope":"All three physical families fitted the R1155 carrier at the original fixed R1152 metric. The sampled fixed-Gram violations are direct witnesses against the target for these three returned fields. The summary records the largest observed lower bound on the held-image Hausdorff ratio. Lower bounds below 0.2 leave the actual full held ratio undecided. Finite normal-ball, curvature and contact rows retain their original measurement scope.","full_native_records":"Each signed original_public_note contains every original stage document identity and its real values, each true remaining or returned solver row, all terminal per-phase detail identities in scientific_documents.terminal.detail_files and every exact compressed mesh, PLY and vertex identity in scientific_documents.terminal.meshes. The host log holds the independent finite receipt under the recorded whole SHA256. Open original documents for individual geometry trials and all fields not transcribed here.","table_columns":{"training":["stage","seed","status","iterations","accepted","last_LSMR_iterations","last_accepted_scale","last_training_peak_gram","last_relative_geometry_violation","doubled_validation_peak_fixed_gram"],"frozen_and_fixed_refit":["level","status","doubled_peak_fixed_gram","doubled_peak_curvature","doubled_peak_ordered_inverse","doubled_last_held_over_D","iterations","accepted","last_relative_geometry_violation","six_jet_differences_from_original"],"terminal_metric_names":["fixed_gram","principal_absmax","ordered_inverse","reported_held_ratio_lower_bound","grip_ratio","grip_motion","largest_ball_shortfall_at_0865","quotient_lower","possible_contacts","face_orientation_errors","largest_seam_jet_gap","area_min"],"terminal_metric_selection":["maximum","maximum","maximum","maximum","minimum","maximum","maximum","maximum","maximum","maximum","maximum","minimum"],"terminal_metric_entry":["value","phase"],"byte_identity":["bytes","sha256"]},"scientific_input_columns":["role","path_relative_to_topic","bytes","git_blob_sha","sha256"],"jobs":[{"id":141847832813,"started":"2026-11-30T12:26:34Z","completed":"2026-11-30T14:32:25Z","conclusion":"success"},{"id":141847833336,"started":"2026-11-30T12:26:34Z","completed":"2026-11-30T14:14:03Z","conclusion":"success"},{"id":141847833325,"started":"2026-11-30T12:26:35Z","completed":"2026-11-30T13:58:19Z","conclusion":"success"}],"original_reported_threshold_relation":true,"path_prefix":"topics/visible-flex-larger-amplitude/"}}};
const columns={"training":["record/status","record/seed","record/optimization_returned","record/solver/iterations","record/solver/accepted","record/solver/last/lsmr_iterations","record/solver/last/peak_gram","record/solver/last/principal_absmax","record/solver/last/ordered_training_inverse","record/solver/last/accepted_scale","record/measurements/native/fixed_gram/0","record/measurements/doubled/fixed_gram/0","record/field/word","record/field/archive/sha256","identity/path","identity/bytes","identity/sha256","record/errors"],"refinement_measurement":["completed_phase_count","initial_D","fixed_gram_value_phase_address","principal_absmax_value_phase_address","ordered_inverse_value_phase_addresses","terminal_held_over_D","terminal_grip_over_D"],"whole_meshes":["phase","compressed_bytes","compressed_sha256","actual_ply_bytes","actual_ply_sha256","actual_vertices_le_f64_sha256"],"terminal_extrema":["minimum","minimum_phase","maximum","maximum_phase"]};
function projectSuccessfulFamilies(request,notes,ids,facts,columns,hash){
  const pick=(v,keys)=>Object.fromEntries(keys.map(k=>[k,v[k]]));
  function training(n){
    const t=n.scientific_documents.typed_complete_row_tables.stage;
    const selected=columns.training.map(p=>t.column_paths.findIndex(q=>q.join("/")===p));
    if(selected.some(j=>j<0)||t.presence_patterns.some(p=>p.absent.length))throw Error("Original full stage schema differs");
    return t.values.map(v=>{if(v.length!==t.column_paths.length)throw Error("Original row differs");return selected.map(j=>v[j]);});
  }
  function measured(m){return [m.n,m.D0,m.fixed_gram,m.principal_absmax,m.ordered_inverse,m.last.held_ratio,m.last.grip_ratio];}
  function frozen(x){return {identity:x.identity,id:x.record.id,status:x.record.status,
    requested_phases:x.record.requested_phases,errors:x.record.errors,field:x.record.field,
    native:measured(x.record.measurements.native),doubled:measured(x.record.measurements.doubled)};}
  function refit(x){
    const r=x.record;
    if(facts.include_argv)return {identity:x.identity,id:r.id,status:r.status,
      requested_phases:r.requested_phases,optimization_returned:r.optimization_returned,errors:r.errors,
      field:r.field,solver:r.solver,vs_original:r.vs_original,vs_preceding_refit:r.vs_preceding_refit,
      native:measured(r.measurements.native),doubled:measured(r.measurements.doubled)};
    return {...frozen(x),optimization_returned:r.optimization_returned,solver:r.solver,
      vs_original:r.vs_original,vs_preceding_refit:r.vs_preceding_refit};
  }
  function terminal(x){
    const r={index:x.identity,requested_phases:x.requested_phases,completed_phases:x.completed_phases,
      geometry_reports:x.geometry_reports,requested_meshes:x.requested_meshes,
      meshes_verified:x.meshes.filter(m=>m.agrees_with_index===true).length,
      whole_meshes:x.meshes.map(m=>[m.phase,m.bytes,m.sha256,m.actual_ply_bytes,m.actual_ply_sha256,m.actual_vertex_le_f64_sha256]),
      errors:x.errors,phase_errors:x.phase_errors,initial_mesh_D:x.initial_mesh_D,
      extrema_by_mode:Object.fromEntries(["doubled","native"].map(kind=>[kind,Object.fromEntries(
        Object.entries(x.extrema[kind]).map(([name,v])=>[name,columns.terminal_extrema.map(k=>v[k])]))])),
      terminal_phase_detail_files:x.detail_files.length};
    if(facts.include_argv)r.detail_file_identities_in_original_public_note="scientific_documents.terminal.detail_files";
    else r.canonical_detail_identity_table_SHA256=hash(JSON.stringify(x.detail_files));
    r.worst_addresses=x.worst_addresses;return r;
  }
  const count=fn=>notes.reduce((a,n)=>a+fn(n),0),first=notes[0],counts={};
  if(facts.include_argv)counts.returned_families=notes.length;
  Object.assign(counts,{completed_families:notes.filter(n=>n.terminal===true&&n.child_returncode===0).length,
    complete_training:count(n=>training(n).filter(r=>r[0]==="complete").length),
    complete_same_word_frozen:count(n=>n.scientific_documents.frozen.filter(x=>x.record.status==="complete").length),
    complete_fixed_original_refit:count(n=>n.scientific_documents.refit.filter(x=>x.record.status==="complete").length),
    terminal_phases:count(n=>n.scientific_documents.terminal.completed_phases),
    terminal_finest_whole_meshes:count(n=>n.scientific_documents.terminal.meshes.length)});
  return {schema:facts.schema,run:Number(first.run),attempt:Number(first.attempt),source_commit:first.source_commit,
    original_run_url:"https://github.com/Rogerhu12/math-research-public/actions/runs/"+first.run,
    public_note_snapshot:facts.note_snapshot,request:pick(ids[3],facts.request_keys),
    source_and_parameters:Object.values(request.scientific_inputs),complete_delivery:pick(ids[4],facts.delivery_keys),
    counts,conclusion:facts.conclusion,table_columns:columns,
    families:notes.map((n,i)=>{
      const d=n.scientific_documents;
      const out={family:n.matrix_family,job:facts.jobs[i],pid:n.child_pid,child_started:n.child_started_utc,
        child_returned:n.child_returned_utc,exit_code:n.child_returncode};
      if(facts.include_argv)out.argv=n.command;
      Object.assign(out,{argv_sha256:n.command_identity_sha256,
        original_public_note:pick(ids[i],["path","git_blob_sha","bytes","sha256"]),
        matched_frozen_roles:Object.values(n.complete_public_source_bindings.matching_frozen_roles_by_worktree_root)[0],
        actual_source_binding_returned:n.complete_public_source_bindings.actual_source_mapping_was_returned,
        original_runner_inventory:n.whole_runner_field_files,original_stdout_stderr:n.stdout_stderr,
        original_single_finite_receipt:n.original_finite_terminal_receipt_in_actions_log,
        immutable_original:d.frozen_target,training:training(n),frozen:d.frozen.map(frozen),
        fixed_original_refit:d.refit.map(refit),family_return:d.family_end,terminal:terminal(d.terminal)});
      return out;
    })};
}
function projectDwell(request,notes,ids,facts){
  const pick=(v,keys)=>Object.fromEntries(keys.map(k=>[k,v[k]]));
  function rows(table,columns){
    const selected=columns.map(p=>table.column_paths.findIndex(q=>q.join("/")===p));
    if(selected.some(j=>j<0))throw Error("Original selected column absent");
    return table.values.map((v,i)=>{
      if(v.length!==table.column_paths.length)throw Error("Original row shape differs");
      const missing=table.presence_patterns[table.row_presence_pattern[i]].absent;
      return selected.map(j=>missing.includes(j)?{absent:true}:v[j]);
    });
  }
  const first=notes[0],families=notes.map((n,i)=>{
    const d=n.scientific_documents,t=d.terminal_indexes[0];
    if(d.terminal_indexes.length!==1)throw Error("Original terminal index differs");
    return {family:n.matrix_family,job:facts.jobs[i],pid:n.child_pid,
      child_start:n.child_started_utc,child_end:n.child_returned_utc,exit_code:n.child_returncode,
      argv_sha256:n.command_identity_sha256,source_binding:n.complete_public_source_bindings.actual_source_mapping_was_returned,
      complete_public_note:pick(ids[i],["path","bytes","git_blob_sha","sha256"]),
      stdout_stderr:n.stdout_stderr,original_runner_inventory:n.whole_runner_field_files,
      complete_original_terminal_actions_receipt:n.original_finite_terminal_receipt_in_actions_log,
      original_family_return:d.family_return,selected_field:d.selected_field,used_unfitted_baseline:d.used_unfitted_baseline,
      terminal_status:d.terminal_status,reader_errors:d.reader_errors,counts:d.observed_counts,
      stages:rows(d.stages,facts.columns.stages),fixed:rows(d.fixed,facts.columns.fixed),refit:rows(d.refit,facts.columns.refit),
      terminal:{index:t.identity,completed_phases:t.completed_phases,errors:t.errors,
        all_original_phase_file_identities:t.all_original_phase_file_identities,meshes:t.meshes,
        extrema_order:["min","min_phase","max","max_phase"],
        extrema:Object.fromEntries(Object.entries(t.extrema).map(([name,v])=>[name,[v.minimum,v.minimum_phase,v.maximum,v.maximum_phase]]))}};
  });
  const count=fn=>families.reduce((a,f)=>a+fn(f),0);
  return {schema:facts.schema,actual_public_source:first.source_commit,run:Number(first.run),attempt:Number(first.attempt),
    url:"https://github.com/Rogerhu12/math-research-public/actions/runs/"+first.run,public_note_snapshot:facts.snapshot,
    parameters:pick(request.scientific_inputs.parameters,["path","bytes","git_blob_sha","sha256"]),
    request:pick(ids[3],["path","bytes","git_blob_sha","sha256"]),immutable_scientific_inputs:request.scientific_inputs,
    counts:{families:families.length,training_complete:count(f=>f.stages.filter(r=>r[1]==="complete").length),
      unchanged_fixed_replays_complete:count(f=>f.fixed.filter(r=>r[1]==="complete").length),
      fixed_initial_refits_complete:count(f=>f.refit.filter(r=>r[1]==="complete").length),
      ordered_terminal_phases:count(f=>f.terminal.completed_phases),actual_multi_phase_meshes:count(f=>f.terminal.meshes.length)},
    finding:facts.finding,columns:facts.columns,families};
}
function projectFiniteGeometry(request,notes,ids,facts){
  const pick=(v,keys)=>Object.fromEntries(keys.map(k=>[k,v[k]])),pair=x=>[x.bytes,x.sha256];
  function training(n){
    const t=n.scientific_documents.typed_complete_row_tables.stage;
    const names=["record/stage","record/seed","record/status","record/solver/iterations","record/solver/accepted",
      "record/solver/last/lsmr_iterations","record/solver/last/accepted_scale","record/solver/last/peak_gram",
      "record/solver/last/geometry_relative_violation_after","record/measurements/doubled/fixed_gram/0"];
    const selected=names.map(p=>t.column_paths.findIndex(q=>q.join("/")===p));
    if(selected.some(j=>j<0))throw Error("Original selected stage field missing");
    return t.values.map((v,i)=>{
      const missing=t.presence_patterns[t.row_presence_pattern[i]].absent;
      if(v.length!==t.column_paths.length||selected.some(j=>missing.includes(j)))throw Error("Original selected stage row differs");
      return selected.map(j=>v[j]);
    });
  }
  function refinement(x){
    const r=x.record,m=r.measurements.doubled;
    return [r.id,r.status,m.fixed_gram[0],m.principal_absmax[0],m.ordered_inverse[0],m.last.held_ratio,
      r.solver?.iterations??null,r.solver?.accepted??null,r.solver?.last?.geometry_relative_violation_after??null,
      r.vs_original?.six_jet_max??null];
  }
  function terminal(t){
    const names=facts.table_columns.terminal_metric_names.map(x=>x==="reported_held_ratio_lower_bound"?"held_ratio":x);
    const verified=t.meshes.filter(x=>x.agrees_with_index===true);
    return {index:t.identity,requested_phases:t.requested_phases,completed_phases:t.completed_phases,
      geometry_reports:t.geometry_reports,detail_file_count:t.detail_files.length,requested_meshes:t.requested_meshes,
      verified_mesh_count:verified.length,verified_mesh_phases:verified.map(x=>x.phase),initial_mesh_D:t.initial_mesh_D,
      errors:t.errors,phase_errors:t.phase_errors,
      measured_metrics:Object.fromEntries(["native","doubled"].map(mode=>[mode,names.map((name,i)=>{
        const selection=facts.table_columns.terminal_metric_selection[i],v=t.extrema[mode][name];
        return [v[selection],v[selection+"_phase"]];
      })])),doubled_worst_addresses:t.worst_addresses.doubled};
  }
  const first=notes[0],families=notes.map((n,i)=>{
    const d=n.scientific_documents,a=d.frozen_target.record,b=d.family_end.record;
    return {family:n.matrix_family,original_public_note:pick(ids[i],["path","bytes","git_blob_sha","sha256"]),
      job:facts.jobs[i],pid:n.child_pid,child_started:n.child_started_utc,child_returned:n.child_returned_utc,
      exit:n.child_returncode,argv_sha256:n.command_identity_sha256,numeric_versions:n.actual_numeric_versions,
      actual_source_bindings_verified:n.complete_public_source_bindings.actual_source_mapping_was_returned,
      whole_stdout:pair(n.stdout_stderr),original_finite_receipt:pair(n.original_finite_terminal_receipt_in_actions_log),
      initial_immutable_field:{source_stage:a.source_stage,target_sha256:a.target_sha256,
        field_sha256:a.field.field_identity.sha256,field_archive:pair(a.field.archive)},
      training:training(n),frozen:d.frozen.map(refinement),fixed_original_refit:d.refit.map(refinement),
      selected_terminal:{choice:b.terminal_choice,field_sha256:b.field.field_identity.sha256,archive:pair(b.field.archive),
        report:d.family_end.identity,errors:b.terminal_errors},terminal:terminal(d.terminal)};
  });
  const count=fn=>families.reduce((a,f)=>a+fn(f),0);
  return {schema:facts.schema,run:first.run,attempt:first.attempt,source_commit:first.source_commit,
    original_run_url:"https://github.com/Rogerhu12/math-research-public/actions/runs/"+first.run,main_snapshot:facts.snapshot,
    request:pick(ids[3],["path","bytes","sha256","git_blob_sha"]),complete_delivery:pick(ids[4],["path","bytes","git_blob_sha","sha256"]),
    scientific_input_columns:facts.scientific_input_columns,
    scientific_inputs:Object.entries(request.scientific_inputs).map(([role,x])=>[role,x.path.slice(facts.path_prefix.length),x.bytes,x.git_blob_sha,x.sha256]),
    counts:{families_returned:families.length,child_exit_zero:families.filter(f=>f.exit===0).length,
      complete_training:count(f=>f.training.filter(r=>r[2]==="complete").length),complete_frozen:count(f=>f.frozen.filter(r=>r[1]==="complete").length),
      complete_fixed_original_refit:count(f=>f.fixed_original_refit.filter(r=>r[1]==="complete").length),
      completed_terminal_phases:count(f=>f.terminal.completed_phases),verified_finest_meshes:count(f=>f.terminal.verified_mesh_count)},
    scope:facts.scope,measured_outcome:{doubled_terminal_whole_fixed_gram_maxima_by_family:notes.map(n=>n.scientific_documents.terminal.extrema.doubled.fixed_gram.maximum),
      all_family_doubled_maxima_exceed_1e_minus_6:facts.original_reported_threshold_relation},
    table_columns:facts.table_columns,full_native_records:facts.full_native_records,families,
    argv_template:first.command.map(x=>x.split(first.matrix_family).join("{family}")),scientific_input_path_prefix:facts.path_prefix};
}
const a=process.argv.slice(2);
if(a.length!==6||a[0]!=="--run"||!Object.hasOwn(cases,a[1])||a[2]!=="--repo"||a[4]!=="--output")throw Error("Usage: --run 144|145|146|147 --repo REPOSITORY --output FRESH_FILE");
const which=a[1],repo=path.resolve(a[3]),output=path.resolve(a[5]),binding=cases[which];
if(fs.existsSync(output))throw Error("Output must be a new file");
const hash=(kind,b)=>createHash(kind).update(b).digest("hex");
const sha256=b=>hash("sha256",b);
function check(raw,id){
  const git=hash("sha1",Buffer.concat([Buffer.from("blob "+raw.length+"\0"),raw]));
  if(raw.length!==id.bytes||sha256(raw)!==id.sha256||git!==id.git_blob_sha)throw Error("Whole bytes differ: "+id.path);
}
function git(args){return execFileSync("git",["-C",repo,...args],{maxBuffer:100000,stdio:["ignore","pipe","pipe"]});}
function readWhole(id){
  const actual=git(["rev-parse",id.commit+":"+id.path]).toString().trim();
  if(actual!==id.git_blob_sha)throw Error("Fixed Git path differs: "+id.path);
  const size=Number(git(["cat-file","-s",actual]).toString());
  if(size!==id.bytes||size>=100000)throw Error("Expected a complete small original");
  const raw=git(["cat-file","blob",actual]);check(raw,id);return JSON.parse(raw.toString("utf8"));
}
const docs=binding.inputs.map(readWhole);
const result=which==="144"?projectDwell(docs[3],docs.slice(0,3),binding.inputs,binding.publication):
  which==="147"?projectFiniteGeometry(docs[3],docs.slice(0,3),binding.inputs,binding.publication):
  projectSuccessfulFamilies(docs[3],docs.slice(0,3),binding.inputs,binding.publication,columns,sha256);
const raw=Buffer.from(JSON.stringify(result)+"\n");check(raw,binding.target);
fs.writeFileSync(output,raw,{flag:"wx"});
process.stdout.write(JSON.stringify({completed:true,run:which,operation:"exact projection of existing full returned fields",
  output,bytes:raw.length,sha256:sha256(raw),git_blob_sha:binding.target.git_blob_sha,
  complete_fixed_inputs:binding.inputs.length,scientific_execution:false})+"\n");
