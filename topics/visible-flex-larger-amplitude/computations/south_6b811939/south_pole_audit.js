'use strict';
/** Frozen whole radial metric, prescribed higher polar-cap modes, and a free first exterior mode
 * selected by d=Sxx/2−Syy/2 at the pole. Every order solves its own scalar equation.
 * Usage: node south_pole_audit.js north.json controls.json n  (or m).
 * controls.json is the independently produced vector of positive Bernstein interior weights.
 */
const {makeSpin}=require('../reverse_6b811939/r389_inner_m_disk');
const {capMetric,fit,liftSpin}=require('./south_two_peak');
const {denseCartesian}=require('./south_cap_dense');
const {poleD,solvePole}=require('./south_pole_port');
function run(w,weights,chart,levels=[[7,17,128,160],[9,20,256,210],[11,23,256,240],[13,26,256,280]],emit=console.log){
 const metric=capMetric(w.R,w.p,w.K,{weights}),m=weights.length,sum=weights.reduce((a,b)=>a+b,0),betaR=w.K*w.R*w.R/2,norm=(m+1)*(1-w.p)-betaR,b0=weights[0]*norm/sum,b1=weights[1]*norm/sum;
 const lam=metric(0)[0],K=metric(0)[3],H=Math.sqrt(K),dK=K*(m*(b1-b0)/b0+b0);
 let last;
 for(let [J,N,Q,R] of levels){
  let disk=makeSpin(metric,J,N,chart),data=Array.from({length:J},(_,i)=>(chart==='n'?w.n[i+1]:w.m[i])||0),c;
  if(!last){let sol=solvePole(w,metric,J,N,chart,makeSpin,fit);data[0]=sol.rows.at(-1).first;c=sol.cap;}
  else{data[0]=last.input[0];c=fit(disk,data,liftSpin(metric,makeSpin,last.c,last.J,last.N,J,N));}
  for(let it=0;it<9;it++){let d=poleD(c);if(Math.abs(d)<5e-13)break;let z=data.slice(),h=.00003;z[0]+=h;let slope=(poleD(disk.fit(z,c.y))-d)/h;data[0]-=d/slope;c=disk.fit(data,c.y);}
  if(Math.abs(poleD(c))>=5e-13)throw Error('unresolved polar isotropy row');
  let ix=k=>(J+k/2)*N,dr=0;for(let i=1;i<N;i++)dr+=(i%2?-1:1)*(i===N-1?1:2)*(c.y[ix(-2)+i]-c.y[ix(-2)])/(-disk.t[i]);
  emit({J,N,input:data,output:c.boundary(),poleD:poleD(c),lambda0:lam,poleK:K,H0:H,physicalQuadratic:{hRadial:dK/(2*H*lam**2),spinRadial:dr/lam**2,spinHolomorphic:c.y[ix(0)]/lam**2,spinAntiholomorphic:c.y[ix(-4)]/lam**2},dense:denseCartesian(c,Q,R)});
  last={J,N,c,input:data};
 }
 return last;
}
if(require.main===module){let fs=require('node:fs'),read=k=>JSON.parse(fs.readFileSync(k,'utf8'));
 run(read(process.argv[2]),read(process.argv[3]),process.argv[4]||'n',undefined,x=>console.log(JSON.stringify(x)));}
module.exports={run};
