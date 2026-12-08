'use strict';
const K=require('./c3_canonical_marked_mother'),Start=require('./c3_joint_transport_case'),World=require('./c3_coherent_world_case'),Whole=require('./c3_whole_calibrated_movie'),Baseline=require('./c3_coherent_protected_case');
function actualJetCheck(F,L,eps){
 const off=[-2,-1,0,1,2],d=[1,-8,0,8,-1].map(x=>x/(12*eps)),dd=[-1,16,-30,16,-1].map(x=>x/(12*eps*eps)),rot=(v,p)=>[v[0]*Math.cos(p)-v[1]*Math.sin(p),v[0]*Math.sin(p)+v[1]*Math.cos(p),v[2]],err=Array(5).fill(0);
 for(const [s,p] of [[.0811,.311],[.1737,.714],[.459*L,.188],[.6581*L,.966],[L-.0813,.286]]){
  const z=off.map(i=>off.map(j=>rot(F.geom(s+i*eps,p+j*eps).slice(6,9),p+j*eps))),r=F.geom(s,p),truth=[9,12,17,20,23].map(k=>rot(r.slice(k,k+3),p)),calc=Array.from({length:5},()=>[0,0,0]);
  for(let i=0;i<5;i++)for(let k=0;k<3;k++){calc[0][k]+=d[i]*z[i][2][k];calc[1][k]+=d[i]*z[2][i][k];calc[2][k]+=dd[i]*z[i][2][k];calc[4][k]+=dd[i]*z[2][i][k];for(let j=0;j<5;j++)calc[3][k]+=d[i]*d[j]*z[i][j][k];}
  for(let k=0;k<5;k++)err[k]=Math.max(err[k],Math.hypot(...calc[k].map((v,i)=>v-truth[k][i])));
 }return {eps,max:err};
}
function run(a,emit=()=>{},steps=8){
 const o={N:44,Q:32,arc:80,sites:[.85,.89,.9,.905,.91].map(y=>a.b.L*y)},m=K.setup(a,o),z=m.ms.map(()=>0),before=K.evaluate(m,z,false),fit=K.design(m,z,steps,h=>emit({step:h})),physical=K.shape(m,fit.x);
 const sampled=World.cloud(a.b,physical,{Q:96,per:1,diamRows:116,arc:128}),fine=K.setup(a,{N:90,Q:52,arc:128,sites:o.sites}),check=K.evaluate(fine,fit.x,false);
 const A={...a,body:physical,actual:sampled},ts=Array.from({length:17},(_,i)=>i/16),nw=Baseline.word(a.b),b=Whole.sample(A,nw,[[0],[0]],{K:6,J:2,M:2,N:72,Q:36,arc:128,sites:o.sites,phases:ts});
 return {before:{peak:before.peak,rms:before.rms,logLengths:before.logLengths,dist:before.dist},fit:fit.final,accepted:fit.history.length,independent:{peak:check.peak,rms:check.rms,CD:check.CD0*sampled.D0/a.actual.D0,logLengths:check.logLengths,dist:check.dist},newBody:sampled,positionJetFD:[actualJetCheck(physical,a.b.L,.00013),actualJetCheck(physical,a.b.L,.000065)],registeredMovie:b.states};
}
module.exports={run,actualJetCheck};
if(require.main===module){const fs=require('fs'),p=require('path'),dir=process.argv[2];if(!dir)throw Error('provide the prepared six-stage directory');const get=n=>JSON.parse(fs.readFileSync(p.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=v=>console.log(JSON.stringify(v)),a=Start.initial(get,read,()=>{});emit(run(a,emit,8));}
