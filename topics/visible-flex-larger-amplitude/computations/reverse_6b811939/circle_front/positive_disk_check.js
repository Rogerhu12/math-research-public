'use strict';
// A known non-round positive disk supplies independent XYZ Dirichlet and Neumann traces.
const {run:world,scalar}=require('../threefold_receiver_north');
const {solve}=require('./positive_polar_dirichlet');
function check(M=240,J=6,Q=64){
 const C=-.6373874328779764,b0=.18700464488031748,S=.8,oz=1.8;
 if(128%Q)throw Error('choose a divisor of the reference 128-angle grid');
 const reference=world({C,b0,S,steps:256,Q:128,meshRings:1,cloud:true});
 const wb=reference.rim.map(f=>(f[0]**2+f[1]**2+(oz-f[2])**2)/2);
 const wt=reference.rim.map(f=>-(f[0]*f[3]+f[1]*f[4]+(f[2]-oz)*f[5]));
 const raw=scalar({C,b0,S,radial:8192});
 function metric(t){
   const j=Math.max(0,Math.min(8191,Math.floor((S-t)/raw.ds))),a=raw.rows[j],b=raw.rows[j+1],h=(S-t)/raw.ds-j;
   return {r:a.r*(1-h)+b.r*h,rp:-(a.p*(1-h)+b.p*h),A:1,logAp:0,K:a.K*(1-h)+b.K*h};
 }
 const a=solve(metric,0,S,wb,M,J,Q,[1],3),slope=a.slopes[0];
 return {M,J,Q,receiverGram:reference.actualGram,rangeW:Math.max(...wb)-Math.min(...wb),
   neumannGap:Math.max(...slope.map((v,i)=>Math.abs(v-wt[i*128/Q]))),history:a.hist};
}
module.exports={check};
if(require.main===module)console.log(JSON.stringify(check(...process.argv.slice(2).map(Number))));
