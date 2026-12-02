"use strict";
const {SCALE,q,Q,fl,dec,hi,metricRange,derivativeRows}=require("./joint_positive_annulus_guard.cjs");
const {hex}=require("./raw100_inward_height.cjs");
const {hash,words}=require("./joint_positive_height.cjs");
const zero=q(0),one=q(1),number=w=>Number(w)/Number(SCALE);
function jLower(jets,rat,raw,geo){
 const R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(s=>fl(hex(s)));
 const eps=dec(".000000000000001"),floor=dec(".00000000000000000000000000000000000000000001");
 const enclose=x=>{const a=fl(x),e=a.abs().mul(eps).add(floor);return a.add(Q.box(-e.h,e.h));};
 return rat.slice(0,-1).map((left,i)=>{
  const l=q(...left),h=q(...rat[i+1]),span=h.sub(l),mid=number(l.l+h.h)/2;
  const p=metricRange(Q.box(l.l,h.h),R,W,co,mid)[2].abs();
  const P=derivativeRows(jets[i],jets[i+1],span);
  let al=enclose(P[1][0][0]),tt=zero;
  for(let k=0;k<6;k++)for(let j=0;j<P[1][k].length;j++){
    if(k||j)al=al.sub(enclose(P[1][k][j]).abs());
    tt=tt.add(enclose(P[3][k][j]).abs());
  }
  const lower=al.sub(p.mul(tt).div(l.pow(2)));
  if(lower.l<=0n)throw Error("Nonpositive J on cell "+i);
  return lower.l;
 });
}
function forward(rows,rat,y0){
 let y=dec(y0),area=zero,minimum=q(1),strict=dec(".0000001");
 const scale=10n**12n,trace=[];
 for(let i=0;i<rows.length;i++){
   const l=q(...rat[i]),h=q(...rat[i+1]),width=h.sub(l),F=fl(rows[i][1]),B=fl(rows[i][2]);
   let d=zero,word=0n,margin=zero,good=false;
   for(let k=0;k<100;k++){
     const den=B.sub(y.add(d.mul(width)).div(l));
     if(den.l<=0n)throw Error("Forward cone "+i);
     margin=d.mul(den).sub(F);if(margin.l>=strict.h){good=true;break;}
     const need=hi(F.add(strict).div(den).h*scale,SCALE);
     word=need+(need+999n)/1000n+1n;d=q(word,scale);
   }
   if(!good)throw Error("Unresolved forward slope "+i);
   const next=y.add(d.mul(width));area=area.add(y.add(next).mul(width).div(q(2)));y=next;
   if(margin.l<minimum.l)minimum=margin;
   trace.push([i,word.toString(),margin.l.toString()]);
 }
 return {initial:y0,final:[number(y.l),number(y.h)],area:[number(area.l),number(area.h)],minimum_margin:number(minimum.l),slopes:trace};
}
function physicalPorts(j,inner,outer){
 const bound=(a,b)=>{let s=zero;for(let k=0;k<Math.max(a.length,b.length);k++)s=s.add(fl(a[k]||0).sub(fl(b[k]||0)).abs());return number(s.h);};
 return [bound(j[0][1],inner[1]),bound(j.at(-1)[1],outer.radial)];
}
function estimate(w,raw,geo,rows){
 const jm=jLower(w.jets,w.radial,raw,geo),a=forward(rows,w.radial,"0"),b=forward(rows,w.radial,".000011");
 return {minimum_J:number(jm.reduce((x,y)=>x<y?x:y)),forward:[a,b],physical_slope_remainders:physicalPorts(w.jets,w.inner,w.outer)};
}
function verify(w,rawB,geoB,cert){
 const raw=JSON.parse(rawB),geo=JSON.parse(geoB),id=cert.arrays;
 if(hash(rawB)!==w.raw||hash(geoB)!==w.geometry||w.control!==cert.control||w.geometry!==cert.original_geometry||w.raw!==cert.raw)throw Error("Original boundary problem");
 if(w.raw!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||w.geometry!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||w.control!=="ecd18c35cfc2ca7716a2a1756e7f919221bac42041e9382547195ea28894d15d")throw Error("R243 identity");
 if(hash(words(w.jets.flat(2)))!=="04fd544ed92b1c2016991e381716fa369d67da5c5d00f62f12bf43f17bd8037b"||hash(words(w.inner.flat()))!=="63f19210a99f32b68c1790e4b840c56762c04d81629e058a6f6f5e3edb19b843"||hash(words([...w.outer.height,...w.outer.radial]))!=="9a056191c89e1046e28203eb60cd13b39966a81eaf213bac671a799761959178"||hash(JSON.stringify(w.radial)+"\n")!=="0d923d08dc744d784075b2c2d9978706c7b838bdafcf2480104b6a554cffa7e0"||hash(words(cert.continuous_cells.flat()))!=="c9353e73b3a54f01a1f6acda2e91d469db76e78e6580e0de330b42d9b17c59fd")throw Error("R243 signed barrier data");
 return estimate(w,raw,geo,cert.continuous_cells);
}
function general(rows,rat,y0,deltaWord){
 let y=dec(y0),area=q(0),minF=q(1),minB=q(1),strict=dec(deltaWord);const fac=10n**15n,steps=[];
 for(let i=0;i<rows.length;i++){
  const [,f,b,j]=rows[i],F=fl(f),B=fl(b),J=fl(j),l=q(...rat[i]),h=q(...rat[i+1]),width=h.sub(l),neg=q(0).sub(y).div(l);
  const adverse=neg.h>0n?J.mul(Q.box(0n,neg.h)):q(0);let d=q(0),u=0n,ok=false,bc,m;
  for(let k=0;k<100;k++){
   const end=y.add(d.mul(width)),ay=y.abs(),ae=end.abs();bc=B.sub(Q.box(0n,ay.h>ae.h?ay.h:ae.h).div(l));
   if(bc.l<=0n)throw Error("Lost elliptic coefficient "+i);
   m=d.mul(bc).sub(F).sub(adverse);
   if(m.l>=strict.h){ok=true;break;}
   const n=hi(F.add(strict).add(adverse).div(bc).h*fac,SCALE);u=n+(n+999n)/1000n+1n;d=q(u,fac);
  }
  if(!ok)throw Error('Cant bound cell '+i);const ny=y.add(d.mul(width));area=area.add(y.add(ny).mul(width).div(q(2)));y=ny;
  if(m.l<minF.l)minF=m;if(bc.l<minB.l)minB=bc;steps.push(u.toString());
 }const out=a=>[Number(a.l)/Number(SCALE),Number(a.h)/Number(SCALE)];
 return {initial:y0,slopes:steps,final:out(y),area:out(area),minimum_corrected_EF:out(minF),minimum_tangent:out(minB)};
}
function signedComparisons(w,raw,geo,rows,negativeStart,positiveStart=".00000005"){
 const {endTurns}=require("./joint_positive_annulus_guard.cjs");
 const turns=endTurns(w.jets,w.radial,raw,geo,hex,[[0,"0"],[0,"-"+positiveStart]]);
 if(BigInt(turns[0].scaled_lower)<=0n||BigInt(turns[1].scaled_upper)>=0n)throw Error("Both original inner signs required");
 const values=["0",positiveStart,negativeStart].map(y=>general(rows,w.radial,y,".0000000001"));
 const [f,g,b]=values,tol=1e-12;
 if(-b.area[1]<Math.max(f.area[1],g.area[1])+4*tol)throw Error("Slopes do not enclose both relative means");
 return {turns,forward:values,smoothed_area_tolerance:tol};
}
module.exports={verify,estimate,signedComparisons,general};
if(require.main===module){const fs=require("node:fs"),[w,r,g,c,o]=process.argv.slice(2),read=x=>JSON.parse(fs.readFileSync(x));const result=verify(read(w),fs.readFileSync(r),fs.readFileSync(g),read(c));fs.writeFileSync(o,JSON.stringify(result)+"\n");}
