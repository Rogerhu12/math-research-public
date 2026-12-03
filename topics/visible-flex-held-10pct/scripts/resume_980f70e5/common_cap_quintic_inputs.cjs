/* New-point analytic boundary directions, independent of any finite-difference cap field. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),{load}=require("./common_cap_quintic_trial.cjs"),{hex}=require("./raw100_inward_height.cjs"),{inner}=require("./keep_extended_taylor_port.cjs");
const {solve}=require("./common_cap_cartesian_tangent.cjs"),{polarTangent}=require("./common_cap_polar_tangent.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function save(p,x){fs.mkdirSync(path.dirname(p),{recursive:true});const text=encode(x);for(;;){try{fs.writeFileSync(p+".tmp",text);fs.renameSync(p+".tmp",p);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(p+".tmp");}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(p)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}}}
function run(rawPath,geoPath,controlPath,paid,out){
 const data=load(rawPath,geoPath,controlPath),w=read(path.join(paid,"quintic.json")),edge=read(path.join(paid,"height-edge.json")).edge,faces=[0,1,2].map(a=>read(path.join(paid,`cartesian-edge-${a}.json`)).edge),{raw,geo,control}=data;
 for(const k of ["canonical","control","shared","raw","geometry"])if(w[k]!==data.identity[k])throw Error("Different paid common quintic input");
 const sources=Object.fromEntries(["common_cap_cartesian_tangent.cjs","analytic_raw_cone_derivatives.cjs","common_cap_polar_tangent.cjs"].map(f=>[f,sha(path.join(__dirname,f))])),identity={canonical_curve:w.canonical,controls:w.control,shared_controls:w.shared,quintic:sha(path.join(paid,"quintic.json")),stored_jet:hash(words(w.jets.flat(2))),sources,runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 const scales=control.polar_delta_hex.map(hex),center=inner(scales);if(encode(center)!==encode(w.inner)||w.base!==center[0][0])throw Error("Different installed polar words");
 function memo(name,binding,fn){const key={identity,binding},file=path.join(out,name+".json");if(fs.existsSync(file)){const q=read(file);if(encode(q.key)!==encode(key)||q.sha256!==hash(encode(q.value)))throw Error("Different analytic boundary checkpoint");return q.value;}const value=fn();save(file,{key,sha256:hash(encode(value)),value});console.log(JSON.stringify({stage:"analytic_quintic_boundary",name}));if(typeof globalThis.gc==="function")globalThis.gc();return value;}
 const modes=Array.from({length:36},(_,j)=>2*j+2),columns=[...modes.map(m=>["z",m]),...modes.map(m=>["p",m])],units=columns.map(([type,m])=>m<50?(type==="z"?1e-9:1e-11):m<64?(type==="z"?1e-11:1e-13):(type==="z"?1e-13:1e-14));
 const shape=columns.map((column,j)=>memo("cauchy-"+column.join(""),{column,unit:units[j]},()=>{
  const q=solve(raw,geo,column,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224,unit:units[j]}),b=q.base.records.at(-1),v=q.derivative.records.at(-1),{faces:baseFaces,...baseEdge}=b;
  if(encode(baseFaces)!==encode(faces)||encode(baseEdge)!==encode(edge))throw Error("Original new-point Cartesian Cauchy words changed");
  return {column,unit:units[j],edge:v,variation:{label:(column[0]==="z"?"vertical":"horizontal")+"-"+column[1],inner_height:[0],inner_radial:[0],outer_height:v.height.slice(0,97),outer_radial:v.radial.slice(0,97)}};
 }));
 const polar_units=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8],polar=polar_units.map((unit,j)=>memo("polar-"+j,{column:j,unit},()=>{const q=polarTangent(scales,j,unit);if(encode(q.base)!==encode(center))throw Error("Original new-point rational polar base changed");return {column:j,unit,dterms:q.dterms,variation:{label:"polar-"+j,inner_height:q.derivative[0],inner_radial:q.derivative[1],outer_height:[0],outer_radial:[0]}};}));
 const report={identity,columns,units,polar_units,shape,polar,variations:[...polar,...shape].map(x=>x.variation),driver:sha(__filename)};save(path.join(out,"inputs.json"),report);console.log(JSON.stringify({canonical:w.canonical,shape_columns:72,polar_columns:6,sha256:hash(encode(report))}));return report;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
