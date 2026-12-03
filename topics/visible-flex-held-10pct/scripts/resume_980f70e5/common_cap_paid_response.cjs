/* New common-point response on its own byte-identified, already converged cap field. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {hex,radial,lattice}=require("./raw100_inward_height.cjs"),{install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs"),{dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const {axisJacobian,endpointAxisChange}=require("./common_cap_axial_variations.cjs");
const {fourierTrace,polynomialTrace,capTerms,radialData}=require("./common_cap_cartesian_development.cjs");
const {originalWithValues,observe:radialObserver}=require("./common_cap_paid_radial_observer.cjs");
const {solve:tangent}=require("./common_cap_cartesian_tangent.cjs"),{polarTangent}=require("./common_cap_polar_tangent.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function atomic(p,x){fs.mkdirSync(path.dirname(p),{recursive:true});const t=p+".tmp-"+process.pid,content=encode(x);for(;;){try{fs.writeFileSync(t,content);fs.renameSync(t,p);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(t);}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(p)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}}}
function calculate(rawPath,geoPath,controlPath,paid,out,stage="all",selected=null){
 const control=read(controlPath),shared=path.resolve(path.dirname(controlPath),control.shared_definition.file),raw=install(read(rawPath),control,read(shared)),geo=read(geoPath),curve=hash(encode(canonical(raw)));
 const baseline=read(path.join(paid,"trial.json")),saved=read(path.join(paid,"field.json")),edge=read(path.join(paid,"height-edge.json")).edge,faces=[0,1,2].map(a=>read(path.join(paid,`cartesian-edge-${a}.json`)).edge);
 const ports=read(path.join(paid,"ports.json"));
 if(sha(rawPath)!==control.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(shared)!==control.shared_definition.sha256||curve!==control.complete_cartesian_words_sha256||baseline.identity.canonical_curve!==curve||baseline.identity.controls!==sha(controlPath)||baseline.identity.metric_windows!==sha(geoPath)||ports.field_sha256!==baseline.field_sha256||sha(path.join(paid,"field.json"))!==baseline.field_sha256||encode(ports.ports)!==encode(baseline.ports)||encode(saved.identity)!==encode(baseline.identity)||!(baseline.original_residual<5e-12))throw Error("Unidentified paid common cap field");
 const nr=baseline.identity.nr,nt=baseline.identity.nt,maxOuter=baseline.ports.maxOuter,count=maxOuter/2+1,scales=control.polar_delta_hex.map(hex),center=inner(scales),runtime={node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null};
 if(encode(runtime)!==encode(saved.identity.runtime))throw Error("Changed original numerical runtime");
 for(const f of ["raw100_inward_height.cjs","common_cap_cartesian_cauchy.cjs","keep_positive_cap_dirichlet.cjs"])if(sha(path.join(__dirname,f))!==baseline.identity.sources[f])throw Error("Changed paid field equation or Cauchy reference: "+f);
 const sources=Object.fromEntries(["common_cap_cartesian_tangent.cjs","analytic_raw_cone_derivatives.cjs","common_cap_polar_tangent.cjs","common_cap_axial_variations.cjs"].map(f=>[f,sha(path.join(__dirname,f))]));
 const fieldSHA=hash(encode(saved.material)),identity={canonical_curve:curve,controls:sha(controlPath),shared_controls:sha(shared),field_file:baseline.field_sha256,field:fieldSHA,paid_report:sha(path.join(paid,"trial.json")),nr,nt,maxOuter,sources,runtime};
 fs.mkdirSync(out,{recursive:true});atomic(path.join(out,"identity.json"),identity);
 let reused=0,computed=0;
 function memo(kind,binding,fn){const key={kind,identity,binding},file=path.join(out,kind+"-"+hash(encode(key))+".json");if(fs.existsSync(file)){const q=read(file);if(encode(q.key)!==encode(key)||q.payload_sha256!==hash(encode(q.payload)))throw Error("Paid response checkpoint mismatch");reused++;return q.payload;}const value=fn(),q={key,payload_sha256:hash(encode(value)),payload:value};atomic(file,q);computed++;console.log(JSON.stringify({stage:kind,label:binding.label,computed,reused,payload:q.payload_sha256}));if(typeof globalThis.gc==="function")globalThis.gc();return value;}
 const allModes=Array.from({length:36},(_,j)=>2*j+2),modes=selected||allModes;
 if(modes.some((m,j)=>!allModes.includes(m)||(j&&m<=modes[j-1])))throw Error("Invalid new-point shape modes");
 const columns=[...modes.map(m=>["z",m]),...modes.map(m=>["p",m])],units=columns.map(([type,m])=>m<50?(type==="z"?1e-9:1e-11):m<64?(type==="z"?1e-11:1e-13):(type==="z"?1e-13:1e-14));
 const shape=columns.map((column,j)=>memo("cauchy",{column,unit:units[j],label:column.join("")},()=>{
  const q=tangent(raw,geo,column,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224,unit:units[j]}),b=q.base.records.at(-1),v=q.derivative.records.at(-1),{faces:baseFaces,...baseEdge}=b;
  if(encode(baseEdge)!==encode(edge)||encode(baseFaces)!==encode(faces))throw Error("Original Cartesian/height Cauchy base changed in "+column.join(""));
  return {column,unit:units[j],edge:v,variation:{label:(column[0]==="z"?"vertical":"horizontal")+"-"+column[1],inner_height:[0],inner_radial:[0],outer_height:v.height.slice(0,count),outer_radial:v.radial.slice(0,count)}};
 }));
 atomic(path.join(out,"cauchy-response.json"),{identity,columns,units,shape});
 if(stage==="cauchy")return {identity,columns,units,shape};
 if(stage!=="all")throw Error("Unknown paid response stage");
 const polarUnits=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8];
 const polar=polarUnits.map((unit,j)=>memo("polar",{column:j,unit,label:"polar-"+j},()=>{
  const q=polarTangent(scales,j,unit);if(encode(q.base)!==encode(center))throw Error("Original rational polar base changed");
  return {column:j,unit,dterms:q.dterms,variation:{label:"polar-"+j,inner_height:q.derivative[0],inner_radial:q.derivative[1],outer_height:[0],outer_radial:[0]}};
 }));
 const variations=[...polar,...shape].map(q=>q.variation);
 const originalRadial=radialData(saved.material,geo,raw),observerSHA=sha(require.resolve("./common_cap_paid_radial_observer.cjs"));
 const actual=originalWithValues()(raw,geo,center,edge,{nr,nt,maxOuter,seed:saved.material.relative_height,variations,
  observeField:q=>{if(hash(encode(q.material))!==fieldSHA||q.original_residual!==baseline.original_residual)throw Error("The paid primal changed while forming its own Jacobian");},
  observeVariation:q=>{const v=radialObserver(q);if(encode(v.base)!==encode(originalRadial))throw Error("Original spatial radial observer changed the base field");delete v.base;return v;},
  variationProvider:(rhs,fn)=>memo("cap-column",{rhs,label:rhs.label,observer:observerSHA},fn)});
 if(encode(actual.inner)!==encode(baseline.ports.inner)||encode(actual.outer)!==encode(baseline.ports.outer))throw Error("The paid original DN ports changed");
 const truth=baseline.development.results.outer,E=radial(.2566,hex(raw.R_hex),hex(raw.W_hex),geo.coefficients_hex.map(hex))[0],H=edge.height.slice(0,count),S=edge.radial.slice(0,count),physicalSlope=actual.outer.signed.map((x,k)=>x+(S[k]||0));
 const axes=actual.variations.map((v,j)=>j<6?[0,1].map(k=>v.observation.axis[k]+polynomialTrace(polar[j].dterms,.018,k*Math.PI/2)[0][k]):[0,1].map(k=>v.observation.axis[k]-fourierTrace(shape[j-6].edge.faces,k*Math.PI/2)[0][k]));
 const turn=actual.variations.map((v,j)=>endpointAxisChange(.2566,E,H,physicalSlope,variations[j].outer_height,v.outer.signed.map((x,k)=>x+(variations[j].outer_radial[k]||0)),lattice).quarterAngle);
 const report={identity,driver:sha(__filename),radial_observer:observerSHA,columns,units,polar_units:polarUnits,variations,actual,shape,polar,axis_polar:axes.slice(0,6),axis_shape:axes.slice(6),outer_turn_polar:turn.slice(0,6),outer_turn_shape:turn.slice(6),axis_baseline:[truth.range_axisX-truth.ref_axisX,truth.range_axisY-truth.ref_axisY],outer_turn_baseline:truth.quarterAngleError,reused,computed};
 atomic(path.join(out,"response.json"),report);
 console.log(JSON.stringify({canonical_curve:curve,columns:columns.length,polar_columns:6,original_residual:actual.original_residual,linear_max:Math.max(...actual.variations.map(v=>v.max_linear_residual)),report_sha256:hash(encode(report)),reused,computed}));return report;
}
if(require.main===module){const [raw,geo,control,paid,out,stage="all",ms]=process.argv.slice(2);calculate(raw,geo,control,paid,out,stage,ms?ms.split(",").map(Number):null);}
module.exports={calculate};
