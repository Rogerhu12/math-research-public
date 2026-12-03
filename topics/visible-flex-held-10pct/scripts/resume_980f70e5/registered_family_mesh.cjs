/* Export finite, material-labelled samples of a fully registered unmarked provider.
   This writer consumes a separately verified closed-surface ledger.  It neither
   creates a shoulder/cone seam nor promotes a polynomial trial to the exact map. */
"use strict";
const family=require("./registered_closed_family.cjs");
function numericWord(x){if(!Number.isFinite(x))throw Error("Non-finite mesh coordinate");return Object.is(x,-0)?"0":x.toPrecision(17);}
function binaryFraction(x){
 if(!Number.isFinite(x))throw Error("Non-finite binary rational");
 const dv=new DataView(new ArrayBuffer(8));dv.setFloat64(0,x,false);const hi=dv.getUint32(0,false),lo=dv.getUint32(4,false),e=(hi>>>20)&2047;
 let n=(BigInt(hi&1048575)<<32n)+BigInt(lo),p=e?e-1075:-1074;if(e)n+=1n<<52n;if(hi>>>31)n=-n;
 return p>=0?[n<<BigInt(p),1n]:[n,1n<<BigInt(-p)];
}
const qa=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],qs=(a,b)=>[a[0]*b[1]-b[0]*a[1],a[1]*b[1]],qm=(a,b)=>[a[0]*b[0],a[1]*b[1]];
function exactOutwardDeterminant(vertices,f){
 const q=f.map(i=>{const v=vertices[i];return [binaryFraction(v.base[0]),binaryFraction(v.base[1]),qa(binaryFraction(v.base[2]),binaryFraction(v.marker_z_offset))];});
 let z=[0n,1n];for(let i=0;i<3;i++)z=qa(z,qm(q[0][i],qs(qm(q[1][(i+1)%3],q[2][(i+2)%3]),qm(q[1][(i+2)%3],q[2][(i+1)%3]))));return z;
}
function exactOutward(vertices,f){return exactOutwardDeterminant(vertices,f)[0]>0n;}
function faceDiagnostic(mesh,stateIndex,faceIndex){
 const st=mesh.states[stateIndex],f=mesh.faces[faceIndex],vs=f.map(i=>st.vertices[i]),[a,b,c]=vs.map(v=>v.xyz),ab=b.map((x,i)=>x-a[i]),ac=c.map((x,i)=>x-a[i]),n=[ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0]],exact=exactOutwardDeterminant(st.vertices,f);
 return {schema:"HELD10-FINITE-FACE-DIAGNOSTIC-v1",time_exact:st.time_exact,state_index:stateIndex,face_index:faceIndex,face:f,labels:f.map(i=>mesh.labels[i]),vertices:vs,exact_split_determinant:family.word(...exact),floating_local_cross:n,floating_local_cross_dot_position:n.reduce((q,x,i)=>q+x*a[i],0),edge_lengths:[Math.hypot(...ab),Math.hypot(...ac),Math.hypot(...c.map((x,i)=>x-b[i]))],scope:"Exact determinant of the stored binary coordinates with split marker height; this diagnoses the finite triangle only."};
}
function chartCode(l){if(l.side==="equator")return 0;const s=l.side==="south"?-1:1;return s*(l.angular_index<0?3:l.chart==="r"?1:2);}
function render(mesh,exactFlatRadius){
 if(family.compare(exactFlatRadius,"0")<=0)throw Error("Registered exact flat cuff radius required");
 if(mesh.states.length!==5||mesh.states.some((s,i)=>s.time_exact!==i+"/4"))throw Error("Five original time labels");
 const report={schema:"HELD10-MATERIAL-MESH-PREVIEW-v1",vertices:mesh.labels.length,triangles:mesh.faces.length,angular_count:mesh.angular_count,base_metric_sha256:mesh.base_metric_sha256,marked_metric_sha256:mesh.marked_metric_sha256,
 marker_definition:family.markerDefinition(),exact_flat_radius:exactFlatRadius,north_rings:mesh.rings.filter(x=>x.side==="north").map(({chart,coordinate_exact})=>({chart,coordinate_exact})),files:[],axes:[],scope:"Finite samples of the registered continuous family. Split z_base plus marker_z_offset preserves the local marker graph. Triangles and five times do not replace whole-domain continuous certificates."};
 const files=[];for(let k=0;k<5;k++){
  const st=mesh.states[k];if(st.vertices.length!==mesh.labels.length)throw Error("Different material labels");
  for(let fi=0;fi<mesh.faces.length;fi++){const f=mesh.faces[fi],[a,b,c]=f.map(i=>st.vertices[i].xyz),cross=a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]);
   if(cross<=1e-18&&!exactOutward(st.vertices,f)){const error=Error("A finite preview face is not strictly outward");error.face_diagnostic=faceDiagnostic(mesh,k,fi);throw error;}}
  const lines=["ply","format ascii 1.0","comment finite registered material samples; t="+k+"/4","comment exact local z is z_base plus marker_z_offset; merged z is for standard viewers",
  "element vertex "+mesh.labels.length,"property double x","property double y","property double z","property double z_base","property double marker_z_offset","property uint material_id","property char chart","property double material_coordinate","property short angular_index","property uchar marker_id","property uchar axis_id",
  "element face "+mesh.faces.length,"property list uchar int vertex_indices","end_header"];
  for(let i=0;i<mesh.labels.length;i++){const l=mesh.labels[i],v=st.vertices[i];lines.push([...v.xyz,v.base[2],v.marker_z_offset].map(numericWord).join(" ")+" "+[l.material_id,chartCode(l),numericWord(family.number(l.coordinate_exact)),l.angular_index,l.marker_id,l.axis_id].join(" "));}
  for(const f of mesh.faces)lines.push("3 "+f.join(" "));
  const content=lines.join("\n")+"\n",bytes=content.length;if(!/^[\x00-\x7f]*$/.test(content)||bytes>=5000000)throw Error("Each mesh must be ASCII and strictly below 5 MB");
  const name="t-"+k+"-of-4.ply";files.push({name,content});report.files.push({file:name,bytes,time_exact:k+"/4"});
  const axes=[1,2,3,4].map(id=>st.vertices[mesh.labels.findIndex(l=>l.axis_id===id)].xyz);
  const half=(a,b)=>Math.hypot(...a.map((x,i)=>x-b[i]))/2;report.axes.push({time_exact:k+"/4",positions:axes,half_chords:[half(axes[0],axes[2]),half(axes[1],axes[3])]});
 }
 return {files,report};
}
const EXPECTED={canonical_curve:"bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",base_metric_sha256:family.BASE_METRIC,marked_metric_sha256:family.MARKED_METRIC,shoulder_field_sha256:"6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",cap_field_sha256:"47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a"};
const COMPONENTS=["original_meridian","original_deep_1152","original_log_windows_59","polar_macro","inner_cap_bridge","cap_cartan","outer_cap_bridge","finite_collar_90","outer_frenet_lift","original_cone","shoulder_cone_bridge","original_shoulder"];
function requireText(v,name){if(typeof v!=="string"||!v.trim()||/^(pending|todo|unknown|null|none)$/i.test(v.trim()))throw Error("Required actual "+name);return v;}
function requireHash(v,name){if(typeof v!=="string"||!/^[0-9a-f]{64}$/.test(v)||/^0+$/.test(v))throw Error("Missing SHA256 for "+name);return v;}
function positiveExactArcWidth(value,parameters){
 if(typeof value==="string")return family.compare(value,"0")>0;
 if(!value||typeof value!=="object"||Array.isArray(value)||value.kind!=="original_S_times_rational")throw Error("Unknown exact arc-width expression");
 if(Object.keys(value).sort().join(",")!=="W_hex,factor_exact,kind")throw Error("Unexpected exact arc-width fields");
 if(typeof value.W_hex!=="string"||!/^(-?)0x[0-9a-f]+\.[0-9a-f]*p[+-]?\d+$/i.test(value.W_hex)||parameters.W_hex!==value.W_hex)throw Error("Arc-width square root is not bound to the original W word");
 return family.compare(value.factor_exact,"0")>0;
}
function registryShape(r){
 if(r?.schema!=="HELD10-REGISTERED-CLOSED-FAMILY-v1")throw Error("Registered recipe schema");
 for(const [k,v]of Object.entries(EXPECTED))if(r[k]!==v)throw Error("Changed fixed input "+k);
 if(JSON.stringify(r.time_interval_exact)!=='["0","1"]'||r.material_angle!=="physical_u"||r.alpha!=="pi*t/2")throw Error("Changed material family");
 requireHash(r.family_source_sha256,"material family source");
 if(family.compare(r.exact_flat_radius,"0")<=0)throw Error("Registered true cuff radius");
 for(const key of ["provider","marked_definition","closure_certificate"]){const z=r[key];if(!z)throw Error("Required actual "+key);requireText(z.path,key+" path");requireHash(z.sha256,key);}
 if(!r.inputs||typeof r.inputs!=="object")throw Error("All original inputs must be byte-bound");
 for(const [key,z]of Object.entries(r.inputs)){requireText(z.path,key+" path");requireHash(z.sha256,key);}
 if(!Array.isArray(r.coverage)||r.coverage.length!==COMPONENTS.length||!COMPONENTS.every(k=>r.coverage.some(x=>x.component===k)))throw Error("Incomplete original domain coverage");
 for(const x of r.coverage){requireText(x.definition_id,x.component+" definition");if(!Object.hasOwn(r.inputs,x.source_input))throw Error("Missing definition source "+x.component);}
 const seam=r.shoulder_cone_seam;if(!seam)throw Error("Actual shoulder/cone seam is required");
 requireText(seam.certificate_id,"shoulder/cone certificate");requireText(seam.definition_input,"shoulder/cone source");
 if(!Object.hasOwn(r.inputs,seam.definition_input))throw Error("Unbound shoulder/cone definition");
 if(!seam.parameters||typeof seam.parameters!=="object"||!Object.keys(seam.parameters).length)throw Error("Actual seam parameters required");
 if(!seam.widths_exact||!Object.values(seam.widths_exact).length)throw Error("Actual seam widths required");
 for(const [k,v]of Object.entries(seam.widths_exact))if(!positiveExactArcWidth(v,seam.parameters))throw Error("Positive exact actual bridge width "+k);
 if(!r.placement||typeof r.placement!=="object"||!Object.keys(r.placement).length)throw Error("Actual common spatial placement required");
 return true;
}
function verifyClosure(r,c){
 if(c?.schema!=="HELD10-CLOSED-SURFACE-LEDGER-v1"||c.complete_unmarked_c2_surface!==true||c.whole_spatial_domain!==true||c.all_material_angles!==true)throw Error("No complete original closed-surface ledger");
 for(const [k,v]of Object.entries(EXPECTED))if(c[k]!==v)throw Error("Closure certificate belongs to another input "+k);
 if(!family.same(c.exact_flat_radius,r.exact_flat_radius))throw Error("Different exact fixed cuff");
 if(JSON.stringify(c.time_interval_exact)!=='["0","1"]')throw Error("Closure time range");
 if(c.shoulder_cone_certificate_id!==r.shoulder_cone_seam.certificate_id||JSON.stringify(c.shoulder_cone_parameters)!==JSON.stringify(r.shoulder_cone_seam.parameters)||JSON.stringify(c.shoulder_cone_widths_exact)!==JSON.stringify(r.shoulder_cone_seam.widths_exact)||JSON.stringify(c.placement)!==JSON.stringify(r.placement))throw Error("Actual bridge/placement not identical to its verified ledger");
 if(!Array.isArray(c.proof_files)||!c.proof_files.length)throw Error("Original proof files required");
 for(const p of c.proof_files){if(!r.inputs[p.input]||r.inputs[p.input].sha256!==requireHash(p.sha256,"proof file"))throw Error("Unbound original proof file "+p.input);requireText(p.result_id,"original result");}
 if(!COMPONENTS.every(k=>c.covered_components?.includes(k)))throw Error("Incomplete closed surface certificate");
 return true;
}
function run(recipePath,outPath){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),sha=b=>crypto.createHash("sha256").update(b).digest("hex"),recipeBytes=fs.readFileSync(recipePath),r=JSON.parse(recipeBytes);
 registryShape(r);if(sha(fs.readFileSync(require.resolve("./registered_closed_family.cjs")))!==r.family_source_sha256)throw Error("Different material family source");
 const dir=path.dirname(path.resolve(recipePath)),readRef=z=>{const p=path.resolve(dir,z.path),b=fs.readFileSync(p);if(sha(b)!==z.sha256)throw Error("Changed original input "+z.path);return {path:p,bytes:b};},paths={};
 for(const [k,v]of Object.entries(r.inputs))paths[k]=readRef(v).path;
 const marker=JSON.parse(readRef(r.marked_definition).bytes);family.validateMarkers(marker);
 const closure=JSON.parse(readRef(r.closure_certificate).bytes);verifyClosure(r,closure);
 const providerFile=readRef(r.provider).path,provider=require(providerFile).createProvider(r,paths,closure);
 if(!provider||JSON.stringify(provider.identity)!==JSON.stringify(EXPECTED))throw Error("Provider fixed-field identity mismatch");
 if(!family.same(provider.exactFlatRadius,r.exact_flat_radius))throw Error("Provider changed exact cuff");
 if(provider.closure_certificate_sha256!==r.closure_certificate.sha256)throw Error("Provider not bound to its actual closure");
 const mesh=family.meshStates(provider,r.north_rings,r.angular_count||96,marker);fs.mkdirSync(outPath,{recursive:true});
 const cacheBytes=Buffer.from(JSON.stringify(mesh)+"\n"),cacheGzip=require("node:zlib").gzipSync(cacheBytes),cache={schema:"HELD10-FINITE-MESH-CACHE-v1",file:"finite-mesh-states.json.gz",sha256:sha(cacheBytes),gzip_sha256:sha(cacheGzip),recipe_sha256:sha(recipeBytes),writer_sha256:sha(fs.readFileSync(__filename)),family_sha256:r.family_source_sha256,vertices:mesh.labels.length,faces:mesh.faces.length,scope:"Already evaluated finite points and fixed material labels; reusable for triangle diagnostics without any new original-field solve."};
 fs.writeFileSync(path.join(outPath,cache.file),cacheGzip);fs.writeFileSync(path.join(outPath,"finite-mesh-cache.json"),JSON.stringify(cache,null,2)+"\n");
 let z;try{z=render(mesh,r.exact_flat_radius);}catch(error){const failure={message:String(error.message),cache,face_diagnostic:error.face_diagnostic||null};fs.writeFileSync(path.join(outPath,"finite-mesh-failure.json"),JSON.stringify(failure,null,2)+"\n");console.error(JSON.stringify(failure));throw error;}
 for(let i=0;i<z.files.length;i++){const x=z.files[i];fs.writeFileSync(path.join(outPath,x.name),x.content);z.report.files[i].sha256=sha(Buffer.from(x.content,"ascii"));}
 const m={...z.report,registered_recipe_sha256:sha(recipeBytes),registry:r,source_sha256:sha(fs.readFileSync(__filename)),closure_certificate_sha256:r.closure_certificate.sha256,provider_sha256:r.provider.sha256,
 preview_error_ledger:typeof provider.previewErrorLedger==="function"?provider.previewErrorLedger():{scope:"Floating preview evaluations are not claimed to be rigorous vertex enclosures. Consume the original continuous proof separately."}};
 fs.writeFileSync(path.join(outPath,"mesh.json"),JSON.stringify(m,null,2)+"\n");return m;
}
module.exports={EXPECTED,COMPONENTS,registryShape,verifyClosure,positiveExactArcWidth,exactOutward,faceDiagnostic,render,run};
if(require.main===module){const [recipe,out]=process.argv.slice(2);if(!recipe||!out)throw Error("Usage: registered_family_mesh.cjs COMPLETE_RECIPE.json OUTDIR");const z=run(recipe,out);process.stdout.write(JSON.stringify({files:z.files,vertices:z.vertices,triangles:z.triangles,closure:z.closure_certificate_sha256})+"\n");}
