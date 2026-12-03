/* Full actual-space boundary two-jets from a paid original cap response. Arrays belong in artifacts. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {hex,radial,lattice}=require("./raw100_inward_height.cjs"),{install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{inner}=require("./keep_extended_taylor_port.cjs");
const {prepare}=require("./common_cap_development_tangent.cjs"),{radialData,capTerms,polynomialTrace,fourierTrace}=require("./common_cap_cartesian_development.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function calculate(rawPath,geoPath,controlPath,paid,responsePath,out,stride=4){
 const c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file),raw=install(read(rawPath),c,read(shared)),geo=read(geoPath),response=read(responsePath),trial=read(path.join(paid,"trial.json"));
 const material=read(path.join(paid,"field.json")).material,edge=read(path.join(paid,"height-edge.json")).edge,faces=[0,1,2].map(a=>read(path.join(paid,`cartesian-edge-${a}.json`)).edge);
 const curve=hash(encode(canonical(raw)));
 if(curve!==c.complete_cartesian_words_sha256||curve!==response.identity.canonical_curve||curve!==trial.identity.canonical_curve||sha(controlPath)!==response.identity.controls||sha(shared)!==c.shared_definition.sha256||sha(rawPath)!==c.base_raw||sha(geoPath)!==trial.identity.metric_windows||sha(path.join(paid,"field.json"))!==response.identity.field_file||response.identity.field_file!==trial.field_sha256||encode(response.actual.inner)!==encode(trial.ports.inner)||encode(response.actual.outer)!==encode(trial.ports.outer))throw Error("Different paid original spatial point");
 const scales=c.polar_delta_hex.map(hex),A=inner(scales),terms=capTerms(scales),rd=radialData(material,geo,raw),co=geo.coefficients_hex.map(hex),R=hex(raw.R_hex),W=hex(raw.W_hex),count=response.actual.maxOuter/2+1;
 const ax=polynomialTrace(terms,.018,0)[0][0],ay=polynomialTrace(terms,.018,Math.PI/2)[0][1],zero=()=>Array.from({length:6},()=>[0,0,0]);
 const labels=[...response.polar.map((_,j)=>["polar",j]),...response.columns],units=[...response.polar_units,...response.units],result={};
 for(const side of ["inner","outer"]){
  const r=side==="inner"?.018:.2566,[E,,d]=radial(r,R,W,co),target=side==="inner"?t=>polynomialTrace(terms,r,t):t=>fourierTrace(faces,t),anchor=side==="inner"?[ax,ay]:[ax+r-.018+rd.axis[0],ay+r-.018+rd.axis[1]],input=side==="inner"?A:[edge.height.slice(0,count),edge.radial.slice(0,count)];
  const model=prepare(r,E,d,target,...anchor,input,response.actual[side],rd.second[side],lattice,4096),truth=trial.development.results[side];
  for(const k of ["max","where","turn","quarterAngleError","quarterEndX","quarterEndYminusAxis"])if(encode(model.baseline[k])!==encode(truth[k]))throw Error("Original Cartesian development changed at "+side+":"+k);
  const columns=response.actual.variations.map((v,j)=>{
   const rhs=response.variations[j],polar=j<6,dt=polar?response.polar[j].dterms:null,ref=side==="inner"?(polar?t=>polynomialTrace(dt,r,t):zero):(polar?zero:t=>fourierTrace(response.shape[j-6].edge.faces,t));
   const dh=rhs[side+"_height"],ds=v[side].signed.map((x,k)=>x+(rhs[side+"_radial"][k]||0)),da=polar?[0,1].map(k=>polynomialTrace(dt,.018,k*Math.PI/2)[0][k]):[0,0];
   if(side==="outer")for(let k=0;k<2;k++)da[k]+=v.observation.axis[k];
   return model.direction(dh,ds,v.observation.second[side],...da,ref,stride);
  });
  const angles=columns[0].theta,base=model.residual.filter((_,j)=>j%stride===0),ref=model.reference.filter((_,j)=>j%stride===0);
  result[side]={theta:angles,baseline:base,reference:ref,baseline_summary:model.baseline,columns:columns.map(({theta,...x})=>x)};
 }
 const report={identity:response.identity,response:sha(responsePath),driver:sha(__filename),component:sha(require.resolve("./common_cap_development_tangent.cjs")),columns:labels,units,stride,actual_development_nodes:4096,sides:result,scope:"Actual finite Cartesian two-jets at the displayed original quarter-boundary nodes; no between-node or continuum certificate is asserted."};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,encode(report));console.log(JSON.stringify({curve,columns:labels.length,quarter_nodes:result.outer.theta.length,sha256:hash(encode(report)),outer_base:result.outer.baseline_summary}));return report;
}
if(require.main===module){const [raw,geo,control,paid,response,out,stride="4"]=process.argv.slice(2);calculate(raw,geo,control,paid,response,out,+stride);}
module.exports={calculate};
