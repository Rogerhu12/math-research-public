/* Independent centered perturbations of the original Cartesian and development programs. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {hex,lattice,radial}=require("./raw100_inward_height.cjs"),{install}=require("./joint_cap_extended_dirichlet.cjs"),{changedRaw,changedPlanar}=require("./joint_cap_raw_dirichlet.cjs");
const cartesian=require("./common_cap_cartesian_cauchy.cjs").solve,vertical=require("./common_cap_cauchy_tangent.cjs").solve;
const {inner}=require("./keep_extended_taylor_port.cjs"),{capTerms,polynomialTrace,fourierTrace,radialData}=require("./common_cap_cartesian_development.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function maxDifference(a,b){let peak=0,size=0;function visit(x,y){if(Array.isArray(x)||ArrayBuffer.isView(x)){for(let j=0;j<x.length;j++)visit(x[j],y[j]);}else{peak=Math.max(peak,Math.abs(x-y));size=Math.max(size,Math.abs(y));}}visit(a,b);return {error:peak,size,relative:peak/Math.max(size,1e-300)};}
function run(rawPath,geoPath,controlPath,paid,responsePath,spatialPath,out){
 const c=read(controlPath),raw=install(read(rawPath),c,read(path.resolve(path.dirname(controlPath),c.shared_definition.file))),geo=read(geoPath),response=read(responsePath),spatial=read(spatialPath),checks=[],coarse=fs.existsSync(out+".partial")?read(out+".partial"):[];
 if(response.identity.canonical_curve!==c.complete_cartesian_words_sha256||spatial.response!==sha(responsePath))throw Error("Mismatched derivative point");
 for(const type of ["z","p"]){
  const i=response.columns.findIndex(x=>x[0]===type&&x[1]===24),entry=response.shape[i],unit=response.units[i],column=response.columns[i];
  const old=vertical(raw,geo,column,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224,unit}).derivative.records.at(-1);
  const height=maxDifference([entry.edge.height,entry.edge.radial],[old.height,old.radial]);if(height.relative>1e-10)throw Error("Cartesian lift changed verified original height derivative");
  const rows=[],centeredValues=[];
  for(const h of (type==="z"?[2e-9,1e-9]:[2e-10,1e-10])){
   const change=type==="z"?changedRaw:changedPlanar,plus=change(raw,[[24,h]],hex),minus=change(raw,[[24,-h]],hex),values=[];
   for(let axis=0;axis<3;axis++){
    const options={nodes:1024,modes:224,step:.000035,stop:.2566,orders:224,axis},a=cartesian(plus,geo,options).records.at(-1),b=cartesian(minus,geo,options).records.at(-1);
    values.push(a.data.map((row,k)=>row.map((v,j)=>(v-b.data[k][j])*unit/(2*h))));
   }
   centeredValues.push(values);const q=maxDifference(values,entry.edge.faces.map(f=>f.data));rows.push({raw_step:h,...q});console.log(JSON.stringify({kind:"cartesian_centered",column,...rows.at(-1)}));
  }
  const richardson=maxDifference(centeredValues[1].map((a,i)=>a.map((row,j)=>row.map((x,k)=>(4*x-centeredValues[0][i][j][k])/3))),entry.edge.faces.map(f=>f.data));
  checks.push({kind:"original_three_cartesian_components",column,height_consistency:height,centered:rows,richardson});fs.writeFileSync(out+".partial",encode(checks));if(richardson.relative>2e-5)throw Error("Original Cartesian centered check failed: "+JSON.stringify(rows));
 }
 const scales=c.polar_delta_hex.map(hex);
 for(let i=0;i<6;i++){
  const unit=response.polar_units[i],rows=[];
  for(const factor of [16,8]){
   const a=scales.slice(),b=scales.slice();a[i]+=factor*unit;b[i]-=factor*unit;
   const hi=inner(a),lo=inner(b),q=maxDifference(hi.slice(0,2).map((row,k)=>row.map((v,j)=>(v-lo[k][j])/(2*factor))),[response.variations[i].inner_height,response.variations[i].inner_radial]);
   rows.push({factor,...q});if(q.relative>2e-5)throw Error("Original exact polar centered check failed");
  }
  checks.push({kind:"original_rational_polar_boundary",column:i,centered:rows});
 }
 const developmentSource=fs.readFileSync(require.resolve("./common_cap_cartesian_development.cjs"),"utf8"),marker="return {max,where,components:parts";
 if(developmentSource.split(marker).length!==2)throw Error("Missing original full Cartesian observation point");
 const evaluate=new Function("require","module",developmentSource.replace(marker,"return {actual:F,reference:RR,max,where,components:parts")+"\nreturn evaluateDevelopment;")(require,{});
 const trial=read(path.join(paid,"trial.json")),material=read(path.join(paid,"field.json")).material,edge=read(path.join(paid,"height-edge.json")).edge,faces=[0,1,2].map(a=>read(path.join(paid,`cartesian-edge-${a}.json`)).edge),rd=radialData(material,geo,raw),count=response.actual.maxOuter/2+1;
 const j=6+response.columns.findIndex(x=>x[0]==="z"&&x[1]===24),v=response.actual.variations[j],rhs=response.variations[j],truth=trial.development.results.outer,r=.2566,[E,,d]=radial(r,hex(raw.R_hex),hex(raw.W_hex),geo.coefficients_hex.map(hex));
 const H=edge.height.slice(0,count),S=edge.radial.slice(0,count),ds=v.outer.signed.map((x,k)=>x+(rhs.outer_radial[k]||0)),baselineS=response.actual.outer.signed.map((x,k)=>x+(S[k]||0));
 const combine=(a,b,t)=>Array.from({length:Math.max(a.length,b.length)},(_,k)=>(a[k]||0)+t*(b[k]||0)),deltaFaces=response.shape[j-6].edge.faces,rows=[];
 function one(t){const ff=faces.map((f,a)=>({...f,data:f.data.map((row,k)=>combine(row,deltaFaces[a].data[k],t))}));return evaluate(r,E,d,x=>fourierTrace(ff,x),truth.range_axisX+t*v.observation.axis[0],truth.range_axisY+t*v.observation.axis[1],[combine(H,rhs.outer_height,t),combine(baselineS,ds,t)],{signed:[]},combine(rd.second.outer,v.observation.second.outer,t),lattice,4096);}
 for(const factor of [128,64]){
  const a=one(factor),b=one(-factor),actual=[];
  for(let k=0;k<a.actual.length;k+=spatial.stride)actual.push(a.actual[k].map((row,l)=>row.map((x,h)=>(x-a.reference[k][l][h]-b.actual[k][l][h]+b.reference[k][l][h])/(2*factor))));
  const q=maxDifference(actual,spatial.sides.outer.columns[j].rows);rows.push({factor,...q});if(q.relative>2e-5)throw Error("Actual Cartesian development centered check failed");
 }
 checks.push({kind:"original_actual_development_six_jets",column:response.columns[j-6],centered:rows});
 const report={canonical:response.identity.canonical_curve,response:sha(responsePath),spatial_response:sha(spatialPath),source:sha(__filename),checks,coarser_attempts:coarse,scope:"Finite centered checks support the analytic derivatives; they do not replace interval or between-node validation."};
 fs.writeFileSync(out,encode(report));console.log(JSON.stringify({sha256:hash(encode(report)),checks}));return report;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
