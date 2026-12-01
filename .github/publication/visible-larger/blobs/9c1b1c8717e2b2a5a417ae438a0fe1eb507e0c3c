#!/usr/bin/env node
// Restore one completed derived summary from four independent full Git inputs.
// Copies saved JSON fields and counts administrative records. No numerical model,
// optimizer, geometry evaluation, AST, artifacts, network, or original solver is run.
import fs from "node:fs";
import path from "node:path";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
const binding={"schema":"ended-run143-summary-reprojection-v1","target":{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-run143-three-original-moving-parallel-terminal-returns.json","bytes":42711,"git_blob_sha":"c74e35036e88464c05341b3ce7f36f77cf8c38c9","sha256":"872d8773bbc8888badb2056cd712a6fce709346a03536cc3a18d0691284e300c","restore_commit":"f2abf8a6c831e44760ba50613e3855d627320459"},"inputs":[{"path":"topics/visible-flex-larger-amplitude/notes/run143-r1152-moving-parallel-thick-spheres-cap-and-rim-46397440638-1.json","bytes":70536,"git_blob_sha":"83b819031cfaa7ca2e285e5d75b6b1dbeebb04ba","sha256":"40fc99a6e76659494e1be707f463a046fd00a804d96464be9624777df4e57302","commit":"86a481b48ff38bbe41966498f8adf1ba4fdb80d8"},{"path":"topics/visible-flex-larger-amplitude/notes/run143-r1152-moving-parallel-thick-spheres-joint-cartesian-46397440638-1.json","bytes":71748,"git_blob_sha":"15c0ee88f78d27cb98875db5fb0868dc1aa24f27","sha256":"31afaf0efd546c0785fe30f6642370c1eab2b4525ef820d4d405ffe108d344dc","commit":"86a481b48ff38bbe41966498f8adf1ba4fdb80d8"},{"path":"topics/visible-flex-larger-amplitude/notes/run143-r1152-moving-parallel-thick-spheres-signed-sheets-46397440638-1.json","bytes":75155,"git_blob_sha":"83ccd88473cfae1d20e2e6a1643d2b435e000c67","sha256":"84b4e075137142792e5514d8016e19b0537a299820fe9be355f0e88c3639cdf9","commit":"86a481b48ff38bbe41966498f8adf1ba4fdb80d8"},{"path":"topics/visible-flex-larger-amplitude/computations/run143-r1152-moving-parallel-thick-spheres-request.json","bytes":19808,"git_blob_sha":"3ca7e3d2283de5541cbd9e66d2d6b1b8a9289c5a","sha256":"f9b2d9f7906ce509839af0358a898a095bb2ceee4653e4a6c26240d2f3adec55","commit":"90c13716b9d9222fb86383c2a5c08f17d86018f6"}]};
const publicationFacts={"schema":"run143-original-three-family-terminal-return-v1","note_snapshot":"86a481b48ff38bbe41966498f8adf1ba4fdb80d8","official_conclusion":"success","jobs":[{"id":141774936835,"name":"Run143 cap-and-rim complete physical family","host_conclusion":"success","host_started":"2026-11-30T10:10:16Z","host_completed":"2026-11-30T10:44:33Z"},{"id":141774937481,"name":"Run143 joint-cartesian complete physical family","host_conclusion":"success","host_started":"2026-11-30T10:10:16Z","host_completed":"2026-11-30T10:58:20Z"},{"id":141774937278,"name":"Run143 signed-sheets complete physical family","host_conclusion":"success","host_started":"2026-11-30T10:10:16Z","host_completed":"2026-11-30T11:11:46Z"}],"conclusion":"All three original jobs completed their original terminal work after their training and fixed-initial-metric refits failed in the original callback. The three frozen replays per family completed. Stage 5 supplied each original target and the terminal field came from fixed-metric-refit-02 on the fallback path. Zero accepted optimizer iterations and zero recorded six-jet change in the three refits per family leave the physical inverse unresolved. The terminal sampled fixed-target Gram error far exceeds 1e-6. Sampled normal-ball, ordered quotient, grip, held and seam diagnostics in this return do not establish the continuum reach or reflection-inclusive noncongruence conditions.","original_callback_fault":"r1152_parallel_inverse.py:179 supplies optimization and r1152_run143_moving_parallel.py:79 supplies optimization again while constructing dict. This return covers the original Run143 only.","terminal_metric_order":["fixed_gram","principal_absmax","ordered_inverse","diameter","grip_motion","grip_ratio","held_ratio","quotient_lower","possible_contacts","largest_ball_shortfall","largest_ball_shortfall_at_0865","face_orientation_errors","invalid_normals","coincident","area_min","largest_seam_jet_gap","required_radius_from_sampled_D","required_radius_from_continuum_D_upper"]};
function projectRun143(request,notes,ids,requestIdentity,facts,hash){
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const pick=(v,keys)=>Object.fromEntries(keys.map(k=>[k,v[k]]));
  function stages(n){
    const t=n.scientific_documents.typed_complete_row_tables.stage;
    return t.row_labels.map((label,i)=>{
      const absent=new Set(t.presence_patterns[t.row_presence_pattern[i]].absent),out={};let cursor=0;
      for(let j=0;j<t.column_paths.length;j++){
        if(absent.has(j))continue;
        const route=t.column_paths[j];let q=out;
        for(let z=0;z<route.length-1;z++){
          const k=route[z];if(!Object.hasOwn(q,k))q[k]=typeof route[z+1]==="number"?[]:{};
          q=q[k];
        }
        q[route.at(-1)]=t.values[i][cursor++];
      }
      if(cursor!==t.values[i].length)throw Error("Table has extra saved values");
      return {label,...out};
    });
  }
  function measurements(m){
    return Object.fromEntries(["native","doubled"].map(kind=>{
      const x=m[kind];
      return [kind,{n:x.n,D0:x.D0,worst_sampled_fixed_gram:x.fixed_gram,
        worst_sampled_abs_principal:x.principal_absmax[0],
        worst_sampled_ordered_inverse:x.ordered_inverse[0],
        terminal_held_ratio:x.last.held_ratio,terminal_grip_ratio:x.last.grip_ratio}];
    }));
  }
  function common(n){
    const d=n.scientific_documents,st=stages(n),term=d.terminal;
    return {
      matched_roles:Object.values(n.complete_public_source_bindings.matching_frozen_roles_by_worktree_root)[0],
      training:st.map(x=>({id:x.label,status:x.record.status,
        optimization_returned:x.record.optimization_returned,iterations:x.record.solver.iterations,
        accepted:x.record.solver.accepted,error_type:x.record.errors[0].type,
        message:x.record.errors[0].message,native_worst:x.record.measurements.native.fixed_gram[0],
        doubled_worst:x.record.measurements.doubled.fixed_gram[0]})),
      frozen:d.frozen.map(x=>({id:x.record.id,status:x.record.status,
        requested_phases:x.record.requested_phases,errors:x.record.errors.map(e=>pick(e,["type","where","message"])),measurements:measurements(x.record.measurements)})),
      refit:d.refit.map(x=>({id:x.record.id,status:x.record.status,
        requested_phases:x.record.requested_phases,errors:x.record.errors.map(e=>pick(e,["type","where","message"])),
        measurements:measurements(x.record.measurements),solver:x.record.solver,
        optimization_returned:x.record.optimization_returned,vs_original:x.record.vs_original,
        vs_preceding_refit:x.record.vs_preceding_refit})),
      terminal:{requested_phases:term.requested_phases,completed_phases:term.completed_phases,
        geometry_reports:term.geometry_reports,requested_meshes:term.requested_meshes,
        completed_meshes:term.meshes.length,verified_mesh_index_entries:term.meshes.filter(x=>x.agrees_with_index===true).length,
        errors:term.errors,phase_errors:term.phase_errors,initial_mesh_D:term.initial_mesh_D,
        extrema_min_phase_max_phase:Object.fromEntries(["native","doubled"].map(kind=>[kind,
          Object.fromEntries(facts.terminal_metric_order.map(metric=>[metric,
            ["minimum","minimum_phase","maximum","maximum_phase"].map(field=>term.extrema[kind][metric][field])]))])),
        detail_file_count:term.detail_files.length}
    };
  }
  const groups=notes.map(common);
  if(!groups.every(g=>same(g,groups[0])))throw Error("The original cross-family equality no longer holds");
  const first=notes[0],budget=request.original_budget;
  const count=fn=>notes.reduce((sum,n)=>sum+fn(n),0);
  const parameter=request.scientific_inputs.parameters;
  return {
    schema:facts.schema,
    scientific_run:{source:first.source_commit,run_id:Number(first.run),attempt:Number(first.attempt),
      url:"https://github.com/Rogerhu12/math-research-public/actions/runs/"+first.run,
      conclusion:facts.official_conclusion,all_three_final_public_notes_read_at:facts.note_snapshot,
      parameter_document:pick(parameter,["path","bytes","git_blob_sha","sha256"]),
      request:pick(requestIdentity,["path","bytes","git_blob_sha","sha256"]),
      exact_scientific_source_and_parameters:Object.values(request.scientific_inputs),original_budget:budget},
    counts:{requested_families:request.family_execution.families.length,
      natural_child_exits_zero:notes.filter(n=>n.child_returncode===0).length,
      training_requested:budget.training_stages,training_numerical_failure:count(n=>stages(n).filter(x=>x.record.status==="numerical_failure").length),
      frozen_requested:budget.frozen_levels,frozen_complete:count(n=>n.scientific_documents.frozen.filter(x=>x.record.status==="complete").length),
      fixed_initial_metric_refits_requested:budget.fixed_original_physical_refits,
      refit_numerical_failure:count(n=>n.scientific_documents.refit.filter(x=>x.record.status==="numerical_failure").length),
      terminal_phases_requested_and_returned:count(n=>n.scientific_documents.terminal.completed_phases),
      whole_phase_meshes_requested_and_returned:count(n=>n.scientific_documents.terminal.meshes.length),
      verified_meshes:count(n=>n.scientific_documents.terminal.meshes.filter(x=>x.agrees_with_index===true).length)},
    conclusion:facts.conclusion,original_callback_fault:facts.original_callback_fault,
    equal_in_all_three_families_after_comparing_rows:groups[0],
    families:notes.map((n,i)=>{
      const d=n.scientific_documents;
      return {family:n.matrix_family,job:facts.jobs[i],pid:n.child_pid,exit:n.child_returncode,
        child_started_utc:n.child_started_utc,child_returned_utc:n.child_returned_utc,
        argv_sha256:n.command_identity_sha256,source_binding_returned:n.complete_public_source_bindings.actual_source_mapping_was_returned,
        original_complete_public_note:{name:ids[i].path.split("/").at(-1),bytes:ids[i].bytes,git_blob_sha:ids[i].git_blob_sha,sha256:ids[i].sha256},
        stdout_stderr:n.stdout_stderr,complete_first_hand_terminal_receipt:n.original_finite_terminal_receipt_in_actions_log,
        original_whole_inventory:n.whole_runner_field_files,immutable_original:d.frozen_target,
        training:stages(n).map(x=>({id:x.label,seed:x.record.seed,field_sha256:x.record.field.word,
          original_report:pick(x.identity,["path","bytes","sha256"])})),
        frozen:d.frozen.map(x=>({id:x.record.id,source_report:x.identity,field:x.record.field})),
        refit:d.refit.map(x=>({id:x.record.id,source_report:x.identity,field:x.record.field})),
        family_return:d.family_end,terminal:{index:d.terminal.identity,
          requested_phase_meshes:d.terminal.meshes.map(x=>[x.phase,x.sha256,x.actual_ply_sha256,x.actual_vertex_le_f64_sha256]),
          complete_terminal_detail_identity_table_sha256:hash(JSON.stringify(d.terminal.detail_files))}}
    }),
    original_mesh_column_order:["phase","index_summary_sha256","actual_ply_sha256","actual_vertex_le_f64_sha256"],
    terminal_extrema_order:["minimum","minimum_phase","maximum","maximum_phase"]
  };
}
const argv=process.argv.slice(2);
if(argv.length!==4||argv[0]!=="--repo"||argv[2]!=="--output")throw Error("Usage: --repo REPOSITORY --output FRESH_FILE");
const repo=path.resolve(argv[1]),output=path.resolve(argv[3]);
if(fs.existsSync(output))throw Error("Output must be a new file");
const digest=(kind,data)=>createHash(kind).update(data).digest("hex");
const sha256=x=>digest("sha256",x);
function check(raw,id){
  if(raw.length!==id.bytes||sha256(raw)!==id.sha256||
     digest("sha1",Buffer.concat([Buffer.from("blob "+raw.length+"\0"),raw]))!==id.git_blob_sha)throw Error("Complete bytes differ: "+id.path);
}
function git(args){return execFileSync("git",["-C",repo,...args],{maxBuffer:100000,stdio:["ignore","pipe","pipe"]});}
function readWhole(id){
  const actual=git(["rev-parse",id.commit+":"+id.path]).toString().trim();
  if(actual!==id.git_blob_sha)throw Error("Fixed path differs: "+id.path);
  const size=Number(git(["cat-file","-s",actual]).toString());
  if(size!==id.bytes||size>=100000)throw Error("Not the declared complete small input");
  const raw=git(["cat-file","blob",actual]);check(raw,id);return JSON.parse(raw.toString("utf8"));
}
const inputs=binding.inputs.map(readWhole);
const result=projectRun143(inputs[3],inputs.slice(0,3),binding.inputs.slice(0,3),binding.inputs[3],publicationFacts,sha256);
const raw=Buffer.from(JSON.stringify(result)+"\n");check(raw,binding.target);
fs.writeFileSync(output,raw,{flag:"wx"});
process.stdout.write(JSON.stringify({completed:true,operation:"literal field projection of existing complete original returns",output,
  bytes:raw.length,sha256:sha256(raw),git_blob_sha:binding.target.git_blob_sha,full_input_count:binding.inputs.length,
  scientific_execution:false})+"\n");
