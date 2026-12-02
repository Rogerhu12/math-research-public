"use strict";
const fs=require("node:fs");
const {hex,solve,lattice}=require("./raw100_inward_height.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs");
const {produce,hash,words}=require("./joint_positive_height.cjs");
const {q,Q,fl,metricRange,SCALE,measure,closure,endTurns}=require("./joint_positive_annulus_guard.cjs");
const {estimate,signedComparisons}=require("./joint_positive_ports.cjs");
const ids={
 raw:"9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7",
 geo:"acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5",
 ctrl:"406c31f329aa19fc2ea0c0dde5ed7d52396acb98f5904768cce5d41ba137d0dc",
 signed:"32547cec7ce5d44ca5d2e52d1b8d3e42763837f9ee91913a29c46c25c3a42289",
 canonical:"b0d6edf1145c33f73d681f69d7e28037941a1037352ff8028a3f583f56367d44",
 outer:"24a7f8f0fa3f09d5e86fd99c5a929260338d2a94e9f31c08167a258e9dbacf3a",
 inner:"dcb87ff8bf791f946f1666c9c64a2ab133f7b62abb69d6c448625fc3812af314",
};
const cuts=[18000,30000,45000,50000,65000,70000,100000,120000,150000,160000,200000,220000,240000,250000,256600];
function nested(factor){
 if(!Number.isSafeInteger(factor)||factor<1)throw Error("Grid factor");
 const rat=[];
 for(let i=1;i<cuts.length;i++){
   const d=cuts[i]-cuts[i-1],n=factor*Math.ceil(d/775);
   for(let j=0;j<n;j++)rat.push([n*cuts[i-1]+j*d,n*1000000]);
 }
 rat.push([1283,5000]);return rat;
}
function metricDomain(raw,geo){
 const R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(x=>fl(hex(x)));
 const ends=[...cuts,265000],blocks=[];let count=0;
 for(let i=1;i<ends.length;i++){
   let mn=null,mx=null;
   for(let j=ends[i-1];j<ends[i];j+=100){
     const k=Math.min(ends[i],j+100),l=q(j,1000000),h=q(k,1000000);
     const [r,E,p]=metricRange(Q.box(l.l,h.h),R,W,co,(j+k)/2000000),K=p.div(r.pow(2).mul(E.pow(2)));
     if(K.l<=0n)throw Error("Curvature crossed zero on "+j);
     if(mn===null||mn>K.l)mn=K.l;if(mx===null||mx<K.h)mx=K.h;count++;
   }
   blocks.push([ends[i-1],ends[i],mn.toString(),mx.toString()]);
 }
 return {count,scale:SCALE.toString(),blocks};
}
function generate(raw,geo,c,signed,factor,edge,identity=ids){
 const changed=install(raw,c,signed),id=hash(JSON.stringify(canonical(changed))+"\n");
 if(id!==identity.canonical||id!==c.complete_cartesian_words_sha256)throw Error("Physical curve");
 const port=inner(c.polar_delta_hex.map(hex)),right=edge||solve(changed,geo,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:192}).records.at(-1);
 if(hash(words(port.flat()))!==identity.inner||hash(words([...right.height,...right.radial]))!==identity.outer)throw Error("Different defining physical edge words");
 const rat=nested(factor),r=rat.map(([a,b])=>a/b);
 const physical=dirichlet(changed,geo,port,right,{radii:r,nr:r.length-1,nt:256,maxOuter:192,field:true});
 const T=physical.material,field=T.relative_height,jets=produce({nt:256,r,field,base:T.base},port,right,lattice,96);
 delete physical.material;
 return {canonical:id,control:identity.ctrl,raw:identity.raw,geometry:identity.geo,radial:rat,field,jets,inner:port,outer:right,physical,base:T.base};
}
function verify(w,raw,geo,factor){
 const j=w.jets,rat=w.radial,L=rat.length-1;
 if(w.raw!==ids.raw||w.geometry!==ids.geo||w.control!==ids.ctrl||w.canonical!==ids.canonical||JSON.stringify(rat)!==JSON.stringify(nested(factor)))throw Error("Different material");
 if(hash(words(w.inner.flat()))!==ids.inner||hash(words([...w.outer.height,...w.outer.radial]))!==ids.outer)throw Error("Different boundary");
 if(j.length!==L+1||!j.every(a=>a.length===3&&a.every(b=>b.length===97&&b.every(Number.isFinite))))throw Error("Invalid signed trial");
 if(j[0][0][0]!==0||!Number.isFinite(w.base)||j[L][0][0]!==w.outer.height[0]-w.base)throw Error("Relative mean gauge");
 for(let k=1;k<=96;k++)if(j[0][0][k]!==(w.inner[0][k]||0)||j[L][0][k]!==w.outer.height[k])throw Error("Boundary height");
 const rows=measure(j,rat,raw,geo,hex,Array.from({length:L},(_,i)=>i)),barrier=closure(rows,rat,j);
 const turn=endTurns(j,rat,raw,geo,hex,[[0,"0"],[L,"-.0000002"]]);
 if(BigInt(turn[0].scaled_lower)<=0n||BigInt(turn[1].scaled_upper)>=0n||barrier.all_gradient_upper>=.083)throw Error("Uncertified continuous period bracket");
 const ports=estimate(w,raw,geo,rows);
 const inner_comparison=factor===2?(w.transmission?signedComparisons(w,raw,geo,rows,"-.0000004",".000000029"):signedComparisons(w,raw,geo,rows,"-.000002")):null;
 return {identities:ids,field_hash:hash(words(w.field)),jet_hash:hash(words(j.flat(2))),cell_hash:hash(words(rows.flat())),physical:w.physical,barrier,rotation:turn,ports,inner_comparison,curvature:metricDomain(raw,geo)};
}
module.exports={ids,metricDomain,nested,generate,verify};
if(require.main===module){
 const [action,base,geometry,control,sig,fParam,wPath,out,edgePath]=process.argv.slice(2),factor=Number(fParam);
 const read=(path,id)=>{const bytes=fs.readFileSync(path);if(id&&hash(bytes)!==id)throw Error("Input SHA "+path);return JSON.parse(bytes);};
 const raw=read(base,ids.raw),geo=read(geometry,ids.geo),c=read(control,ids.ctrl),s=read(sig,ids.signed);
 if(action==="metric"){fs.writeFileSync(wPath,JSON.stringify(metricDomain(raw,geo))+"\n");}
 else if(action==="generate"){const edge=edgePath?read(edgePath):undefined;fs.writeFileSync(wPath,JSON.stringify(generate(raw,geo,c,s,factor,edge))+"\n");}
 else if(action==="verify"){fs.writeFileSync(out,JSON.stringify(verify(read(wPath),raw,geo,factor))+"\n");}
 else throw Error("Expected metric, generate or verify");
}
