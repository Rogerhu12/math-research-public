"use strict";
// Necessary transverse energy for each fixed-height plane recovery at two prescribed endpoints.
const surface=require("./3f95_strong_unequal_packet_full_shifted_tensor_jets.cjs");
const exact=require("./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs");
const source=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
function probe(xs=[0,.15,.2,.3,.37],times=[0,Math.PI/2,Math.PI],order=6){
 const model=surface.make(64,160,200),S=source.source(),[nodes,w]=S.P.gauss(order);
 const end=[-.0388,.00465,.00505,.0388],edge=[...new Set([...model.yKnots,...end].map(v=>+v.toFixed(13)))].sort((a,b)=>a-b);
 const query=[],weight=[];
 for(let j=1;j<edge.length;j++){
  const h=(edge[j]-edge[j-1])/2,p=(edge[j]+edge[j-1])/2;
  nodes.forEach((v,k)=>{query.push(p+h*v);weight.push(h*w[k]);});
 }
 const G=xs.map(()=>query.map(()=>0));
 for(let k=0;k<48;k++){
  const phi=exact.nativePhase(S,k*Math.PI/48,query,4,5);
  xs.forEach((x,i)=>phi.sample(x).forEach((j,k)=>{G[i][k]+=j[2].reduce((s,v)=>s+v*v,0)/48;}));
 }
 const rows=[];
 for(const t of times){
  const phase=model.phase(t);
  xs.forEach((x,i)=>{
   const ends=phase.sample(x,end),jets=phase.sample(x,query),intervals=Math.abs(x)<=.111?[[0,1],[2,3],[0,3]]:[[0,3]];
   for(const [j,k] of intervals){
    const ell=end[k]-end[j],delta=ends[k][0].map((v,z)=>v-ends[j][0][z]),chord=Math.hypot(...delta.slice(0,2));
    let L=0,der=0,A=0,B=0,intr=0;
    for(let n=0;n<query.length;n++)if(query[n]>end[j]&&query[n]<end[k]){
     const z=jets[n][2][2],g=G[i][n],h=Math.sqrt(g-z*z);
     if(!(h>0))throw Error("positive reference horizontal speed");
     L+=weight[n]*h;der+=weight[n]*g/(2*h);A+=weight[n]*z*z;B+=weight[n]*g;intr+=weight[n]*Math.sqrt(g);
    }
    rows.push({phase:t,x,material:[end[j],end[k]],speed_excess:(chord-L)/der,energy_excess:(chord*chord/ell+A)/B-1,
      free_height_chord:delta.reduce((s,v)=>s+v*v,0)/(intr*intr)-1,
      horizontal_chord:chord,available_projection:L,squared_height_energy:A,metric_transverse_integral:B});
   }
  });
 }
 return rows;
}
module.exports={probe};
if(require.main===module)console.log(JSON.stringify(probe()));
