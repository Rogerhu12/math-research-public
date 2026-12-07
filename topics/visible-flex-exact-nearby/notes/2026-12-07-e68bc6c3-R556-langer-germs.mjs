import {I,Z,U,ONE,add,sub,neg,mul,div,sq,sqrt,exp,log,scale,hull,jets,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
function powerJet(a,p,n=3){
 const J=jets(n),d=J.div(J.derivative(a),a),l=J.c(log(a[0]));
 for(let j=1;j<=n;j++)l[j]=scale(d[j-1],1,j);
 return J.exp(J.scale(l,p));
}
function sqrtJet(a){
 const out=[sqrt(a[0])];
 for(let n=1;n<a.length;n++){let t=Z;for(let j=1;j<n;j++)t=add(t,mul(out[j],out[n-j]));out.push(div(sub(a[n],t),scale(out[0],2)));}
 return out;
}
export function nonlinearLangerGerms(data,original,current,{distance=['.0005','.0005'],cells=256}={}){
 const eta=[original.eta-1.336e-10,original.eta+1.336e-10];
 if(sub(I(original.eta),I(eta[0]))[0]<I('1.335e-10')[1]||sub(I(eta[1]),I(original.eta))[0]<I('1.335e-10')[1])throw Error('amplitude margin');
 const models=eta.map(e=>directedR487Metric(data,{eta:e,lambda:original.lambdaMetric,order:6})),out=[];
 const m={southJoin:models[0].southJoin,evaluate(center,h,domain){
    const [a,b]=models.map(model=>model.evaluate(center,h,domain));
    if(a.kError[1]||b.kError[1]||a.uError[1]||b.uError[1])throw Error('a complete analytic Taylor jet is required');
    return {k:a.k.map((r,i)=>hull(r,b.k[i])),kError:Z};
 }};
 for(let side=0;side<2;side++){
  const dist=Array.isArray(distance)?distance[side]:distance,a=I(dist),r=[BigInt(current.roots[side].intervalQ160[0])-m.southJoin[1],BigInt(current.roots[side].intervalQ160[1])-m.southJoin[0]],root=m.evaluate(r,U,r);
  if(root.kError[1])throw Error('nonanalytic turning germ');
  const sign=(j,v)=>side||!(j%2)?v:neg(v),ranges=Array(4).fill(null);
  for(let i=0;i<cells;i++){
   const l=scale(a,i,cells),h=scale(a,i+1,cells),t=side?[r[0]+l[0],r[1]+h[1]]:[r[0]-h[1],r[1]-l[0]],e=m.evaluate(t,U,t);
   if(e.kError[1])throw Error('nonanalytic collar in Langer enclosure');
   for(let j=0;j<4;j++){const q=sign(j+1,e.k[j+1]);ranges[j]=ranges[j]?hull(ranges[j],q):q;}
  }
  if(ranges[0][0]<=0n)throw Error('lost positive inward slope');
  // k(t)=t*kappa(t), kappa^(j)/j! is a positive unit-mass average
  // of the (j+1)-st normalized inward Taylor coefficient of k.
  const z=sqrtJet(ranges).map((v,j)=>scale(v,3,2*j+3));
  const A=powerJet(z,div(I(2),I(3))),t=[0n,a[1]],
   p=add(A[0],mul(t,A[1])),dp=add(scale(A[1],2),scale(mul(t,A[2]),2)),ddp=add(scale(A[2],6),scale(mul(t,A[3]),6));
  if(p[0]<=0n)throw Error('Langer coordinate is not monotone');
  const p2=sq(p),v=sub(div(scale(ddp,1,2),mul(p2,p)),div(scale(sq(dp),3,4),sq(p2))),positiveDp=[0n,dp[1]>0n?dp[1]:0n],
   farNegative=div(positiveDp,scale(p2,2)),xA=mul(a,A[0]),k1=sign(1,root.k[1]),k2=sign(2,root.k[2]),k3=sign(3,root.k[3]),
   first=exp(scale(log(k1),1,3)),shift=div(k2,scale(k1,5)),
   v0=div(sub(div(scale(k3,3),scale(k1,7)),div(scale(sq(k2),9),scale(sq(k1),35))),sq(first));
  out.push({side,distance:dist,cells,scaleBits:160,rootKappa:[k1,k2,k3].map(q=>q.map(String)),kappaJets:ranges.map(x=>x.map(String)),coordinateDerivative:p.map(String),coordinateSecond:dp.map(String),coordinateThird:ddp.map(String),xAtFar:xA.map(String),potential:v.map(String),farNegativeRobin:farNegative.map(String),rootScale:first.map(String),rootShift:shift.map(String),rootPotential:v0.map(String),
   display:{kprime:toFloat(ranges[0]),p:toFloat(p),dp:toFloat(dp),ddp:toFloat(ddp),xAtFar:toFloat(xA),potential:toFloat(v),farNegativeRobin:toFloat(farNegative),rootScale:toFloat(first),rootShift:toFloat(shift),rootPotential:toFloat(v0)}});
 }
 return {status:'Actual R556 whole amplitude interval and moving-root Langer bounds for the fixed projected nonlinear physical lock',baseState:original.stateSha256,etaRadius:'1.335e-10',rows:out};
}

import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url)));
 console.log(JSON.stringify(nonlinearLangerGerms(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json')),null,2));
}
