/* A whole physical raw direction, differentiated once through the original Cauchy map. */
"use strict";
const {cauchyInitial}=require("./analytic_raw_cone_derivatives.cjs"),{solve}=require("./common_cap_cauchy_tangent.cjs");
function initialFromDirection(raw,N,M,labels,physical){
 if(labels.length!==physical.length||labels.some(s=>!/^([zp])([0-9]+)$/.test(s))||physical.some(x=>!Number.isFinite(x)))throw Error("Invalid full physical direction");
 const z=cauchyInitial(raw,N,M,null);
 for(let j=0;j<physical.length;j++){
  if(!physical[j])continue;
  const label=labels[j],q=cauchyInitial(raw,N,M,[label[0],+label.slice(1)]),w=physical[j];
  for(const name of ["dy","dc","dspeed","dtheta"])for(let i=0;i<z[name].length;i++)z[name][i]+=w*q[name][i];z.dmu+=w*q.dmu;
 }
 return z;
}
function verifyFiles(rawPath,geoPath,controlPath,trialPath,fullEdgePath,halfEdgePath,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),read=p=>JSON.parse(fs.readFileSync(p)),encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),sha=p=>hash(fs.readFileSync(p));
 const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),control=read(controlPath),shared=path.resolve(path.dirname(controlPath),control.shared_definition.file);
 if(sha(rawPath)!==control.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(shared)!==control.shared_definition.sha256)throw Error("Changed original common inputs");
 const raw=install(read(rawPath),control,read(shared)),geo=read(geoPath),curve=hash(encode(canonical(raw))),trial=read(trialPath),direction=trial.direction;
 if(curve!==control.complete_cartesian_words_sha256||trial.parent_canonical_sha256!==curve)throw Error("Direction is not at the same complete curve");
 const physical=direction.coordinates.map((x,i)=>x*direction.units[i]),options={nodes:1024,modes:224,step:.000035,stop:.2566,orders:192};
 const q=solve(raw,geo,null,{...options,initialProvider:(r,n,m)=>initialFromDirection(r,n,m,direction.modes,physical)}),end=q.base.records.at(-1),delta=q.derivative.records.at(-1),checks=[];
 fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,"direction.json"),encode(q));
 for(const [file,fraction]of[[fullEdgePath,1],[halfEdgePath,.5]]){
  const state=read(file),edge=state.edge,row={canonical_curve:state.identity.canonical_curve,fraction,edge_sha256:sha(file)};
  if(state.identity.metric_windows!==sha(geoPath))throw Error("Different metric in actual return");
  for(const name of ["height","radial"]){const err=end[name].map((x,i)=>edge[name][i]-x-fraction*delta[name][i]);row[name]={max:Math.max(...err.map(Math.abs)),l2:Math.hypot(...err),derivative_l2:Math.hypot(...delta[name])};}
  checks.push(row);
 }
 const report={canonical_curve:curve,trial:sha(trialPath),direction_sha256:hash(encode(direction)),tangent_sha256:hash(encode(q)),options,checks};
 fs.writeFileSync(path.join(out,"check.json"),encode(report));console.log(encode(report));return report;
}
if(require.main===module)verifyFiles(...process.argv.slice(2));
module.exports={initialFromDirection,verifyFiles};
