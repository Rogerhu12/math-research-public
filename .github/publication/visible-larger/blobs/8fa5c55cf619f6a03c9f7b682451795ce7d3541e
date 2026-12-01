#!/usr/bin/env node
// Exact recovery of completed derived terminal summaries from independent full returns.
// Only JSON field copying, saved-table selection, administrative counts and byte hashes.
// No numerical model, optimization, geometry, AST or original scientific source execution.
import fs from "node:fs";
import path from "node:path";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
const cases={"145":{"target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run145-three-original-corrected-parallel-terminal-returns.json","bytes":64099,"git_blob_sha":"529864a6becdae1009cc6898e62417ab7bc4d588","sha256":"ee9b971e9cc28e69a3a83ccbe272a6fbbb6bcf69fa499a19f5b8172be9a0b45e","restore_commit":"0d1715391ba0feb91dcd769cd4b500b96e178828"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run145-r1152-moving-parallel-callback-repair-cap-and-rim-46402887409-1.json","git_blob_sha":"5bf2063a09f57bc4c0b2598e266942d6862c916c","bytes":59103,"sha256":"610c3bcafdcdc4ece68a17bb5756c2e834f2fc902ea15512438d9c815bd5dc4a","commit":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a"},{"path":"topics/visible-flex-larger-amplitude/notes/run145-r1152-moving-parallel-callback-repair-joint-cartesian-46402887409-1.json","git_blob_sha":"56f62176b0a3fa6e92bba3d9998731bbe2f2dfae","bytes":61016,"sha256":"b55128d28d9826b24ee9cac6cc86cf2d02fca6f23e7a5468364747ab056fa895","commit":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a"},{"path":"topics/visible-flex-larger-amplitude/notes/run145-r1152-moving-parallel-callback-repair-signed-sheets-46402887409-1.json","git_blob_sha":"c19d0d85fa2e5db19d0245968eaa9f1373525a90","bytes":59248,"sha256":"69aeeca2f1071aa4d41df280fcdb579f27b859b89a7ed9945d7098a2ef51d078","commit":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a"},{"role":"complete Run145 repaired R1152 scientific trigger","path":"topics/visible-flex-larger-amplitude/computations/run145-r1152-moving-parallel-callback-repair-request.json","name":"run145-r1152-moving-parallel-callback-repair-request.json","bytes":21123,"sha256":"7ec937e436e4a46bed91f9febee3ee7eefb305e0be65a136096cdcb0a5bfb402","git_blob_sha":"b6a70a00b2520bacf345bddaa3ffe49f47173cc3","commit":"4a6b902be0435d828ebd3b4034ddeda1a48f6693"},{"path":"topics/visible-flex-larger-amplitude/computations/run145-r1152-moving-parallel-callback-repair-complete-delivery.json","bytes":12902,"git_blob_sha":"36bdbdfd9b8c3c1de8378ee20856e1f5d4cfc143","sha256":"5cd084117f6b9e98269b1d0898de927c66c944e86115f30d50374a81b02390a2","commit":"4a6b902be0435d828ebd3b4034ddeda1a48f6693"}],"publication":{"schema":"run145-original-three-corrected-moving-parallel-family-terminal-returns-v1","note_snapshot":"cc4d8851b3651e8abdbebd80bd87cf81fe53103a","request_keys":["role","path","name","bytes","sha256","git_blob_sha"],"delivery_keys":["path","bytes","git_blob_sha","sha256"],"conclusion":"The repaired progress callback allowed the original full physical fits to return. Each family accepted all 5/5/5/6/8/10 training steps and 6/8/10 refit steps. The smallest terminal worst doubled fixed-target Gram error, 0.43578750024610224, occurs on joint-cartesian. All three fitted fields also show sampled focal and normal-chord obstructions and positive normal-ball shortfalls at radius .865, despite macroscopic sampled held ratios and no reported mesh triangle contacts. These original fitted fields miss the target metric tolerance. The exact R1152 zero carrier and the separate R1155 carrier retain their independent mathematical statements.","jobs":[{"id":141793635548,"name":"Run145 cap-and-rim complete physical family","started":"2026-11-30T10:45:04Z","completed":"2026-11-30T11:20:25Z","host_conclusion":"success"},{"id":141793635164,"name":"Run145 joint-cartesian complete physical family","started":"2026-11-30T10:45:04Z","completed":"2026-11-30T11:12:18Z","host_conclusion":"success"},{"id":141793635476,"name":"Run145 signed-sheets complete physical family","started":"2026-11-30T10:45:04Z","completed":"2026-11-30T11:24:08Z","host_conclusion":"success"}],"include_argv":false}},"146":{"target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run146-three-original-r1155-neutral-rail-physical-family-returns.json","bytes":67288,"git_blob_sha":"5e98a2d0dc722ebe9af89da1649cec7dedaeab25","sha256":"f4ffbb4c8a3c30e878b511dda96a6539015ca596f7b56cb0df293bfd6cf77103","restore_commit":"0d1715391ba0feb91dcd769cd4b500b96e178828"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run146-r1155-neutral-rail-cap-and-rim-46414563513-1.json","git_blob_sha":"87092df65a83687f69472bf8ff4576003e8caec4","bytes":60214,"sha256":"0d7e53f28cbb61c4bb657de23302b8f880c3f3c55e702e936c0d3f83dc052194","commit":"2656ef760641c74bcc82de5edc3f4a4523816462"},{"path":"topics/visible-flex-larger-amplitude/notes/run146-r1155-neutral-rail-joint-cartesian-46414563513-1.json","git_blob_sha":"4b406c6edf243156cf0af103ae061ab7fdd0c77e","bytes":59849,"sha256":"05a41c7541770d311176c3e8e5ae2459cb266601deca4d0ce5deb8904a06e535","commit":"2656ef760641c74bcc82de5edc3f4a4523816462"},{"path":"topics/visible-flex-larger-amplitude/notes/run146-r1155-neutral-rail-signed-sheets-46414563513-1.json","git_blob_sha":"3b5e0ed23ec93f1e93900b199b7861f6f2a8cb45","bytes":61163,"sha256":"5b494644b562d8a433c5e09c6d9b4aed77424478ecfb329154745d0df9328287","commit":"2656ef760641c74bcc82de5edc3f4a4523816462"},{"role":"request","path":"topics/visible-flex-larger-amplitude/computations/run146-r1155-neutral-rail-request.json","name":"run146-r1155-neutral-rail-request.json","bytes":18298,"sha256":"ae98f63f60f775e1ddec9cd683d3e01e0bcd25ee320e69c7f9436545f5758060","git_blob_sha":"be6a88fc9e9707a0aa5be804104a1eb06e298969","commit":"10ecbad76a9e29bce0039d08d772eb194cc70ed8"},{"role":"complete-delivery","path":"topics/visible-flex-larger-amplitude/computations/run146-r1155-neutral-rail-complete-delivery.json","name":"run146-r1155-neutral-rail-complete-delivery.json","bytes":14612,"sha256":"4712b8f0e8e30710b77dc84d6b643f19ea7c24b9064ecc7c57df0aaac0e98f88","git_blob_sha":"955c12e1cc9ad1e759a6ceafc9dc47ef4353d116","commit":"10ecbad76a9e29bce0039d08d772eb194cc70ed8"}],"publication":{"schema":"run146-original-three-physical-family-terminal-returns-v1","note_snapshot":"2656ef760641c74bcc82de5edc3f4a4523816462","request_keys":["role","path","name","bytes","sha256","git_blob_sha"],"delivery_keys":["role","path","name","bytes","sha256","git_blob_sha"],"conclusion":"All three original R1155-carrier fits returned from the full fixed-R1152-metric budget. Their finest terminal doubled-grid maximum fixed Gram errors are 0.389841314457528 (cap-and-rim), 0.38958736756507883 (joint-cartesian) and 0.3906338380949842 (signed-sheets). Each returned fit has sampled principal curvature and ordered normal-chord values above 1/.865 and a positive .865 signed-ball shortfall. The maximum registered finite held lower ratios are 0.17751119182029793, 0.1774969423886577 and 0.17748444145009795. These lower bounds do not decide the smooth held distance. All 21 original whole meshes match their index. The numerical fixed-metric discrepancies exclude these fitted words; they do not settle existence.","jobs":[{"id":141833825709,"name":"Run146 cap-and-rim complete physical family","started":"2026-11-30T12:01:06Z","completed":"2026-11-30T12:58:40Z","host_conclusion":"success"},{"id":141833825294,"name":"Run146 joint-cartesian complete physical family","started":"2026-11-30T12:01:06Z","completed":"2026-11-30T13:11:14Z","host_conclusion":"success"},{"id":141833825975,"name":"Run146 signed-sheets complete physical family","started":"2026-11-30T12:01:06Z","completed":"2026-11-30T13:38:10Z","host_conclusion":"success"}],"include_argv":true}}};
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
const a=process.argv.slice(2);
if(a.length!==6||a[0]!=="--run"||!Object.hasOwn(cases,a[1])||a[2]!=="--repo"||a[4]!=="--output")throw Error("Usage: --run 145|146 --repo REPOSITORY --output FRESH_FILE");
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
const result=projectSuccessfulFamilies(docs[3],docs.slice(0,3),binding.inputs,binding.publication,columns,sha256);
const raw=Buffer.from(JSON.stringify(result)+"\n");check(raw,binding.target);
fs.writeFileSync(output,raw,{flag:"wx"});
process.stdout.write(JSON.stringify({completed:true,run:which,operation:"exact projection of existing full returned fields",
  output,bytes:raw.length,sha256:sha256(raw),git_blob_sha:binding.target.git_blob_sha,
  complete_fixed_inputs:binding.inputs.length,scientific_execution:false})+"\n");
