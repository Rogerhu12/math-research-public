"use strict";
function run(half=true){
 const parent=require("./3f95_r262_spatial_tensor_section.cjs"),child=require("./3f95_r262_spatial_tensor_priced_section.cjs"),{spectrum}=require("./3f95_r262_spatial_tensor_compare.cjs"),{grid}=require("./3f95_r262_spatial_tensor_pricing.cjs");
 const c=half?{ng:5,held:false,phases:Array.from({length:8},(_,i)=>Math.PI*(i+.5)/8),ys:Array.from({length:130},(_,i)=>-.0388+.0776*(i+.413)/130)}:grid(),a=parent.build(c),b=child.build(c),n=half?25:47,
 best=c.phases.map(()=>Array.from({length:half?1:2},()=>[0,0])),G=[0,0];for(let j=0;j<n;j++){
 const x=.111+.309*(half?(j+.337)/25:(j+.46)/47),left=a.ring(x),right=b.ring(x),g=half?0:j%2;
 for(let k=0;k<c.phases.length;k++)for(let i=0;i<c.ys.length;i++){const gg=left.target[i];if(gg.some((v,l)=>v!==right.target[i][l]))throw Error("two targets differ");
 const p=[left.jets[k][i],right.jets[k][i]];for(let m=0;m<2;m++){best[k][g][m]=Math.max(best[k][g][m],spectrum(p[m],gg));G[m]=Math.max(G[m],Math.abs(p[m][2].reduce((s,u)=>s+u*u,0)-gg[2]));}}}
 const peak=[0,1].map(m=>Math.max(...best.flatMap(v=>v.map(w=>w[m]))));if(!(peak[1]<peak[0]))throw Error("observed peak did not decrease");return {shape:child.frozen,count:n*c.phases.length*c.ys.length,best,peak,G};
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(process.argv[2]!=="design")));
