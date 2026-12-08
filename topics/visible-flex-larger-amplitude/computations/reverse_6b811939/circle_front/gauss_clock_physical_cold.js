'use strict';
const {run} = require('./turn_prefix');
const {supportTrace} = require('./polar_full_support');
const cap = require('./gauss_cap_trial');
const {make} = require('./gauss_convex_seed');

function hardPoints(pre, emit) {
  let radius=0, support=Infinity, weighted=Infinity, curvature=0;
  const weights=[.73291,1.86392,.40317];
  for (const {g,field} of pre.samples) {
    const {V,m,n}=field;
    for(let j=0;j<n.length;j++){
      const i=12*j, X=Array.from(V.slice(i,i+3)), N=Array.from(V.slice(i+9,i+12),v=>-v);
      const D=N.map(v=>v*v), Z=N.map((v,k)=>v*X[k]);
      radius=Math.max(radius,Math.hypot(...X)); support=Math.min(support,Z.reduce((a,b)=>a+b,0));
      const sum=(z)=>z.reduce((a,b,k)=>a+weights[k]*b,0);
      weighted=Math.min(weighted,sum(Z)/sum(D)); if(emit)emit(D,Z);
      const l=(g.K+m[j]**2)/n[j];
      curvature=Math.max(curvature,Math.abs((l+n[j])/2)+Math.hypot((l-n[j])/2,m[j]));
    }
  }
  return {stations:pre.samples.length,points:pre.samples.length*pre.field.n.length,
    twiceRadius:2*radius,minH:support,priorWeighted:weighted,prescribedIICurvature:curvature};
}

function commonWeights(rows,tau) {
  function feasible(m) {
    let polygon=[[.015,.015],[2.97,.015],[.015,2.97]];
    for(const [D,Z] of rows) {
      const v=Z.map((x,i)=>x-tau*D[i]);
      const value=x=>(v[0]-v[2])*x[0]+(v[1]-v[2])*x[1]+3*v[2]-m;
      const out=[];
      for(let i=0;i<polygon.length;i++){
        const a=polygon[i],b=polygon[(i+1)%polygon.length],p=value(a),q=value(b);
        if(p>=0)out.push(a);
        if((p>=0)!==(q>=0))out.push(a.map((x,j)=>x+p/(p-q)*(b[j]-x)));
      }
      polygon=out;if(!polygon.length)break;
    }
    return polygon;
  }
  let lo=-2,hi=2;for(let i=0;i<29;i++){const m=(lo+hi)/2;if(feasible(m).length)lo=m;else hi=m;}
  const P=feasible(lo),P0=[0,0];
  for(const p of P){P0[0]+=p[0]/P.length;P0[1]+=p[1]/P.length;}
  const a=[...P0,3-P0[0]-P0[1]];let support=Infinity;
  for(const [D,Z] of rows){const sum=v=>v.reduce((s,x,k)=>s+a[k]*x,0);support=Math.min(support,sum(Z)/sum(D));}
  return {tau,weights:a,minMargin:lo,leastWeightedSupport:support};
}
const options={roll:.31,heat:.00017,keep:512,derivativeLayer:.1,pole:1.3,radius:.55,ax:.70,ay:2.0618308555334806,polarRadius:.4,
  polarLift:.015,polarSmooth:.002,strip:.85,layer:.0007,core:.12,length:1.6213128490316087};
function meter(pre,options,NR=120,NQ=160,offset=.23){
 const ring=make(pre,supportTrace,options),rows=[], emit=(D,Z)=>rows.push([D,Z]);
 const report=cap.audit(ring,options,NR,NQ,offset),wp=cap.weighted(ring,options,NR,NQ,offset,emit);
 const hard=hardPoints(pre,emit),axes=cap.profiles(ring,options,256,16);
 return {options,orders:[NR,NQ,offset],hardRimGram:pre.G,cap:report,
   capOffsets:wp,shoulder:hard,commonWeights:commonWeights(rows,.28),mirrorLengths:axes.map(z=>z.length),
   KbyPhysicalLength:axes[0].levels.map((v,i)=>[v[0],v[2],axes[1].levels[i][2]])};
}
module.exports={hardPoints,commonWeights,options,meter};
if(require.main===module){const nums=process.argv.slice(2).map(Number);
 const [Q=1024,steps=1040,NR=120,NQ=160,shift=.23,ay=options.ay]=nums;
 const {pre}=run(Q,steps,undefined,3200);
 console.log(JSON.stringify(meter(pre,{...options,ay},NR,NQ,shift)));
}
