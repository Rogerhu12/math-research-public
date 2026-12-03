/* Fine-grid original cap and signed endpoint variations, with separate physical units for high material frequencies. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {hex,solve}=require("./raw100_inward_height.cjs");
const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs");
const {changedRaw,changedPlanar}=require("./joint_cap_raw_dirichlet.cjs");
const {install,canonical,polarTangents}=require("./joint_cap_extended_dirichlet.cjs");
const {project}=require("./joint_cap_signed_response.cjs");
function calculate(raw,geo,control,modes,options={}){
 const {nr=288,nt=256,shapeOrder=224,maxOuter=192,step=.000035}=options,polar=control.polar_delta_hex.map(hex),center=inner(polar);
 const edge=curve=>options.edgeProvider ? options.edgeProvider(curve,geo,{nodes:1024,modes:shapeOrder,step,stop:.2566,orders:maxOuter}) : solve(curve,geo,{nodes:1024,modes:shapeOrder,step,stop:.2566,orders:maxOuter}).records.at(-1);
 const right=edge(raw),variations=polarTangents(inner,polar);
 for(const [family,unit,change] of [["vertical",1e-9,changedRaw],["horizontal",1e-11,changedPlanar]])for(const m of modes){
   const physicalUnit=m<64?unit:(family==="vertical"?1e-13:1e-14);
   const v=edge(change(raw,[[m,physicalUnit]],hex));
   variations.push({label:family+"-"+m,inner_height:[0],inner_radial:[0],outer_height:v.height.map((z,j)=>z-right.height[j]),outer_radial:v.radial.map((z,j)=>z-right.radial[j])});
 }
 const solveOptions={nr,nt,maxOuter,variations};
 if(options.observeVariation)solveOptions.observeVariation=options.observeVariation;
 if(options.collectBoundaryData)options.collectBoundaryData(variations,right);
 const actual=(options.dirichletProvider||dirichlet)(raw,geo,center,right,solveOptions);
 function columns(items){
  const rows=[],res=[];
  for(const name of ["inner","outer"])for(let j=0;j<nt/2;j++){
    const w=j?Math.SQRT1_2:1;res.push(w*actual[name].signed[j]);rows.push(items.map(x=>w*x[name].signed[j]));
  }
  return {rows,res};
 }
 const shapes=actual.variations.slice(6),reduced=project(columns(actual.variations.slice(0,6)),columns(shapes));
 const cols=[...shapes.map((_,i)=>reduced.matrix.map(r=>r[i]*1e6)),reduced.residual.map(x=>x*1e6)],Q=[],R=Array.from({length:cols.length},()=>Array(cols.length).fill(0));
 for(let j=0;j<cols.length;j++){
   let w=cols[j].slice();
   for(let pass=0;pass<2;pass++)for(let i=0;i<j;i++){
      let v=w.reduce((a,t,k)=>a+t*Q[i][k],0);R[i][j]+=v;w=w.map((t,k)=>t-v*Q[i][k]);
   }
   R[j][j]=Math.hypot(...w);if(!R[j][j])throw Error("Singular measured response");Q.push(w.map(t=>t/R[j][j]));
 }
 return {actual,modes,original_center_RMS:Math.hypot(...columns([]).res),columns_reported:variations.map(v=>v.label),relative_units:modes.map(m=>m<64?{mode:m,z:1e-9,p:1e-11}:{mode:m,z:1e-13,p:1e-14}),polar_compensation:reduced.compensating,qr_microunits:R};
}
if(require.main===module){
 const [r,g,p,modeList,o,radial="576",angular="256"]=process.argv.slice(2),read=f=>JSON.parse(fs.readFileSync(f)),sha=f=>crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex"),c=read(p);
 if(sha(r)!==c.base_raw||sha(r)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(g)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Wrong physical source");
 const sf=path.resolve(path.dirname(p),c.shared_definition.file);if(sha(sf)!==c.shared_definition.sha256)throw Error("Wrong shared curve");
 const raw=install(read(r),c,read(sf)),id=crypto.createHash("sha256").update(JSON.stringify(canonical(raw))+"\n").digest("hex");
 if(id!==c.complete_cartesian_words_sha256)throw Error("Wrong Cartesian words");
 const modes=modeList.split(",").map(Number);if(!modes.length||modes.some((k,i)=>!Number.isInteger(k)||k<2||k%2||k>174||(i&&k<=modes[i-1])))throw Error("Strictly ascending even modes required");
 const nr=Number(radial),nt=Number(angular);if(!Number.isInteger(nr)||nr<64||nr>4096||!Number.isInteger(nt)||nt<128||nt>1024||(nt&(nt-1)))throw Error("Invalid finite grid");
 const out=calculate(raw,read(g),c,modes,{nr,nt});Object.assign(out,{source:sha(__filename),controls:sha(p),raw:id,metric_windows:sha(g)});
 fs.writeFileSync(o,JSON.stringify(out)+"\n");
}
module.exports={calculate};
