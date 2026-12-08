'use strict';
const P=2*Math.PI/3,K=require('./c3_physical_marked_moments'),Clock=require('./c3_integral_clock'),Ring=require('./c3_bending_latitudes'),Norm=require('./c3_protected_perimeter');
function run(a,w,words,arc=160){
 const b=a.b,ms=K.modes(b),end=words.at(-1),phases=[0,.25,.5,.75,1],caps=Array.from({length:2},()=>Array(6).fill(0));let maxAxisAngle=0,maxAxisMotion=0,maxClockResidual=0;
 for(const [si,s] of [0,b.L,b.mark].entries())for(const t of phases){
  const h=Math.PI*t/3,c=Clock.clock(a.body.geom,s,arc),v=Ring.ringGeom({b,g:a.body.geom},s,w.x.map(x=>x*(1-Math.cos(Math.PI*t))/8),w.ms),f=Norm.normalize(v,s,c,arc,true),g=Clock.clock(f.at,s,arc);
  for(let j=0;j<(si===2?6:30);j++){
   const p=si===2?j*Math.PI/3:j*2*Math.PI/30,up=g.lift(p,h,0,0,c),q=up.p,Y=[6,9,12,17,20,23].map(i=>f.at(s,q).slice(i,i+3));maxClockResidual=Math.max(maxClockResidual,up.error);
   if(si===2&&t!==1)continue;
   const Z=Y.map(()=>[0,0,0]);for(let i=0;i<ms.length;i++){const u=K.variation(Y,s,q,ms[i]);if(u)for(let k=0;k<6;k++)for(let j=0;j<3;j++)Z[k][j]+=end[i]*u[k][j];}
   if(si===2){maxAxisAngle=Math.max(maxAxisAngle,Math.abs(Math.atan2(Math.sin(q-p-h),Math.cos(q-p-h))));maxAxisMotion=Math.max(maxAxisMotion,Math.hypot(...Z[0]));}
   else for(let k=0;k<6;k++)caps[si][k]=Math.max(caps[si][k],Math.hypot(...Z[k]));
  }
 }
 return {phases,samplesPerCap:30,endpointMaterialMarks:6,maxClockResidual,capSixJetChanges:caps,maxAxisAngle,maxAxisMotion};
}
module.exports={run};