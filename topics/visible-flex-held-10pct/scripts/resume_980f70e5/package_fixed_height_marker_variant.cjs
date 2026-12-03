/* R300 actual marker-only export. Consume the saved complete original bundle
   and its independently checked all-material support offsets. The unmarked
   positions, exact material labels, original topology, fields and seams are
   never evaluated or changed here. The fixed marked metric is explicitly new. */
"use strict";
const IDS=Object.freeze({
 parent_delivery:"dbd8f9b92a4e0ac87fd1d21c28ab76be10d3e88d6ceba2392afa482f5b58c7fb",
 parent_ledger:"3114c111b083b12b0b76b5b6c0d4a821e1e43fdb97f419dcd3bd37a3a79605c3",
 parent_recipe:"7ed28d6217fe73cb40310b6829e218a580010119df7ce3a168330e656c97f42f",
 parent_terminal_recipe:"461ebce5bf4e1bedfabd5e25856d7fa2364c2f89e0d97b31f44d08a393180340",
 parent_mesh:"9a7a464545458063b44954f7d521cf9f354403b1f358022a2dfc3dd776562454",
 support_report:"398efe7908af875364f2553924f6ff1b2254bb54d244c7e3d9584ce101579f3e",
 active_supports:"6b5b58f4bbb0b3d6900881aa10e4e34611e1e53f4310e871924ad969cc0f0fd3",
 offsets:"7fe06339b6771421f023882fb85b4d331d3065143bb60ebfd2f00321d6c5e192",
 offsets_gzip:"f2fca3e8632e40994ae6e2661fa8c4906986faff9448628a14b582ab09ae68ae",
 variant_source:"76cd97df0171cd756db7b110be3578f261e5ceee749e9b2c6aee652584e48da8",
 inspector_source:"65a7732d770a64375ac2a25918616d70905751955dfe4e535fc8b10699b53f90",
 ledger_source:"543a1acd87afa349edee666efa7995907e689c00bdc83e5093928898c9a9f0c6",
 original_audit_source:"53bfbe3cd68a2cc3ac96d637f7de43cdfe8ce2b77e94e259a2dcede0e0c3d804",
 writer_source:"bfd991bcabe38de667a23d1172cdeb07a12dcd1772a57b31a2160a28e5f37c57",
 family_source:"869f000edaa0c57b502420da75fbcce136f42438504c5c01eb088cb42c56145e",
 replay_source:"9327541966ea13adf06ad9fd59c8fa8e4ddb97121d2946798504d3b54f67461a"
});
function run(parentRoot,supportRoot,outDir){
 const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),
 hash=b=>crypto.createHash("sha256").update(b).digest("hex"),sha=p=>hash(fs.readFileSync(p)),need=(x,m)=>{if(!x)throw Error(m);};
 function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);}
 function find(root,name,wanted){const a=walk(path.resolve(root)).filter(p=>path.basename(p)===name&&sha(p)===wanted);need(a.length===1,"One exact saved input is required: "+name);return a[0];}
 const parentFile=find(parentRoot,"delivery.json",IDS.parent_delivery),parent=path.dirname(parentFile),supportFile=find(supportRoot,"support-inspection.json",IDS.support_report),support=path.dirname(supportFile),out=path.resolve(outDir);
 need(!fs.existsSync(path.join(out,"delivery.json")),"Preserve an existing complete variant delivery");
 const sourceFiles={
  "fixed_height_marker_variant.cjs":"variant_source","inspect_fixed_height_marker_supports.cjs":"inspector_source",
  "write_bf5e_marker_variant_ledger.cjs":"ledger_source","package_bf5e_registered_family.cjs":"original_audit_source",
  "registered_family_mesh.cjs":"writer_source","registered_closed_family.cjs":"family_source","replay_registered_finite_mesh.cjs":"replay_source"
 };
 for(const [name,key]of Object.entries(sourceFiles))need(sha(path.join(__dirname,name))===IDS[key],"Changed saved consumer source: "+name);
 const family=require("./registered_closed_family.cjs"),variant=require("./fixed_height_marker_variant.cjs"),ledger=require("./write_bf5e_marker_variant_ledger.cjs"),
 audit=require("./package_bf5e_registered_family.cjs"),writer=require("./registered_family_mesh.cjs");
 const old=JSON.parse(fs.readFileSync(parentFile)),report=JSON.parse(fs.readFileSync(supportFile));
 const originalRecipePath=path.join(parent,"mesh/family-recipe.json"),terminalRecipePath=path.join(parent,"family-recipe-with-terminal-certificate.json"),
 parentLedgerPath=path.join(parent,"closure-ledger.json"),parentMeshPath=path.join(parent,"mesh/mesh.json");
 for(const [p,want]of[[originalRecipePath,IDS.parent_recipe],[terminalRecipePath,IDS.parent_terminal_recipe],[parentLedgerPath,IDS.parent_ledger],[parentMeshPath,IDS.parent_mesh]])need(sha(p)===want,"Changed exact parent recipe or certificate");
 const recipe=JSON.parse(fs.readFileSync(originalRecipePath)),parentLedger=JSON.parse(fs.readFileSync(parentLedgerPath)),parentMesh=JSON.parse(fs.readFileSync(parentMeshPath)),definitionPath=path.join(__dirname,"parameters/bf5e-fixed-height-marker-variant/definition.json");
 need(sha(definitionPath)===variant.DEFINITION_FILE_SHA,"Different final fixed definition");
 const definition=JSON.parse(fs.readFileSync(definitionPath));variant.validateDefinition(definition);
 need(hash(variant.canonical(definition))===variant.METRIC_ID,"Different new fixed metric");
 need(old.marked_metric_sha256===family.MARKED_METRIC&&old.files.length===5&&old.terminal_ledger_sha256===IDS.parent_ledger&&old.terminal_tolerance_met===true,"Different original completed family");
 need(report.parent_delivery_sha256===IDS.parent_delivery&&report.parent_ledger_sha256===IDS.parent_ledger&&report.parent_recipe_sha256===IDS.parent_recipe&&report.new_fixed_marked_metric===variant.METRIC_ID&&report.source_sha256===IDS.inspector_source&&report.variant_source_sha256===IDS.variant_source,"Different all-material inspection");
 need(report.exact_support_membership_for_all_material_labels===true&&report.unresolved_support_memberships===0&&report.inspected_material_vertices===14018&&report.inspected_time_vertices===70090,"Incomplete exact support classification");
 need(JSON.stringify(report.old_support_counts)==="[3,3,3,65]"&&JSON.stringify(report.new_support_counts)==="[5,5,5,129]"&&report.newly_entering_material_ids.length===70&&report.changed_nonpeak_offsets===140&&report.changed_offset_material_vertices===140,"Different actual support transition");
 const gzipPath=path.join(support,"marker-offsets.json.gz"),activePath=path.join(support,"active-material-supports.json");
 need(sha(gzipPath)===IDS.offsets_gzip&&sha(activePath)===IDS.active_supports,"Changed actual height cache or active support ledger");
 const offsetsBytes=zlib.gunzipSync(fs.readFileSync(gzipPath));need(hash(offsetsBytes)===IDS.offsets,"Changed actual complete offset words");
 const offsets=JSON.parse(offsetsBytes);
 need(offsets.schema==="HELD10-FIXED-HEIGHT-MARKER-OFFSETS-v1"&&offsets.old_delivery_sha256===IDS.parent_delivery&&offsets.old_recipe_sha256===IDS.parent_recipe&&offsets.new_fixed_marked_metric===variant.METRIC_ID&&offsets.definition_file_sha256===variant.DEFINITION_FILE_SHA&&offsets.shared_by_all_five_times===true,"Invalid common offset identity");
 const layout=family.materialLabels(recipe.north_rings,64),nv=layout.labels.length;
 need(nv===14018&&offsets.offsets.length===nv&&offsets.original_offsets.length===nv&&offsets.offsets.every(Number.isFinite),"Incomplete common offset values");
 const write=(relative,value)=>{const p=path.join(out,relative);fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,JSON.stringify(value,null,2)+"\n");return sha(p);},
 copy=(from,relative)=>{const p=path.join(out,relative);fs.mkdirSync(path.dirname(p),{recursive:true});fs.copyFileSync(from,p);return sha(p);};
 fs.mkdirSync(out,{recursive:true});
 const inheritedInputs=old.proof_inputs;need(inheritedInputs&&Object.keys(inheritedInputs).length===20,"All twenty original proof inputs must be present");
 const inherited=[];
 for(const [key,value]of Object.entries(inheritedInputs)){
  const ext=key==="closure_proof"||key==="terminal_tolerance_proof"?".md":".json",relative="proofs/"+key+ext,p=path.join(parent,relative);
  need(sha(p)===value.sha256,"Changed original proof input: "+key);
  inherited.push({input:key,path:"parent/"+relative,sha256:copy(p,"parent/"+relative),result_id:value.result_id||null});
 }
 copy(parentLedgerPath,"parent/closure-ledger.json");copy(parentFile,"parent/delivery.json");
 copy(terminalRecipePath,"parent/family-recipe-with-terminal-certificate.json");copy(originalRecipePath,"parent/mesh/family-recipe.json");copy(parentMeshPath,"parent/mesh/mesh.json");
 copy(path.join(parent,"proof-inputs.json"),"parent/proof-inputs.json");
 const mapPath=path.join(parent,"mesh/material-map.json.gz"),mapBytes=zlib.gunzipSync(fs.readFileSync(mapPath));
 need(hash(mapBytes)===parentMesh.sampling_replay.material_map_sha256,"Changed original material-ID map");
 const mapAudit=audit.auditSamplingMap(JSON.parse(mapBytes),recipe,family);copy(mapPath,"mesh/material-map.json.gz");
 copy(definitionPath,"definition.json");copy(supportFile,"support/support-inspection.json");copy(gzipPath,"support/marker-offsets.json.gz");copy(activePath,"support/active-material-supports.json");
 const proofPath=path.join(__dirname,"../../results/R300-the-fixed-height-lower-curvature-marker-variant.md");
 need(sha(proofPath)===ledger.INPUTS.variant_proof,"Different frozen R300 mathematical proof");copy(proofPath,"proofs/R300-the-fixed-height-lower-curvature-marker-variant.md");
 write("variant-ledger-inputs.json",{schema:"HELD10-FIXED-HEIGHT-MARKER-VARIANT-INPUTS-v1",parent_closure_ledger:"parent/closure-ledger.json",marker_definition:"definition.json",variant_proof:"proofs/R300-the-fixed-height-lower-curvature-marker-variant.md"});
 const cert=ledger.run(path.join(out,"variant-ledger-inputs.json"),path.join(out,"variant-ledger.json")),certSha=sha(path.join(out,"variant-ledger.json"));
 need(cert.same_unmarked_surface_as_parent===true&&cert.same_marked_surface_as_parent===false&&cert.new_fixed_metric===true&&cert.marked_metric_sha256===variant.METRIC_ID&&cert.global_bounds.terminal_tolerance_met===true,"The independent variant certificate was not obtained");
 const audits=[],files=[],changes=[],nword=x=>{need(Number.isFinite(x),"Nonfinite marker export");return Object.is(x,-0)?"0":x.toPrecision(17);};
 for(let t=0;t<5;t++){
  const info=old.files[t],oldPath=path.join(parent,info.file),bytes=fs.readFileSync(oldPath);
  need(hash(bytes)===info.sha256&&bytes.length===info.bytes&&info.time_exact===t+"/4","Changed actual original PLY");
  const lines=bytes.toString("ascii").trimEnd().split("\n"),at=lines.indexOf("end_header"),newLines=lines.slice(0,at);
  need(at>0&&lines.length===at+1+nv+28032,"Different finite mesh schema");
  newLines.push("comment separate fixed marked metric sha256 "+variant.METRIC_ID,"comment same unmarked samples; R300 fixed-height marker variant; preserve marker_z_offset","end_header");
  let changed=0,nonpeak=0,merged=0;const baseLines=[];
  for(let i=0;i<nv;i++){
   const originalWords=lines[at+1+i].split(" "),w=originalWords.slice(),l=layout.labels[i],before=Number(w[4]),after=offsets.offsets[i];
   need(w.length===11&&Number(w[5])===i&&before===offsets.original_offsets[i],"The cached offsets do not belong to these original material points");
   if(l.marker_id)need(after===before,"A fixed peak height changed");
   if(after!==before){
    changed++;if(!l.marker_id)nonpeak++;w[4]=nword(after);w[2]=nword(Number(w[3])+after);
    if(w[2]!==originalWords[2])merged++;
   }
   for(const k of[0,1,3,5,6,7,8,9,10])need(w[k]===originalWords[k],"An original unmarked base word or material label changed");
   baseLines.push([w[0],w[1],w[3]].join(" "));newLines.push(w.join(" "));
  }
  need(changed===140&&nonpeak===140&&merged===0,"Different verified marker-only update count");
  newLines.push(...lines.slice(at+1+nv));
  const encoded=Buffer.from(newLines.join("\n")+"\n","ascii");
  need(encoded.length<5000000,"Every variant PLY must be below 5 MB");
  const check=audit.exactMeshAudit(encoded,t+"/4",writer,family,recipe,hash);
  need(check.material_columns_sha256===old.common_material_columns_sha256&&check.face_indices_sha256===old.common_face_indices_sha256,"Original common material IDs or topology changed");
  const name="mesh/t-"+t+"-of-4.ply";fs.mkdirSync(path.dirname(path.join(out,name)),{recursive:true});fs.writeFileSync(path.join(out,name),encoded);
  const change={time_exact:t+"/4",changed_offsets:changed,changed_nonpeak_offsets:nonpeak,merged_z_changed:merged,unchanged_base_words:true,base_xyz_words_sha256:hash(Buffer.from(baseLines.join("\n")+"\n")),parent_sha256:info.sha256};
  files.push({file:name,time_exact:t+"/4",bytes:encoded.length,sha256:hash(encoded)});audits.push(check);changes.push(change);
  console.log(JSON.stringify({stage:"actual_marker_variant_mesh",...files.at(-1),...change,exact_positive_triangles:check.exact_positive_split_determinants,material_columns_sha256:check.material_columns_sha256,face_indices_sha256:check.face_indices_sha256,markers:check.markers,axes:check.axes,topology:check.topology}));
 }
 need(audits.every(x=>x.material_columns_sha256===audits[0].material_columns_sha256&&x.face_indices_sha256===audits[0].face_indices_sha256),"The five times use different material grids");
 const newRecipe={
  schema:"HELD10-FIXED-HEIGHT-MARKER-VARIANT-RECIPE-v1",result_id:"R300",
  canonical_curve:cert.canonical_curve,base_metric_sha256:cert.base_metric_sha256,marked_metric_sha256:variant.METRIC_ID,parent_marked_metric_sha256:family.MARKED_METRIC,
  shoulder_field_sha256:cert.shoulder_field_sha256,cap_field_sha256:cert.cap_field_sha256,
  time_interval_exact:["0","1"],sample_times_exact:["0/4","1/4","2/4","3/4","4/4"],
  unmarked_registered_definition:{path:"parent/family-recipe-with-terminal-certificate.json",sha256:IDS.parent_terminal_recipe,
   use:"The same unmarked Y, physical material action, exact mean, domains, original seam functions and original fixed material labels. Its old marked metric is explicitly replaced by definition.json."},
  construction:"F_dagger(t,p)=R_(pi*t/2) Y(P_(-pi*t/2)(p))+sum_j eta_j b_prime_j(p)e_z; reflect the unmarked north first; eta=(1,1,1,-1).",
  marker_definition:{path:"definition.json",sha256:variant.DEFINITION_FILE_SHA,canonical_sha256:variant.METRIC_ID},marker_parameters:definition,
  closure_certificate:{path:"variant-ledger.json",sha256:certSha},
  same_unmarked_surface_as_parent:true,same_marked_surface_as_parent:false,new_fixed_metric:true,
  whole_time_interval_and_spatial_domain_proved:true,placement:cert.placement,exact_flat_radius:cert.exact_flat_radius,
  shoulder_cone_parameters:cert.shoulder_cone_parameters,shoulder_cone_widths_exact:cert.shoulder_cone_widths_exact,
  north_rings:recipe.north_rings,angular_count:64,material_map:{path:"mesh/material-map.json.gz",uncompressed_sha256:hash(mapBytes)},
  parent_delivery:{run:47087820888,artifact:15708387991,sha256:IDS.parent_delivery,old_ply_bytes_preserved_at_parent:true},
  original_twenty_proofs:inherited,all_material_support_inspection:{path:"support/support-inspection.json",sha256:IDS.support_report},
  finite_preview_scope:"All unmarked coordinate words and the inherited finite physical-mean midpoint are retained. Only split marker heights are changed. The accurate continuous family uses the symbolic d_*; inherited trial-to-true, placement, and unclaimed total floating vertex errors are not conflated. Five polygonal samples are not asserted to be C2."
 };
 const recipeSha=write("family-recipe.json",newRecipe),auditSha=write("finite-mesh-audit.json",{schema:"HELD10-EXACT-MARKER-VARIANT-FINITE-MESH-AUDIT-v1",files:audits,changes,sampling:mapAudit,
  exact_positive_split_determinants:140160,floating_fast_orientation_tests_used:0,scope:"Exact binary-rational orientation of the stored split-coordinate triangles; all-space/all-time geometric bounds are supplied by the independent R300 continuous ledger."});
 const meshSha=write("mesh/mesh.json",{schema:"HELD10-MARKER-VARIANT-MATERIAL-MESH-PREVIEW-v1",vertices:14018,triangles:28032,angular_count:64,files,marked_metric_sha256:variant.METRIC_ID,
  base_metric_sha256:family.BASE_METRIC,marker_definition:definition,registered_recipe_sha256:recipeSha,closure_certificate_sha256:certSha,original_mesh_manifest_sha256:IDS.parent_mesh,
  exact_flat_radius:cert.exact_flat_radius,original_material_map_sha256:hash(mapBytes),original_preview_error_ledger:parentMesh.preview_error_ledger,
  marker_support_update:{old_counts:report.old_support_counts,new_counts:report.new_support_counts,newly_entering:70,changed_nonpeak_offsets_each_time:140,merged_z_changed:0},
  scope:newRecipe.finite_preview_scope});
 const sources={};for(const name of["package_fixed_height_marker_variant.cjs","fixed_height_marker_variant.cjs","inspect_fixed_height_marker_supports.cjs","write_bf5e_marker_variant_ledger.cjs","registered_closed_family.cjs","registered_family_mesh.cjs","registered_family_material_plan.cjs","replay_registered_finite_mesh.cjs","package_bf5e_registered_family.cjs","certified_signed_angular_boxes.cjs","certified_signed_polynomial.cjs","joint_positive_annulus_guard.cjs","held10_rule_command.py"]){
  const p=path.join(__dirname,name);sources[name]=copy(p,"sources/"+name);
 }
 copy(definitionPath,"sources/parameters/bf5e-fixed-height-marker-variant/definition.json");
 const sourceCommit=require("node:child_process").execFileSync("git",["-C",__dirname,"rev-parse","HEAD"],{encoding:"utf8"}).trim();
 const delivery={
  schema:"HELD10-BF5E-ACTUAL-FIXED-HEIGHT-MARKER-VARIANT-DELIVERY-v1",result_id:"R300",source_commit:sourceCommit,source_sha256:sources,
  canonical_curve:cert.canonical_curve,base_metric_sha256:family.BASE_METRIC,marked_metric_sha256:variant.METRIC_ID,parent_marked_metric_sha256:family.MARKED_METRIC,
  shoulder_field_sha256:cert.shoulder_field_sha256,cap_field_sha256:cert.cap_field_sha256,definition_sha256:variant.DEFINITION_FILE_SHA,
  same_unmarked_surface_as_parent:true,same_marked_surface_as_parent:false,new_fixed_metric:true,
  parent_delivery_sha256:IDS.parent_delivery,parent_ledger_sha256:IDS.parent_ledger,parent_run:47087820888,parent_artifact:15708387991,
  parent_zip_sha256:"eb3a482bf9feaaaa323619bfb44642a9d12cb0d41e8770bac7057d43c232a55b",
  support_run:47091668481,support_artifact:15710402886,support_zip_sha256:"a5c077f2895734130f82275ab575642fd2c4fcf8bfd355644dbd773d781c3ccb",support_report_sha256:IDS.support_report,
  variant_ledger_sha256:certSha,variant_recipe_sha256:recipeSha,variant_mesh_manifest_sha256:meshSha,finite_mesh_audit_sha256:auditSha,
  files,proof_inputs:ledger.INPUTS,inherited_original_twenty_inputs:inherited,global_bounds:cert.global_bounds,
  original_fields_recomputed:false,original_unmarked_points_reevaluated:false,original_base_coordinate_words_unchanged:true,
  common_material_columns_sha256:audits[0].material_columns_sha256,common_face_indices_sha256:audits[0].face_indices_sha256,material_audit:mapAudit,
  old_support_counts:report.old_support_counts,new_support_counts:report.new_support_counts,newly_entering_material_points:70,
  changed_nonpeak_offsets_per_time:140,changed_marker_peak_words:0,merged_z_changed_time_vertices:0,exact_finite_triangle_orientations:140160,
  terminal_tolerance_met:true,metric_upper_exact:cert.global_bounds.metric_upper_exact,
  scope:"A separately fixed new marked problem, not a refinement or relabeling of the old marked metric. The existing unmarked refinement sequence transports exactly by R300. Original finite-preview limitations are retained."
 };
 const deliverySha=write("delivery.json",delivery);
 const readme=[
  "bf5e fixed-height lower-curvature marker variant (R300)","",
  "Final fixed marked metric: "+variant.METRIC_ID,
  "Definition SHA256: "+variant.DEFINITION_FILE_SHA,
  "k_j=(3283269996+j)/10^9, j=1,2,3,4; original height and centers unchanged; r_j^2=8h/k_j.",
  "This is a new fixed marked metric. The unmarked surface, its true physical-angle mean d_*, original fields and seams are unchanged. Parent artifact15708387991 remains the old marked family.","",
  "ACTUAL MATERIAL UPDATE",
  "All 14018 common material points were classified with directed 2^-240 trigonometric intervals after scaling lengths by 10^-36. Support counts [3,3,3,65] become [5,5,5,129]; 70 points newly enter, and 140 nonpeak offsets change at each of the five times. Four peak words are unchanged. Merged z changes at zero vertices because these heights are tiny; use z_base plus the independent marker_z_offset column. The exact continuous graph is defined by definition.json, not by rounded merged z.",
  "Every PLY has 14018 vertices and 28032 triangles and is below 5 MB. All 140160 stored split-coordinate orientation determinants were checked exactly, with no floating fast branch. Original material IDs, face indices, all x/y/z_base words and the original sampling map are unchanged.","",
  "CONTINUOUS CERTIFICATE",
  "variant-ledger.json is a separate R300 ledger. Its parent/ directory preserves all twenty original proof inputs and the completed original closure ledger. The new complete metric bound is "+cert.global_bounds.metric_upper_exact+" < 1e-11.",
  "Reach is exactly "+cert.global_bounds.reach_exact+"; reach/D is in ["+cert.global_bounds.reach_over_diameter_lower_decimal+", "+cert.global_bounds.reach_over_diameter_upper_decimal+"]. The true diameter is identical to the parent's. The material displacement lower bound and the strictly positive but tiny image-distance range remain distinct.",
  "The PLYs are finite polygonal samples, not C2 surfaces or substitutes for the all-time proof. Inherited trial-to-true and placement errors do not include an asserted total floating vertex error. The displayed mean is still the parent's finite midpoint; the continuous definition uses the true d_* once.","",
  "ONE-COMMAND GITHUB ACTIONS REPRODUCTION",
  "gh workflow run held10-980f70e5-package-marker-variant.yml --repo Rogerhu12/math-research-public --ref main",
  "gh run list --repo Rogerhu12/math-research-public --workflow held10-980f70e5-package-marker-variant.yml",
  "gh run download RUN_ID --repo Rogerhu12/math-research-public --name held10-bf5e-fixed-height-marker-variant-RUN_ID-1 --dir variant-output",
  "The workflow freezes source, actually pulls main and checks both READMEs, then downloads only the two existing input artifacts and repackages them. It runs no original field solver, ODE evaluation, metric-cell verifier or Jacobian.","",
  "EXACT FROZEN SOURCE",
  "Repository: https://github.com/Rogerhu12/math-research-public",
  "Commit: "+sourceCommit,
  "Entry: topics/visible-flex-held-10pct/scripts/resume_980f70e5/package_fixed_height_marker_variant.cjs",
  "Source URL: https://github.com/Rogerhu12/math-research-public/blob/"+sourceCommit+"/topics/visible-flex-held-10pct/scripts/resume_980f70e5/package_fixed_height_marker_variant.cjs",
  "Mathematical proof: topics/visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md (SHA "+ledger.INPUTS.variant_proof+")",
  "Every copied source SHA is in delivery.json; the final definition is also copied under sources/parameters/.","",
  "EXACT INPUT DOWNLOADS",
  "Parent: https://github.com/Rogerhu12/math-research-public/actions/runs/47087820888/artifacts/15708387991",
  "Parent ZIP SHA256: eb3a482bf9feaaaa323619bfb44642a9d12cb0d41e8770bac7057d43c232a55b",
  "Support inspection: https://github.com/Rogerhu12/math-research-public/actions/runs/47091668481/artifacts/15710402886",
  "Support ZIP SHA256: a5c077f2895734130f82275ab575642fd2c4fcf8bfd355644dbd773d781c3ccb",
  "The parent/ historical delivery.json refers to the immutable old PLYs in the parent artifact; new PLYs are only listed by this bundle's delivery.json. No old file is relabeled.","",
  "LOCAL REPRODUCTION (git, GitHub CLI, unzip, and Deno 2.9.6)",
  "git clone --filter=tree:0 --no-checkout https://github.com/Rogerhu12/math-research-public.git source",
  "git -C source sparse-checkout set --cone topics/visible-flex-held-10pct/scripts/resume_980f70e5 topics/visible-flex-held-10pct/results",
  "git -C source fetch --no-tags --depth=1 origin "+sourceCommit,
  "git -C source checkout --detach "+sourceCommit,
  "mkdir -p paid/parent paid/support",
  "gh api repos/Rogerhu12/math-research-public/actions/artifacts/15708387991/zip > paid/parent.zip",
  "gh api repos/Rogerhu12/math-research-public/actions/artifacts/15710402886/zip > paid/support.zip",
  "sha256sum paid/parent.zip paid/support.zip",
  "unzip -q paid/parent.zip -d paid/parent",
  "unzip -q paid/support.zip -d paid/support",
  "deno run -A --v8-flags=--max-old-space-size=2048 source/topics/visible-flex-held-10pct/scripts/resume_980f70e5/package_fixed_height_marker_variant.cjs paid/parent paid/support rebuilt-variant",
  "The input ZIP sums must equal the two exact values above. The consumer independently enforces all payload SHA256 identities before export. The five PLYs and the variant ledger are deterministic from these inputs; source commit and provenance are recorded separately.","",
  "OPTIONAL INDEPENDENT SUPPORT-CACHE REPRODUCTION",
  "deno run -A --v8-flags=--max-old-space-size=2048 source/topics/visible-flex-held-10pct/scripts/resume_980f70e5/inspect_fixed_height_marker_supports.cjs paid/parent rebuilt-support",
  "This inspects the existing point labels and evaluates only the new marker polynomial. It does not recompute the underlying surface.",""
 ].join("\n");
 fs.writeFileSync(path.join(out,"README.txt"),readme);
 console.log(JSON.stringify({actual_fixed_height_marker_variant_delivery_complete:true,delivery_sha256:deliverySha,variant_ledger_sha256:certSha,recipe_sha256:recipeSha,mesh_manifest_sha256:meshSha,finite_mesh_audit_sha256:auditSha,source_commit:sourceCommit,source_sha256:sources,
  new_fixed_metric:variant.METRIC_ID,parent_marked_metric:family.MARKED_METRIC,parent_delivery_sha256:IDS.parent_delivery,parent_ledger_sha256:IDS.parent_ledger,files,
  same_unmarked_surface_as_parent:true,same_marked_surface_as_parent:false,all_twenty_parent_proofs_byte_checked:true,
  old_support_counts:report.old_support_counts,new_support_counts:report.new_support_counts,newly_entering:70,changed_nonpeak_offsets_each_time:140,merged_z_changed:0,four_peak_words_unchanged:true,
  common_material_columns_sha256:audits[0].material_columns_sha256,common_face_indices_sha256:audits[0].face_indices_sha256,material_audit:mapAudit,
  exact_positive_triangles:140160,all_original_base_words_unchanged:true,original_fields_recomputed:false,original_unmarked_points_reevaluated:false,
  metric_upper_exact:cert.global_bounds.metric_upper_exact,reach_exact:cert.global_bounds.reach_exact,reach_over_diameter:[cert.global_bounds.reach_over_diameter_lower_decimal,cert.global_bounds.reach_over_diameter_upper_decimal],terminal_tolerance_met:true,readme_sha256:sha(path.join(out,"README.txt"))}));
 return delivery;
}
module.exports={IDS,run};if(require.main===module)run(...process.argv.slice(2));
