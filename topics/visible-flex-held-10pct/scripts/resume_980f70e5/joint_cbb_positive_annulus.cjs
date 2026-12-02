"use strict";
const fs=require("node:fs"),common=require("./joint_common_positive_annulus.cjs");
const {hex}=require("./raw100_inward_height.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const eq=require("./joint_quintic_equation.cjs"),g=require("./joint_positive_annulus_guard.cjs"),ports=require("./joint_positive_ports.cjs");
const ids={...common.ids,ctrl:"a8a5f8aa3f445d950131a97dc91d112435c753e12f19bf5f141b969464b23e97",signed:"4c4d8a2e7013b067a1be6158b0973e5bd4d06a6a3b4453c5c9d1b16e43721565",canonical:"cbb27defcd54a25056252978b81015b9758900f5c19bebb5827fb07aa57a7551",outer:"cb372a763eeb5e6d3f9537bce441f0563797cf2c8675fc695812cf55ffc5e017",inner:"4e8a42bf3b38779b5523d465381260f175b96c53c73bdd72cc4ec50de0e70f50"};
function slopeRange(trial,target,guard,N=2048){
 const {q,Q,fl,dec,SCALE,trig}=guard,zero=q(0),one=q(1),tab=trig(N).C.map(fl),M=Math.max(trial.length,target.length)-1;
 const coeff=Array.from({length:M+1},(_,i)=>fl(trial[i]||0).sub(fl(target[i]||0)));
 const mag=coeff.reduce((s,c)=>s.add(c.abs()),zero),e=mag.mul(dec(".000000000000001"));
 let lo=null,up=null,idx=-1;for(let j=0;j<=N/2;j++){let y=zero;for(let i=0;i<=M;i++)y=y.add(coeff[i].mul(tab[(i*j)&(N-1)]));y=y.add(Q.box(-e.h,e.h)).abs();if(lo===null||y.l>lo){lo=y.l;idx=j;}if(up===null||y.h>up)up=y.h;}
 const norm=Q.box(0n,up).div(one.sub(q(355*M,113*N).pow(2).div(q(2))));
 return {lower:Number(lo)/Number(SCALE),upper:Number(norm.h)/Number(SCALE),sample_index:idx,nodes:N};
}
function verify(w,raw,geo,identity=ids,negativeStart="-.00000045",positiveStart=".000000032"){
 const j=w.jets,rat=w.radial,N=j.length-1;
 if(w.canonical!==identity.canonical||w.control!==identity.ctrl||w.raw!==identity.raw||w.geometry!==identity.geo||JSON.stringify(rat)!==JSON.stringify(common.nested(N/313)))throw Error("Different marked problem");
 if(hash(words(w.inner.flat()))!==identity.inner||hash(words([...w.outer.height,...w.outer.radial]))!==identity.outer)throw Error("Different defining jets");
 if(!j.every(n=>n.length===3&&n.every(r=>r.length===97&&r.every(Number.isFinite)))||N!==rat.length-1||j[0][0][0]!==0||j[N][0][0]!==w.outer.height[0]-w.base)throw Error("Quintic data");
 for(let k=1;k<=96;k++)if(j[0][0][k]!==(w.inner[0][k]||0)||j[N][0][k]!==w.outer.height[k])throw Error("Changed physical boundary height");
 const rows=g.measure(j,rat,raw,geo,hex,Array.from({length:N},(_,i)=>i));
 const barrier=g.closure(rows,rat,j),rotation=g.endTurns(j,rat,raw,geo,hex,[[0,"0"],[N,"-.0000002"]]);
 if(BigInt(rotation[0].scaled_lower)<=0n||BigInt(rotation[1].scaled_upper)>=0n||barrier.all_gradient_upper>=.083)throw Error("Missing exact rotation bracket");
 const fin=ports.estimate(w,raw,geo,rows),comp=ports.signedComparisons(w,raw,geo,rows,negativeStart,positiveStart);
 return {identities:identity,field:hash(words(w.field)),jets:hash(words(j.flat(2))),cells:hash(words(rows.flat())),maximum_EF:Math.max(...rows.map(a=>a[1])),minimum_B:Math.min(...rows.map(a=>a[2])),maximum_J:Math.max(...rows.map(a=>a[3])),minimum_J:fin.minimum_J,barrier,rotation,comparison:comp,
   physical_slope_ranges:[slopeRange(j[0][1],w.inner[1],g),slopeRange(j[N][1],w.outer.radial,g)],collocation:w.collocation};
}
module.exports={verify,ids,slopeRange};
if(require.main===module){
 const [action,base,geometry,control,sig,witness,out,edgePath]=process.argv.slice(2);
 const read=(p,id)=>{const v=fs.readFileSync(p);if(id&&hash(v)!==id)throw Error("Wrong physical input "+p);return JSON.parse(v);};
 const raw=read(base,ids.raw),geo=read(geometry,ids.geo),c=read(control,ids.ctrl),s=read(sig,ids.signed);
 if(action==="generate"){
   const edge=edgePath?read(edgePath):undefined,old=common.generate(raw,geo,c,s,1,edge,ids),w=eq.refine(old,raw,geo,96,18,256);
   fs.writeFileSync(witness,JSON.stringify(w)+"\n");
 }else if(action==="verify"){fs.writeFileSync(out,JSON.stringify(verify(read(witness),raw,geo))+"\n");}
 else throw Error("Expected generate or verify");
}
