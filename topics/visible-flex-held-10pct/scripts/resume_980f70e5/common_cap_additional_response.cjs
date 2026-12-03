/* Add genuine analytic shape columns to an already paid original cap field. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {hex,radial,lattice}=require("./raw100_inward_height.cjs"),{install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs"),{dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const {axisJacobian,endpointAxisChange}=require("./common_cap_axial_variations.cjs"),{solve:tangent}=require("./common_cap_cauchy_tangent.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function atomic(p,x){fs.mkdirSync(path.dirname(p),{recursive:true});const t=p+".tmp-"+process.pid;fs.writeFileSync(t,encode(x));fs.renameSync(t,p);}
function calculate(rawPath,geoPath,controlPath,baselinePath,cacheDir,out,modes=[50,52,54,56,58,60,62]){
 const c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file),baseline=read(baselinePath);
 if(sha(rawPath)!==c.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(shared)!==c.shared_definition.sha256||!modes.length||modes.some((m,j)=>!Number.isInteger(m)||m<2||m>174||m%2||(j&&m<=modes[j-1])))throw Error("Invalid common physical inputs or modes");
 const raw=install(read(rawPath),c,read(shared)),geo=read(geoPath),curve=hash(encode(canonical(raw))),old=baseline.response,edge=old.unprojected.cauchy_edge;
 const nr=baseline.nr,nt=baseline.nt,maxOuter=old.unprojected.actual.maxOuter,count=Math.floor(maxOuter/2)+1,center=inner(c.polar_delta_hex.map(hex));
 if(curve!==c.complete_cartesian_words_sha256||baseline.identity.canonical_curve!==curve||baseline.identity.controls!==sha(controlPath)||baseline.identity.metric_windows!==sha(geoPath)||baseline.fineTheta!==4096)throw Error("Wrong already paid common field");
 const coreSources=Object.fromEntries(["raw100_inward_height.cjs","keep_positive_cap_dirichlet.cjs","keep_extended_taylor_port.cjs","common_cap_axial_variations.cjs"].map(f=>[f,sha(path.join(__dirname,f))]));
 const sourceEquivalence=[];
 for(const [f,id]of Object.entries(coreSources))if(baseline.identity.sources[f]!==id){
  const previous=baseline.identity.sources[f],known=["a722715e43cefb428a058791a9861d93a58cef76573e0cfb6b721a2723836e48","e587e94ec825b4854a0b532637ffaa528337c08cedb691bcb0a22386fff750f5","c793cf9311d738efca7271a7e45b90641f880999881025f4e60c7c1b314151ad"];
  if(f!=="keep_extended_taylor_port.cjs"||!known.includes(previous))throw Error("Changed original field or axis observer: "+f);
  // This routine verifies the complete original module hash, not the appended certificates.
  require("./common_cap_cartesian_development.cjs").capTerms(c.polar_delta_hex.map(hex));
  sourceEquivalence.push({file:f,previous,current:id,verified_original_module:known[0]});
 }
 const equation={curve:canonical(raw),metric:geo,inner:center,outer:{r:edge.r,height:edge.height.slice(0,count),radial:edge.radial.slice(0,count)},nr,nt,maxOuter,source:coreSources["keep_positive_cap_dirichlet.cjs"]};
 let saved;
 for(const f of fs.readdirSync(cacheDir).filter(f=>f.startsWith("base-field-")&&f.endsWith(".json"))){const q=read(path.join(cacheDir,f));if(encode(q.key.binding)!==encode(equation))continue;if(q.payload_sha256!==hash(encode(q.payload)))throw Error("Paid field digest mismatch");if(saved)throw Error("Ambiguous original field checkpoint");saved=q;}
 if(!saved||!(saved.payload.original_residual<5e-12))throw Error("No accepted original field to consume");
 const fieldID=hash(encode(saved.payload.material)),identity={canonical_curve:curve,controls:sha(controlPath),baseline:sha(baselinePath),field:fieldID,nr,nt,maxOuter,core_sources:coreSources,source_equivalence:sourceEquivalence,tangent_source:sha(require.resolve("./common_cap_cauchy_tangent.cjs")),initial_source:sha(require.resolve("./analytic_raw_cone_derivatives.cjs")),driver:sha(__filename),runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 for(const k of ["node","v8","deno"])if(encode(identity.runtime[k])!==encode(saved.key.runtime[k]))throw Error("Different numerical runtime for paid field: "+k);
 fs.mkdirSync(out,{recursive:true});atomic(path.join(out,"identity.json"),identity);
 const columns=[...modes.map(m=>["z",m]),...modes.map(m=>["p",m])],units=columns.map(([type,m])=>old.units.find(x=>x.mode===m)?.[type]??(type==="z"?1e-11:1e-13));
 let reused=0,computed=0;
 function memo(kind,binding,fn){const key={kind,binding},f=path.join(out,kind+"-"+hash(encode(key))+".json");if(fs.existsSync(f)){const q=read(f);if(encode(q.key)!==encode(key)||q.payload_sha256!==hash(encode(q.payload)))throw Error("Additional-column checkpoint mismatch");reused++;return q.payload;}const v=fn(),q={key,payload_sha256:hash(encode(v)),payload:v};atomic(f,q);computed++;console.log(JSON.stringify({stage:kind,label:binding.label,computed,reused,payload:q.payload_sha256}));return v;}
 const variations=columns.map((column,i)=>{
  const label=(column[0]==="z"?"vertical":"horizontal")+"-"+column[1],options={nodes:1024,modes:224,step:.000035,stop:.2566,orders:maxOuter,unit:units[i]};
  const z=memo("cauchy-tangent",{identity,options,column,label},()=>{
   const q=tangent(raw,geo,column,options),b=q.base.records.at(-1);
   if(encode(b.height)!==encode(edge.height)||encode(b.radial)!==encode(edge.radial))throw Error("Original Cauchy base changed in analytic direction "+label);
   const v=q.derivative.records.at(-1);return {label,inner_height:[0],inner_radial:[0],outer_height:v.height,outer_radial:v.radial};
  });return z;
 });
 const actual=dirichlet(raw,geo,center,edge,{nr,nt,maxOuter,seed:saved.payload.material.relative_height,variations,
  observeField:q=>{if(hash(encode(q.material))!==fieldID||q.original_residual!==saved.payload.original_residual)throw Error("Paid original field changed; analytic columns rejected");},
  observeVariation:q=>axisJacobian(q.base,q.radial,q.radii,q.nr,q.nt,q.metric),
  variationProvider:(rhs,fn)=>memo("cap-column",{identity,rhs,label:rhs.label},fn)});
 if(encode(actual.inner.signed)!==encode(old.unprojected.actual.inner.signed)||encode(actual.outer.signed)!==encode(old.unprojected.actual.outer.signed))throw Error("Paid original boundary changed");
 const E=radial(.2566,hex(raw.R_hex),hex(raw.W_hex),geo.coefficients_hex.map(hex))[0],physicalSlope=actual.outer.signed.map((x,k)=>x+(edge.radial[k]||0));
 const axes=actual.variations.map((v,j)=>{const b=variations[j],ref=endpointAxisChange(.2566,E,edge.height,edge.radial,b.outer_height,b.outer_radial,lattice);return v.observation.map((x,k)=>x-ref.axis[k]);});
 const turn=actual.variations.map((v,j)=>{const b=variations[j],ds=v.outer.signed.map((x,k)=>x+(b.outer_radial[k]||0));return endpointAxisChange(.2566,E,edge.height,physicalSlope,b.outer_height,ds,lattice).quarterAngle;});
 const report={identity,columns,units,variations,actual,axis_shape:axes,outer_turn_shape:turn,axis_baseline:old.axis_baseline_frozen,outer_turn_baseline:baseline.development.results.outer.quarterAngleError,reused,computed};
 atomic(path.join(out,"additional-response.json"),report);
 console.log(JSON.stringify({canonical_curve:curve,columns:columns.length,original_residual:actual.original_residual,linear_max:Math.max(...actual.variations.map(v=>v.max_linear_residual)),report_sha256:hash(encode(report)),reused,computed}));return report;
}
if(require.main===module){const [raw,geo,control,baseline,cache,out,ms]=process.argv.slice(2);calculate(raw,geo,control,baseline,cache,out,ms?ms.split(",").map(Number):undefined);}
module.exports={calculate};
