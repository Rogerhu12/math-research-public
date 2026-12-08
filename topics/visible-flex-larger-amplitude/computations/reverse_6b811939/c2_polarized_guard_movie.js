'use strict';
const V=require('./c2_polarized_cubic_fit'),B=require('./c2_polarized_cubic_radial'),P=require('./c2_polarized_poles'),G=require('./c2_polarized_cubic_guard'),A=require('./c2_polarized_signed_axis'),S=require('./c2_polarized_continuation_case');
function run(emit=()=>{},keep=false){
 const w=V.word,n=36,j=4,D0=A.scan(V.frozen(w,w.b,240).w,w.b,72,true,8).D,key=z=>[z.k,z.m,z.l].join('/'),src=B.modes(n,j,false),list=src.map(key),each=[],factors=[];
 let old=Array(src.length).fill(0),before=0;
 for(let i=8;i>=1;i--){const u=i===8?0:Math.cos(Math.PI*i/16),sub=B.modes(n,j,u===0),ids=sub.map(z=>list.indexOf(key(z))),start=ids.map(id=>old[id]*(1-u*u)/(1-before*before));
 const r=G.fit(w,n,j,u,start,8,60,26,true),full=Array(src.length).fill(0);ids.forEach((id,k)=>full[id]=r.x[k]);each.push([u,full]);before=u;old=full;
 emit({node:i,u,columns:sub.length,steps:r.hist.length,train:r.hist[r.hist.length-1]});}
 each.push([1,Array(src.length).fill(0)]);const m=x=>(x.k?x.m:x.m-1),xs=[],ys=[];
 for(let [u,x] of [...each].reverse())if(u){xs.push(-u);ys.push(x.map((v,k)=>m(src[k])%4===0?v:-v));}for(let [u,x] of each){xs.push(u);ys.push(x);}
 for(let i=0;i<=32;i++){const u=i===16?0:Math.cos(Math.PI*i/32),y=src.map((z,k)=>S.spline(xs,ys.map(r=>r[k]),u)),x=u===0?y.filter((v,k)=>m(src[k])%4===0):y;
 const a=V.audit(w,n,j,120,54,u,x,D0),p=P.pole(w,n,j,u,x,D0,true);factors.push({i,u,G:Math.max(a.G,...p.map(z=>z.G)),rms:a.rms,CD:Math.max(a.CD,...p.map(z=>z.CD)),minOffset:Math.min(a.offsetEllipsoid,...p.map(z=>z.support-D0/10)),minDet:Math.min(a.minDet,...p.map(z=>z.I[0]*z.I[1])),interiorAt:a.at,curvAt:a.curvAt,poles:p.map(z=>z.CD)});emit(factors.at(-1));}
 const ret={D0,n,j,phases:factors.length,peakG:Math.max(...factors.map(x=>x.G)),peakCD:Math.max(...factors.map(x=>x.CD)),minDet:Math.min(...factors.map(x=>x.minDet)),minOffset:Math.min(...factors.map(x=>x.minOffset)),atG:factors.reduce((a,b)=>a.G>b.G?a:b).i,atCD:factors.reduce((a,b)=>a.CD>b.CD?a:b).i};
 return keep?{ret,each,factors}:ret;
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(x=>console.log(JSON.stringify(x)))));