/* Replay the already evaluated, authenticated five-time finite point cache.
   Only a common sampling-ring coalescence is allowed.  No surface evaluator,
   original field solve, or proof generator is invoked by this consumer. */
"use strict";
const EXPECTED={cache:"39478e6cd7e0eac13b37601fbc48d4dd415b07742e241dfbbfbd263c5cb3ef5f",gzip:"d6d2cf52c86439f53ec517206c446553c3af3bb996fc83d86ba22b629b65be23",recipe:"a7d64f27fb80dd5e6aca86379e59528ae6f6efede32758508fd3ec25d4b57ace",family:"869f000edaa0c57b502420da75fbcce136f42438504c5c01eb088cb42c56145e",closure:"6308eefc4d93dd27094e174528441fa37a8072060e9cf462f18f227e09a31999"};
function labelKey(l,f){return[l.side,l.chart,f.word(...f.rational(l.coordinate_exact)),l.angular_index].join(":");}
function closedTopology(mesh){
 const edges=new Map(),faces=new Set();
 for(const face of mesh.faces){
  if(face.length!==3||new Set(face).size!==3||face.some(i=>!Number.isInteger(i)||i<0||i>=mesh.labels.length))throw Error("Invalid finite face");
  const fk=face.slice().sort((a,b)=>a-b).join(":");if(faces.has(fk))throw Error("Duplicate finite face");faces.add(fk);
  for(let j=0;j<3;j++){const a=face[j],b=face[(j+1)%3],k=Math.min(a,b)+":"+Math.max(a,b),v=edges.get(k)||{count:0,signed:0};v.count++;v.signed+=a<b?1:-1;edges.set(k,v);}
 }
 if([...edges.values()].some(e=>e.count!==2||e.signed!==0)||mesh.labels.length-edges.size+mesh.faces.length!==2)throw Error("The finite mesh is not the original oriented closed sphere topology");
 return{vertices:mesh.labels.length,edges:edges.size,faces:mesh.faces.length,euler_characteristic:2,every_edge_has_two_opposite_incident_faces:true};
}
function selectCached(mesh,recipe,coalesced,family){
 const previous=family.materialLabels(recipe.north_rings,recipe.angular_count);
 for(const k of["labels","faces","rings"])if(JSON.stringify(previous[k])!==JSON.stringify(mesh[k]))throw Error("Cached material topology differs from its verified recipe");
 const next=family.materialLabels(coalesced.north_rings,recipe.angular_count),oldByKey=new Map(mesh.labels.map((x,i)=>[labelKey(x,family),i]));
 const indices=next.labels.map(l=>{const i=oldByKey.get(labelKey(l,family));if(i===undefined)throw Error("Replay requested an unevaluated material point");return i;});
 const newByKey=new Map(next.labels.map((x,i)=>[labelKey(x,family),i])),representative=new Map(coalesced.removed.map(x=>[x.omitted.chart+":"+family.word(...family.rational(x.omitted.coordinate_exact)),x.retained.coordinate_exact]));
 const mapping=mesh.labels.map((l,old_material_id)=>{
  let k=labelKey(l,family),exact=newByKey.has(k);
  if(!exact){const retained=representative.get(l.chart+":"+family.word(...family.rational(l.coordinate_exact)));if(!retained)throw Error("Omitted original label has no declared sampling representative");k=labelKey({...l,coordinate_exact:retained},family);}
  const new_material_id=newByKey.get(k);if(new_material_id===undefined)throw Error("No common material representative");
  return{old_material_id,new_material_id,same_exact_material_label:exact};
 });
 const result={...mesh,...next,states:mesh.states.map(st=>({...st,vertices:indices.map(i=>st.vertices[i])}))};
 if(result.states.length!==5||result.states.some((st,i)=>st.time_exact!==i+"/4"||st.vertices.length!==next.labels.length))throw Error("The same labels must be retained at all five times");
 return{mesh:result,indices,mapping};
}
function radiusDiagnostic(mesh){
 const byTime=mesh.states.map(st=>{let best={norm:-1,index:-1};for(let i=0;i<st.vertices.length;i++){const x=st.vertices[i].xyz,r=Math.hypot(...x);if(r>best.norm)best={norm:r,index:i,point:x,label:mesh.labels[i]};}return{time_exact:st.time_exact,...best};});
 return{scope:"Finite saved-point diagnosis only; neither a continuous radius nor a vertex-error enclosure.",by_time:byTime};
}
function run(paidRoot,outPath){
 const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),
 family=require("./registered_closed_family.cjs"),writer=require("./registered_family_mesh.cjs"),planner=require("./registered_family_material_plan.cjs");
 const sha=b=>crypto.createHash("sha256").update(b).digest("hex"),sourceSha=p=>sha(fs.readFileSync(p)),root=path.resolve(paidRoot),out=path.resolve(outPath);
 function bytes(name,digest){const b=fs.readFileSync(path.join(root,name));if(sha(b)!==digest)throw Error("Changed authenticated parent "+name);return b;}
 const compressed=bytes("mesh/finite-mesh-states.json.gz",EXPECTED.gzip),cacheBytes=zlib.gunzipSync(compressed);
 if(sha(cacheBytes)!==EXPECTED.cache)throw Error("Changed decompressed finite points");
 const mesh=JSON.parse(cacheBytes),recipe=JSON.parse(bytes("mesh/family-recipe.json",EXPECTED.recipe)),closure=JSON.parse(bytes("closure-ledger.json",EXPECTED.closure));
 if(sourceSha(require.resolve("./registered_closed_family.cjs"))!==EXPECTED.family||recipe.family_source_sha256!==EXPECTED.family)throw Error("Changed original fixed-material map");
 writer.registryShape(recipe);writer.verifyClosure(recipe,closure);
 if(mesh.angular_count!==64||mesh.base_metric_sha256!==family.BASE_METRIC||mesh.marked_metric_sha256!==family.MARKED_METRIC)throw Error("Different sampled original metric");
 const lastRadial=recipe.north_rings.filter(x=>x.chart==="r").at(-1).coordinate_exact,coalesced=planner.coalesceFiniteRings(recipe.north_rings,[lastRadial]);
 if(!coalesced.removed.length)throw Error("This replay requires the diagnosed redundant sampling ring");
 const selected=selectCached(mesh,recipe,coalesced,family),topology=closedTopology(selected.mesh),radius=radiusDiagnostic(selected.mesh);
 fs.mkdirSync(out,{recursive:true});
 const write=(name,value)=>{const b=Buffer.from(JSON.stringify(value,null,2)+"\n");fs.writeFileSync(path.join(out,name),b);return sha(b);};
 const replaySource=sourceSha(__filename),planSource=sourceSha(require.resolve("./registered_family_material_plan.cjs")),newRecipe={...recipe,north_rings:coalesced.north_rings,material_plan_source_sha256:planSource,
  sampling_replay:{parent_run:47085130225,parent_artifact:15708540653,parent_recipe_sha256:EXPECTED.recipe,parent_cache_sha256:EXPECTED.cache,source_sha256:replaySource,method:"One common five-time material sampling coalescence; exact geometry and branch definitions unchanged."}};
 const recipeSha=write("family-recipe.json",newRecipe),mappingBytes=Buffer.from(JSON.stringify({schema:"HELD10-FINITE-SAMPLING-MAP-v1",removed_rings:coalesced.removed,retained_original_indices:selected.indices,old_to_new:selected.mapping,meaning:"A removed sampling label maps to its declared nearby plotting representative; different exact material points are not identified in the continuous surface."})+"\n");
 fs.writeFileSync(path.join(out,"material-map.json.gz"),zlib.gzipSync(mappingBytes));
 const lineage={schema:"HELD10-FINITE-CACHE-REPLAY-v1",parent_run:47085130225,parent_job:144179025638,parent_artifact:15708540653,parent_zip_sha256:"3b2c5f064b8b5e998934c0480a20d8fd028643c18f42e0377caa885f073ed468",parent:EXPECTED,
  source_sha256:replaySource,material_plan_source_sha256:planSource,writer_sha256:sourceSha(require.resolve("./registered_family_mesh.cjs")),
  removed_rings:coalesced.removed,retained_vertices:selected.mesh.labels.length,topology,material_map_sha256:sha(mappingBytes),radius,
  original_fields_recomputed:false,original_points_reevaluated:false,continuous_geometry_changed:false};
 write("sampling-replay.json",lineage);
 console.log(JSON.stringify({cache_replay_prepared:true,removed_rings:coalesced.removed,topology,radius}));
 let rendered;try{rendered=writer.render(selected.mesh,newRecipe.exact_flat_radius);}catch(error){const failure={message:String(error.message),face_diagnostic:error.face_diagnostic||null,lineage};write("finite-mesh-failure.json",failure);console.error(JSON.stringify(failure));throw error;}
 for(let i=0;i<rendered.files.length;i++){const x=rendered.files[i],b=Buffer.from(x.content,"ascii");fs.writeFileSync(path.join(out,x.name),b);rendered.report.files[i].sha256=sha(b);}
 const manifest={...rendered.report,registered_recipe_sha256:recipeSha,registry:newRecipe,closure_certificate_sha256:EXPECTED.closure,
  source_sha256:replaySource,sampling_replay:lineage,parent_proof_validation:{run:47085130225,proof_count:12,ledger_sha256:EXPECTED.closure},
  preview_error_ledger:{scope:"Exact inherited binary preview coordinates and split marker offsets. The original trial-to-true and placement-interval costs remain those of the authenticated providers. Floating evaluation and inverse-angle errors are not promoted to a total vertex enclosure."}};
 const manifestSha=write("mesh.json",manifest);
 console.log(JSON.stringify({actual_five_meshes_complete:true,files:manifest.files,mesh_manifest_sha256:manifestSha,recipe_sha256:recipeSha,closure_ledger_sha256:EXPECTED.closure,topology,radius}));return manifest;
}
module.exports={EXPECTED,labelKey,closedTopology,selectCached,radiusDiagnostic,run};
if(require.main===module)run(...process.argv.slice(2));
