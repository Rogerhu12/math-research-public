"use strict";
const fs=require("node:fs"),crypto=require("node:crypto");
const {chartPoints}=require("./joint_radial_development.cjs"),{chartTangent}=require("./common_cap_cartan_chart_tangent.cjs");
function run(rawPath,geoPath){
 const read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
 if(sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Different fixed metric inputs");
 const raw=read(rawPath),geo=read(geoPath),radial=[[18,1000],[22,1000],[30,1000],[50,1000]],a=[[-.01,2],[.001,2],[-.0005,3],[.00002,1]],b=[[.03,2],[.02,1],[.08,2],[-.01,3]];
 const jets=coeff=>radial.map(([p,q])=>{const r=p/q;return [0,1,2].map(d=>coeff.map(([c,k])=>d===0?c*r**k:d===1?c*k*r**(k-1):k<2?0:c*k*(k-1)*r**(k-2)));});
 const w={radial,jets:jets(a),base:.07},v={jets:jets(b),base_shift:.03125},indices=[0,13,64,128,201,256,511],options={angles:512,indices,splits:3,history:true};
 const out=chartTangent(w,raw,geo,v,options),base=chartPoints(w,raw,geo,512,indices,3);
 if(JSON.stringify(base)!==JSON.stringify(out.base))throw Error("Original complete chart base changed");
 const rows=[];
 for(const h of [.1,.05,.025,.0125]){
  const shifted=t=>({...w,base:w.base+t*v.base_shift,jets:w.jets.map((n,i)=>n.map((a,d)=>a.map((x,k)=>x+t*v.jets[i][d][k])))});
  const plus=chartPoints(shifted(h),raw,geo,512,indices,3),minus=chartPoints(shifted(-h),raw,geo,512,indices,3);
  let error=0,norm=0;const components=Array(5).fill(0);
  for(let j=0;j<indices.length;j++)for(let i=0;i<radial.length;i++)for(let k=0;k<5;k++){
   const linear=out.derivative.samples[j].curve[i][k],fd=(plus.samples[j].curve[i][k]-minus.samples[j].curve[i][k])/(2*h),e=Math.abs(fd-linear);
   error=Math.max(error,e);norm=Math.max(norm,Math.abs(linear));components[k]=Math.max(components[k],e);
  }rows.push({h,error,norm,relative:error/norm,components});
 }
 for(let i=1;i<rows.length;i++){const ratio=rows[i-1].error/rows[i].error;if(!(ratio>3.5&&ratio<4.5))throw Error("Unresolved original complete chart derivative: "+JSON.stringify(rows));}
 const onlyShift={jets:w.jets.map(n=>n.map(a=>a.map(()=>0))),base_shift:1},translation=chartTangent(w,raw,geo,onlyShift,options);
 for(const sample of translation.derivative.samples)for(const p of sample.curve)if(p.some((x,k)=>x!==(k===3?1:0)))throw Error("A common height shift changed a Cartesian frame");
 const report={scope:"Independent synthetic whole-chart implementation check; not a bf82 field or continuous error enclosure.",base_bitwise_equal:true,pure_shift_exact:true,angles:512,splits:3,indices,rows,sources:Object.fromEntries(["joint_radial_development.cjs","raw100_inward_height.cjs","common_cap_cartan_chart_tangent.cjs", "verify_common_cap_cartan_tangent.cjs"].map(f=>[f,sha(require.resolve("./"+f))])),runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 console.log(JSON.stringify(report));return report;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
