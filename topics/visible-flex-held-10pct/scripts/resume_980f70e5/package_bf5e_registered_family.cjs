/* Read-only delivery of the actual bf5e five-time meshes and the sharper
   certificate for the identical accurately defined continuous family.
   No primal, mesh evaluator, renderer, or bridge coefficient is rerun. */
"use strict";
const HASHES={mesh:"9a7a464545458063b44954f7d521cf9f354403b1f358022a2dfc3dd776562454",recipe:"7ed28d6217fe73cb40310b6829e218a580010119df7ce3a168330e656c97f42f",
 ledger_source:"d9f04a24f8d742329705591fc5209ace3745d4f5db9b8eed450eaceeda1ed15f",
 writer_source:"bfd991bcabe38de667a23d1172cdeb07a12dcd1772a57b31a2160a28e5f37c57",
 family_source:"869f000edaa0c57b502420da75fbcce136f42438504c5c01eb088cb42c56145e"};
const PLY=[
 ["t-0-of-4.ply",2397893,"b87e5ba9e3999c987b3cf221ece29f7b180ab9c29a7823b3d27ffa0a0d0af1b2"],
 ["t-1-of-4.ply",2398431,"0133566fadec16c6fcf2e298119a5ce24c7d166abb7d312ad23a7b8598b71f4b"],
 ["t-2-of-4.ply",2398463,"bf9eb019032488f4ef09ae69e4afefec095a906879401b88aa038b7ec4c8a7f4"],
 ["t-3-of-4.ply",2398413,"f5591cc85702bae0d95d09acbdf1add9478feaf2bbbeefa920b14479b3e155ab"],
 ["t-4-of-4.ply",2398136,"f9985ec7841b05edf57084686a6bbbefddf4f2d922f435562e78b9b9010db30c"]
];
function exactMeshAudit(bytes,expectedTime,writer,family,recipe,hash){
 const lines=bytes.toString("ascii").trimEnd().split("\n"),headerEnd=lines.indexOf("end_header"),header=lines.slice(0,headerEnd);
 if(headerEnd<0||lines[0]!=="ply"||lines[1]!=="format ascii 1.0"||!header.includes("comment finite registered material samples; t="+expectedTime))throw Error("Different actual PLY time or format");
 const nv=Number(header.find(x=>x.startsWith("element vertex "))?.split(" ")[2]),nf=Number(header.find(x=>x.startsWith("element face "))?.split(" ")[2]);
 if(nv!==14018||nf!==28032||lines.length!==headerEnd+1+nv+nf)throw Error("Different actual finite mesh size");
 const props=header.filter(x=>x.startsWith("property ")).map(x=>x.split(" ").at(-1));
 if(JSON.stringify(props)!==JSON.stringify(["x","y","z","z_base","marker_z_offset","material_id","chart","material_coordinate","angular_index","marker_id","axis_id","vertex_indices"]))throw Error("Different split-height or material PLY schema");
 const labels=family.materialLabels(recipe.north_rings,64),vertices=[],materialLines=[],markers=[0,0,0,0],axes=[0,0,0,0];
 for(let i=0;i<nv;i++){
  const words=lines[headerEnd+1+i].split(" "),a=words.map(Number),l=labels.labels[i];
  if(a.length!==11||a.some(x=>!Number.isFinite(x))||a[5]!==i)throw Error("Nonfinite coordinate or changed material ID");
  const side=l.side==="south"?-1:1,code=l.side==="equator"?0:side*(l.angular_index<0?3:l.chart==="r"?1:2);
  if(a[6]!==code||a[7]!==family.number(l.coordinate_exact)||a[8]!==l.angular_index||a[9]!==l.marker_id||a[10]!==l.axis_id)throw Error("Finite labels no longer agree with the exact common recipe");
  if(a[9])markers[a[9]-1]++;if(a[10])axes[a[10]-1]++;
  vertices.push({base:[a[0],a[1],a[3]],marker_z_offset:a[4],xyz:a.slice(0,3)});materialLines.push(words.slice(5).join(" "));
 }
 if(markers.some(x=>x!==1)||axes.some(x=>x!==1))throw Error("Four original markers or original equator axes changed");
 const faceLines=lines.slice(headerEnd+1+nv),faces=[];
 for(let i=0;i<nf;i++){
  const a=faceLines[i].split(" ").map(Number),f=a.slice(1);
  if(a[0]!==3||f.length!==3||JSON.stringify(f)!==JSON.stringify(labels.faces[i]))throw Error("Different common material triangulation");
  if(!writer.exactOutward(vertices,f))throw Error("Exact split-coordinate orientation failed at "+expectedTime+" face "+i);
  faces.push(f);
 }
 const topology=require("./replay_registered_finite_mesh.cjs").closedTopology({labels:labels.labels,faces});
 return{time_exact:expectedTime,vertices:nv,faces:nf,material_columns_sha256:hash(Buffer.from(materialLines.join("\n")+"\n")),face_indices_sha256:hash(Buffer.from(faceLines.join("\n")+"\n")),
  exact_positive_split_determinants:nf,floating_fast_orientation_tests_used:0,markers,axes,topology};
}
function auditSamplingMap(map,recipe,family){
 const labels=family.materialLabels(recipe.north_rings,64).labels,n=labels.length;
 if(map.schema!=="HELD10-FINITE-SAMPLING-MAP-v1"||map.retained_original_indices.length!==n||new Set(map.retained_original_indices).size!==n||map.old_to_new.length!==14146||map.removed_rings.length!==1)throw Error("Incomplete original material sampling map");
 const seen=new Set();let exact=0,representatives=0;
 for(let old=0;old<map.old_to_new.length;old++){
  const row=map.old_to_new[old];if(row.old_material_id!==old||!Number.isInteger(row.new_material_id)||row.new_material_id<0||row.new_material_id>=n||typeof row.same_exact_material_label!=="boolean")throw Error("Invalid old-to-new material mapping");
  if(row.same_exact_material_label){if(map.retained_original_indices[row.new_material_id]!==old)throw Error("A retained original material ID changed");exact++;seen.add(row.new_material_id);}else representatives++;
 }
 if(exact!==14018||representatives!==128||seen.size!==n||map.retained_original_indices.some(i=>!Number.isInteger(i)||i<0||i>=14146))throw Error("The common material map is not surjective or changed its omissions");
 const omitted=map.removed_rings[0];if(omitted.omitted.chart!=="r"||omitted.retained.chart!=="r"||
 !family.same(omitted.omitted.coordinate_exact,"1/100000")||!family.same(omitted.retained.coordinate_exact,"2951479051793529/295147905179352825856"))throw Error("A different material ring was removed");
 return{original_ids:14146,retained_ids:exact,omitted_sampling_representatives:representatives,every_old_id_covered:true,every_new_id_has_one_exact_parent:true,same_indices_for_all_five_times:true,removed_rings:map.removed_rings};
}
function run(assetsRoot,outPath){
 const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex"),fileHash=p=>hash(fs.readFileSync(p));
 const ledgerSource=require.resolve("./write_bf5e_terminal_tolerance_ledger.cjs"),writerSource=require.resolve("./registered_family_mesh.cjs"),familySource=require.resolve("./registered_closed_family.cjs");
 if(fileHash(ledgerSource)!==HASHES.ledger_source||fileHash(writerSource)!==HASHES.writer_source||fileHash(familySource)!==HASHES.family_source)throw Error("Changed final ledger, exact orientation, or original material core");
 const ledger=require(ledgerSource),writer=require(writerSource),family=require(familySource),out=path.resolve(outPath);
 if(fs.existsSync(path.join(out,"delivery.json")))throw Error("Preserve the existing actual delivery");
 const wanted=new Set([...Object.values(ledger.INPUTS).map(x=>x.sha256),HASHES.mesh,HASHES.recipe]),found=new Map();
 function scan(dir){for(const item of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,item.name);if(item.isDirectory())scan(p);else if(/\.(json|md)$/.test(item.name)&&fs.statSync(p).size<=32000000){const digest=fileHash(p);if(wanted.has(digest)&&!found.has(digest))found.set(digest,p);}}}
 scan(path.resolve(assetsRoot));for(const digest of wanted)if(!found.has(digest))throw Error("Missing an exact already paid input "+digest);
 const parentManifestPath=found.get(HASHES.mesh),meshDir=path.dirname(parentManifestPath),recipe=JSON.parse(fs.readFileSync(found.get(HASHES.recipe))),parentManifest=JSON.parse(fs.readFileSync(parentManifestPath));
 writer.registryShape(recipe);
 if(parentManifest.registered_recipe_sha256!==HASHES.recipe||parentManifest.closure_certificate_sha256!==ledger.EXTRAS.parent_closure_ledger.sha256||parentManifest.files.length!==5||parentManifest.registry.canonical_curve!==writer.EXPECTED.canonical_curve)throw Error("Different authenticated actual mesh manifest");
 const mapGzip=fs.readFileSync(path.join(meshDir,"material-map.json.gz")),mapBytes=zlib.gunzipSync(mapGzip);
 if(hash(mapBytes)!==parentManifest.sampling_replay.material_map_sha256)throw Error("Different actual common material map");
 const mapAudit=auditSamplingMap(JSON.parse(mapBytes),recipe,family),meshOut=path.join(out,"mesh");fs.mkdirSync(meshOut,{recursive:true});
 const audits=[],files=[];
 for(let i=0;i<PLY.length;i++){
  const [name,size,digest]=PLY[i],bytes=fs.readFileSync(path.join(meshDir,name));if(bytes.length!==size||size>=5000000||hash(bytes)!==digest||parentManifest.files[i].sha256!==digest)throw Error("Changed actual PLY "+name);
  const check=exactMeshAudit(bytes,i+"/4",writer,family,recipe,hash);audits.push(check);fs.writeFileSync(path.join(meshOut,name),bytes);files.push({file:"mesh/"+name,bytes:size,sha256:digest,time_exact:i+"/4"});
  console.log(JSON.stringify({exact_saved_mesh_audit:true,...check}));
 }
 if(audits.some(x=>x.material_columns_sha256!==audits[0].material_columns_sha256||x.face_indices_sha256!==audits[0].face_indices_sha256))throw Error("The five times do not have identical material IDs and face indices");
 fs.copyFileSync(parentManifestPath,path.join(meshOut,"mesh.json"));fs.copyFileSync(found.get(HASHES.recipe),path.join(meshOut,"family-recipe.json"));fs.writeFileSync(path.join(meshOut,"material-map.json.gz"),mapGzip);
 const proofDir=path.join(out,"proofs");fs.mkdirSync(proofDir,{recursive:true});const inputs={};
 for(const [key,want]of Object.entries(ledger.INPUTS)){const ext=key==="closure_proof"||key==="terminal_tolerance_proof"?".md":".json",target=path.join(proofDir,key+ext);fs.copyFileSync(found.get(want.sha256),target);inputs[key]=path.relative(out,target);}
 const write=(name,value)=>{const p=path.join(out,name);fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,JSON.stringify(value,null,2)+"\n");return fileHash(p);};
 const config=path.join(out,"proof-inputs.json");write("proof-inputs.json",{schema:"HELD10-BF5E-TERMINAL-TOLERANCE-INPUTS-v1",inputs});
 const certificatePath=path.join(out,"closure-ledger.json"),certificate=ledger.run(config,certificatePath),certificateSha=fileHash(certificatePath),newRecipe={...recipe,closure_certificate:{path:"closure-ledger.json",sha256:certificateSha},inputs:{...recipe.inputs}};
 for(const [key,want]of Object.entries(ledger.INPUTS))newRecipe.inputs[key]={path:inputs[key],sha256:want.sha256};
 newRecipe.same_surface_certificate_update={original_recipe_sha256:HASHES.recipe,original_mesh_manifest_sha256:HASHES.mesh,original_ledger_sha256:ledger.EXTRAS.parent_closure_ledger.sha256,new_ledger_sha256:certificateSha,all_five_ply_bytes_unchanged:true};
 writer.registryShape(newRecipe);writer.verifyClosure(newRecipe,certificate);
 const recipeSha=write("family-recipe-with-terminal-certificate.json",newRecipe),auditSha=write("finite-mesh-audit.json",{schema:"HELD10-EXACT-SAVED-FINITE-MESH-AUDIT-v1",files:audits,sampling:mapAudit,scope:"Exact arithmetic audit of the stored finite triangle coordinates and material labels; not a continuous error or reach certificate."});
 const sourcesDir=path.join(out,"sources");fs.mkdirSync(sourcesDir,{recursive:true});const sources={};
 for(const name of["package_bf5e_registered_family.cjs","registered_closed_family.cjs","registered_family_mesh.cjs","registered_family_material_plan.cjs","replay_registered_finite_mesh.cjs","write_bf5e_closed_family_ledger.cjs","write_bf5e_terminal_tolerance_ledger.cjs"]){const p=path.join(__dirname,name);fs.copyFileSync(p,path.join(sourcesDir,name));sources[name]=fileHash(p);}
 const sourceCommit=require("node:child_process").execFileSync("git",["-C",__dirname,"rev-parse","HEAD"],{encoding:"utf8"}).trim();
 const delivery={schema:"HELD10-BF5E-ACTUAL-FIVE-MESH-AND-TERMINAL-CERTIFICATE-DELIVERY-v1",canonical_curve:writer.EXPECTED.canonical_curve,base_metric_sha256:writer.EXPECTED.base_metric_sha256,marked_metric_sha256:writer.EXPECTED.marked_metric_sha256,shoulder_field_sha256:writer.EXPECTED.shoulder_field_sha256,cap_field_sha256:writer.EXPECTED.cap_field_sha256,
  files,original_mesh_run:47086231780,original_mesh_artifact:15708997387,original_mesh_zip_sha256:"0318f45d5bbd5273cc6e9a6ffcc867fac94f34fcecc6c7b51cf8eb5cbdcaca9b",original_mesh_manifest_sha256:HASHES.mesh,original_recipe_sha256:HASHES.recipe,
  terminal_ledger_sha256:certificateSha,terminal_recipe_sha256:recipeSha,finite_mesh_audit_sha256:auditSha,proof_inputs:ledger.INPUTS,source_commit:sourceCommit,source_sha256:sources,
  original_surface_unchanged:true,all_five_ply_bytes_unchanged:true,original_fields_recomputed:false,original_points_reevaluated:false,exact_finite_triangle_orientations:5*28032,
  terminal_tolerance_met:certificate.terminal_tolerance_met,metric_upper_exact:certificate.global_bounds.metric_upper_exact,complete_continuous_proof:certificate.global_bounds,
  material_audit:mapAudit,common_material_columns_sha256:audits[0].material_columns_sha256,common_face_indices_sha256:audits[0].face_indices_sha256,
  scope:"Five finite samples of the same accurately defined complete C2 family, with an independently generated sharper continuous certificate. The PLY triangles are not claimed to be C2. The exact symbolic mean d_* is unchanged; displayed coordinates use the inherited finite midpoint. Floating preview errors are not promoted to a total vertex enclosure. Stronger goals and an exact-limit existence theorem are recorded separately."};
 const deliverySha=write("delivery.json",delivery);
 fs.writeFileSync(path.join(out,"README.txt"),"bf5e registered closed family\n\nFive times: t=0,1/4,1/2,3/4,1. Every PLY is below 5 MB and has the same material IDs and face indices. z_base plus marker_z_offset preserves the tiny original fixed marker graph; the merged z field is for standard viewers.\n\nThe unchanged PLY bytes come from run47086231780/artifact15708997387. All 140160 stored split-coordinate triangle determinants were checked strictly positive using exact binary rational arithmetic. This is a finite mesh audit; the continuous all-space/all-time proof is the separate closure-ledger.json and its twenty byte-bound proof inputs.\n\nUse delivery.json for all source, file and proof SHA256 identities. family-recipe-with-terminal-certificate.json changes only the attached same-surface certificate; mesh/family-recipe.json and mesh/mesh.json are the immutable original output records. The full original providers and parameter words remain in Rogerhu12/math-research-public/topics/visible-flex-held-10pct/scripts/resume_980f70e5, with the reproducible Actions workflows. No field, curve, bridge width, coefficient, or evaluated point was recomputed to make this package.\n\nThe displayed vertical mean is the inherited finite midpoint, whereas the continuous definition uses the exact physical-angle mean d_*. Trial-to-true and placement errors remain distinct from unclaimed total floating vertex errors. The stronger optimization goals and the gap to a strict exact-limit theorem are stated in R298/R299 and the topic HANDOFF.\n");
 console.log(JSON.stringify({actual_read_only_delivery_complete:true,delivery_sha256:deliverySha,ledger_sha256:certificateSha,terminal_recipe_sha256:recipeSha,mesh_audit_sha256:auditSha,source_commit:sourceCommit,source_sha256:sources,files,canonical:delivery.canonical_curve,shoulder:delivery.shoulder_field_sha256,cap:delivery.cap_field_sha256,original_mesh_manifest_sha256:HASHES.mesh,original_recipe_sha256:HASHES.recipe,original_closure_sha256:ledger.EXTRAS.parent_closure_ledger.sha256,material_audit:mapAudit,common_material_columns_sha256:delivery.common_material_columns_sha256,common_face_indices_sha256:delivery.common_face_indices_sha256,exact_positive_triangles:delivery.exact_finite_triangle_orientations,metric_upper_exact:delivery.metric_upper_exact,terminal_tolerance_met:true,original_points_reevaluated:false}));return delivery;
}
module.exports={HASHES,PLY,exactMeshAudit,auditSamplingMap,run};
if(require.main===module)run(...process.argv.slice(2));
