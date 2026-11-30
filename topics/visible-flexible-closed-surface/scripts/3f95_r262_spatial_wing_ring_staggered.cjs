"use strict";
function independent(create,rotate){
 const xs=Array.from({length:25},(_,i)=>.111+.309*(i+.837)/25),ys=Array.from({length:125},(_,i)=>.0776*(i+.713)/125-.0388),
  t=Array.from({length:8},(_,i)=>Math.PI*(i+.5)/8);ys.push(.005,.009594,.0096,-.00278,.013355368421052637);const q=create({ys,phases:t,ng:5}),peak=t.map(()=>[0,0]),gg=[0,0],sites=t.map(()=>[null,null]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 for(const x of xs){const row=q.ring(x);for(let j=0;j<t.length;j++)for(let i=0;i<ys.length;i++)for(let k=0;k<2;k++){const raw=row.jets[j][i],[P,V,U]=k?rotate(x,t[j],raw):raw,[e,f,g]=row.target[i],kf=f/e,d=g-kf*f,ee=dot(V,V)-e,ff=dot(V,U)-f,ge=dot(U,U)-g,aa=ee/e,ab=(ff-kf*ee)/Math.sqrt(e*d),bb=(ge-2*kf*ff+kf*kf*ee)/d,h=(Math.abs(aa+bb)+Math.hypot(aa-bb,2*ab))/2;
 if(h>peak[j][k]){peak[j][k]=h;sites[j][k]=[x,ys[i],ee,ff];}gg[k]=Math.max(gg[k],Math.abs(ge));}}
 return {x:xs.length,y:ys.length,t,peak,sites,gg};
}
function run(){const src=require("./3f95_r262_spatial_wing_jet_table.cjs"),child=require("./3f95_r262_spatial_wing_ring_rotations.cjs");return independent(src.create,child.rotate);}
module.exports={independent,run};if(require.main===module)console.log(JSON.stringify(run()));
