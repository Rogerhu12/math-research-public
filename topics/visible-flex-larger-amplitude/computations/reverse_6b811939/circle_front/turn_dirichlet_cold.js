'use strict';
// Full cold fixed-design cap return. Every printed world/Neumann number is a
// finite numerical diagnostic; exact Dirichlet, full seam and reach remain owed.

const Front=require('./turn_prefix'),{create}=require('./turn_positive_metric');
const {solve}=require('./positive_polar_dirichlet'),{world}=require('./squared_radius_cap_world');
const {FFT}=require('../r389_receiver_core');const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function cap(front,pre,controls={},budget={},collect=null){
 const {Q=128,J=12,M=160,worldQ=128,sub=2}=budget, {field}=pre,V=field.V,S=field.n.length,r0=front.at(front.cut),{tip,metric,summary}=create(front,controls);
 if(S%Q||S%worldQ)throw Error('requested audit and modal grids must divide the actual physical rim grid');
 const originZ=controls.originZ||0;
 const point=(j,k)=>Array.from(V.slice(12*j+3*k,12*j+3*k+3));
 const data=Array.from({length:S},(_,j)=>{
  const X=point(j,0),U=point(j,1),T=point(j,2),N=point(j,3);X[2]-=originZ;
  return {X,U,T,N:N.map(x=>-x),w:dot(X,X)/2,u:dot(X,U),uq:r0.p*dot(X,T)+r0.r*field.m[j]*dot(X,N)};});
 const wb=data.map(z=>z.w),a=solve(metric,0,tip,wb,M,J,Q,budget.steps||[.2,.5,.8,1]);
 const last=a.slopes.at(-1),du=new FFT(Q).op(last,1),err=last.map((u,j)=>u-data[j*S/Q].u),eq=last.map((_,j)=>du[j]-data[j*S/Q].uq);
 const incr=arr=>Math.max(...arr.map(Math.abs)),avg=arr=>arr.reduce((s,v)=>s+v*v,0)/arr.length;
 const ret={budget,controls,cap:summary,hard:{Q:S,G:pre.G,r:r0.r,p:r0.p,K:r0.K},portion:a.portion,scalar:a.hist.at(-1),
   neumann:{uSup:incr(err),uqSup:incr(eq),h1RMS:Math.sqrt(avg(err)+avg(eq)),uAxes:[err[0],err[Q/4]]}};
 if(a.portion===1&&budget.world!==false){
  let actual2R=0;
  const z=world(metric,0,tip,wb,a.field,{Q:worldQ,sub,trueRim:Array.from({length:worldQ},(_,j)=>data[j*S/worldQ]),collect(row){
   for(const x of row.X)actual2R=Math.max(actual2R,2*Math.hypot(x[0],x[1],x[2]+originZ));if(collect)collect(row);
  }});delete z.edge;const poleRadius=2*Math.sqrt(2*(a.field[0][0]+require('./positive_polar_seed').response(metric,0,tip,wb,M,J,Q).G[0].w));
  z.maxTwiceRadiusAtMirrorCenter=Math.max(actual2R,Math.abs(poleRadius+2*originZ));ret.physical=z;}
 return {result:ret,field:a.field,capMetric:metric,tip,neumannResidual:err,neumannDerivativeResidual:eq};
}
function cold(budget={},controls={}){
 const {g,pre}=Front.run(budget.hardQ||1024,budget.hardSteps||1040,undefined,budget.integrals||3200);
 return cap(g,pre,controls,budget);
}
module.exports={cap,cold};
if(require.main===module)console.log(JSON.stringify(cold({M:+(process.argv[2]||160),J:+(process.argv[3]||12),Q:+(process.argv[4]||128),worldQ:128},{early:+(process.argv[5]||.52)}).result));