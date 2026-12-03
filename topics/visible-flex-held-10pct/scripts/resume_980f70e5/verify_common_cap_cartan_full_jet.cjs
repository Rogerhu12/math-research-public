/* Independent finite checks for the full closed-phase Cartesian observations. */
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto");
const {chartPoints}=require("./joint_radial_development.cjs"),{fullChart}=require("./common_cap_cartan_full_jet.cjs");
function run(rawPath,geoPath){
 const read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"),raw=read(rawPath),geo=read(geoPath);
 if(sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Different fixed metric");
 const radial=[[18,1000],[22,1000],[30,1000],[50,1000]],a=[[-.01,2],[.001,2],[-.0005,3],[.00002,1]],b=[[.03,2],[.02,1],[.08,2],[-.01,3]];
 const jets=(coeff,grid=radial)=>grid.map(([p,q])=>{const r=p/q;return [0,1,2].map(d=>coeff.map(([c,k])=>d===0?c*r**k:d===1?c*k*r**(k-1):k<2?0:c*k*(k-1)*r**(k-2)));});
 const w={radial,jets:jets(a),base:.07},v={jets:jets(b),base_shift:.03125},zero={jets:jets(a).map(n=>n.map(row=>row.map(()=>0))),base_shift:0},indices=[0,13,64,128,201,256,511],options={angles:512,indices,splits:3};
 const result=fullChart(w,raw,geo,v,options),original=chartPoints(w,raw,geo,512,indices,3);
 const untangent=fullChart(w,raw,geo,zero,options);for(let j=0;j<indices.length;j++)for(const side of["inner","outer"])if(JSON.stringify(result.samples[j][side].base)!==JSON.stringify(untangent.samples[j][side].base))throw Error("A tangent changed primal angular FFT words");
 for(let j=0;j<indices.length;j++)for(const [side,i]of[["inner",0],["outer",3]])for(let d=0;d<3;d++)if(!Object.is(result.samples[j][side].base[0][d],original.samples[j].curve[i][d+1]))throw Error("Original whole-chart base changed");
 const parameter=[];
 for(const h of [.1,.05,.025,.0125]){
  const shifted=t=>({...w,base:w.base+t*v.base_shift,jets:w.jets.map((n,i)=>n.map((a,d)=>a.map((x,k)=>x+t*v.jets[i][d][k])))});
  const plus=fullChart(shifted(h),raw,geo,zero,options),minus=fullChart(shifted(-h),raw,geo,zero,options),errors=Array(6).fill(0),norms=Array(6).fill(0);
  for(let j=0;j<indices.length;j++)for(const side of["inner","outer"])for(let k=0;k<6;k++)for(let d=0;d<3;d++){
   const lin=result.samples[j][side].derivative[k][d],fd=(plus.samples[j][side].base[k][d]-minus.samples[j][side].base[k][d])/(2*h);errors[k]=Math.max(errors[k],Math.abs(fd-lin));norms[k]=Math.max(norms[k],Math.abs(lin));
  }parameter.push({h,errors,norms});
 }
 for(const k of[0,1,2,3,4]){const ratio=parameter[0].errors[k]/parameter[1].errors[k];if(!(ratio>3.5&&ratio<4.5))throw Error("Unresolved mixed parameter derivative");}
 // theta-theta finite differences eventually reach FFT/roundoff noise; retain all errors.
 if(!(parameter[1].errors[5]<1e-10))throw Error("Unresolved second angular parameter derivative");
 const angular=[];
 for(const N of[512,1024,2048]){
  const j=N/8,delta=2*Math.PI/N,base=chartPoints(w,raw,geo,N,[j-1,j,j+1],3),q=fullChart(w,raw,geo,zero,{angles:N,indices:[j],splits:3});let first=0,second=0;
  for(const [side,i]of[["inner",0],["outer",3]])for(let d=0;d<3;d++){
   const lo=base.samples[0].curve[i][d+1],mid=base.samples[1].curve[i][d+1],hi=base.samples[2].curve[i][d+1];
   first=Math.max(first,Math.abs((hi-lo)/(2*delta)-q.samples[0][side].base[2][d]));second=Math.max(second,Math.abs((hi-2*mid+lo)/(delta*delta)-q.samples[0][side].base[5][d]));
  }angular.push({N,error_theta:first,error_thetatheta:second});
 }
 for(let i=1;i<angular.length;i++)for(const k of["error_theta","error_thetatheta"]){const ratio=angular[i-1][k]/angular[i][k];if(!(ratio>3.8&&ratio<4.2))throw Error("Original position angular derivative mismatch");}
 // A macro-aligned check separates Cartan radial observations from radial quadrature error.
 const made=end=>{const grid=[[18,1000],[22,1000],[30,1000],[45,1000],[end,1]];return {radial:grid,jets:jets(a,grid),base:.07};},wr=made(.048),zr={jets:wr.jets.map(n=>n.map(row=>row.map(()=>0))),base_shift:0},sample=[0,13,64,128],splits=12,qr=fullChart(wr,raw,geo,zr,{angles:512,indices:sample,splits}),br=chartPoints(wr,raw,geo,512,sample,splits),fd=[];
 for(const h of[.001,.0005]){
  const plus=chartPoints(made(.048+h),raw,geo,512,sample,splits),minus=chartPoints(made(.048-h),raw,geo,512,sample,splits);
  fd.push(sample.map((_,j)=>Array.from({length:3},(_,d)=>{const p=plus.samples[j].curve.at(-1)[d+1],m=minus.samples[j].curve.at(-1)[d+1],b=br.samples[j].curve.at(-1)[d+1];return [(p-m)/(2*h),(p-2*b+m)/(h*h)];})));
 }
 let first=0,second=0;for(let j=0;j<sample.length;j++)for(let d=0;d<3;d++){first=Math.max(first,Math.abs((4*fd[1][j][d][0]-fd[0][j][d][0])/3-qr.samples[j].outer.base[1][d]));second=Math.max(second,Math.abs((4*fd[1][j][d][1]-fd[0][j][d][1])/3-qr.samples[j].outer.base[3][d]));}
 if(!(first<1e-10&&second<1e-8))throw Error("Original position radial observations disagree");
 const report={scope:"Synthetic implementation checks only; original fixed metric, closed-phase angular initial interpolants, and original position quadrature.",base_bitwise_equal:true,parameter,angular,radial:{endpoint:.048,splits,steps:[.001,.0005],Richardson:true,error_r:first,error_rr:second},sources:Object.fromEntries(["joint_radial_development.cjs","raw100_inward_height.cjs","common_cap_cartan_full_jet.cjs", "verify_common_cap_cartan_full_jet.cjs"].map(f=>[f,sha(require.resolve("./"+f))])),runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 console.log(JSON.stringify(report));return report;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
