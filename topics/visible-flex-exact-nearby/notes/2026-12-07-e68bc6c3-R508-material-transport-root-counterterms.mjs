/* Directed prices of the two singular counterterms for the material mean.
 * The previously certified physical q0 and w intervals are inputs.
 */
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {I,U,Z,fd,cd,add,sub,mul,div,sq,neg,sqrt,scale,abs,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {packBalancedJets} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';

const a=I(.43),den=sub(U,sq(a)),A=div(add(U,sq(a)),den),B=div(scale(a,2),den);
const rW=I('.56890833'),Fmax=I('.000000001884827860148824');
function complexMultiply(x,y){
 return [sub(mul(x[0],y[0]),mul(x[1],y[1])),add(mul(x[0],y[1]),mul(x[1],y[0]))];
}
function rootGrid(N){
 if(N<4||N&(N-1))throw Error('dyadic angular grid required');
 let c=Z,s=U;
 for(let n=4;n<N;n*=2){const old=c;c=sqrt(scale(add(U,old),1,2));s=sqrt(scale(sub(U,old),1,2));}
 const quarter=[];let z=[U,Z];
 for(let j=0;j<N/4;j++){quarter.push(z);z=complexMultiply(z,[c,s]);}
 return Array.from({length:N},(_,j)=>{const [x,y]=quarter[j%(N/4)];
  return [[x,y],[neg(y),x],[neg(x),neg(y)],[y,neg(x)]][Math.floor(4*j/N)];});
}
function norm(row,weight){
 let n=Z;
 for(let j=0;j<row.length;j++)n=add(n,mul([0n,abs(row[j])],weight[j]));
 return n;
}
function exactScale(x,n,d=1){
 const a=BigInt(n),b=BigInt(d);return a>=0n?[fd(x[0]*a,b),cd(x[1]*a,b)]:[fd(x[1]*a,b),cd(x[0]*a,b)];
}
function rootFields(packet,tau,side){
 const {e,times,jets,start,end}=packet,dir=side?-1:1,z=side?end:start;
 if(side?tau[0]<I(6)[1]:tau[1]>I(5.05)[0])throw Error('root inside the balancing bubble');
 const v=Array.from({length:e},(_,j)=>I(z[j])),p=Array.from({length:e},(_,j)=>I(z[e+j])),q=Array(e);
 for(let i=side?times.length-1:0;i+dir>=0&&i+dir<times.length;i+=dir){
  const l=I(times[i]),r=I(times[i+dir]),h=sub(r,l),h2=sq(h);
  const terminal=dir===1?r[0]>tau[1]:r[1]<tau[0],step=terminal?sub(tau,l):h,
   x=terminal?div(step,h):U,step2=sq(step);
  if(terminal&&(x[0]<0n||x[1]>U[1]))throw Error('root crosses an acceleration knot');
  for(let j=0;j<e;j++){
   const k=3*(i*e+j),kk=k+3*dir*e,A=I(jets[k]),B=I(jets[kk]),D=mul(h,I(jets[k+1])),E=mul(h,I(jets[kk+1])),
    F=mul(h2,I(jets[k+2])),G=mul(h2,I(jets[kk+2]));
   let Q,P;
   if(!terminal){
    Q=add(add(exactScale(add(A,B),1,2),exactScale(sub(D,E),1,10)),exactScale(add(F,G),1,120));
    P=add(add(exactScale(add(exactScale(A,5),exactScale(B,2)),1,14),exactScale(sub(exactScale(D,13),exactScale(E,8)),1,210)),
          exactScale(add(exactScale(F,4),exactScale(G,3)),1,840));
   }else{
    const u=sub(sub(sub(B,A),D),exactScale(F,1,2)),v=sub(sub(E,D),F),w=sub(G,F),
     c=[A,D,exactScale(F,1,2),add(sub(exactScale(u,10),exactScale(v,4)),exactScale(w,1,2)),
      sub(add(exactScale(u,-15),exactScale(v,7)),w),add(sub(exactScale(u,6),exactScale(v,3)),exactScale(w,1,2))];
    Q=Z;P=Z;let value=Z;
    for(let t=5;t>=0;t--){Q=add(exactScale(c[t],1,t+1),mul(x,Q));P=add(exactScale(c[t],1,(t+1)*(t+2)),mul(x,P));value=add(c[t],mul(x,value));}
    q[j]=value;
   }
   v[j]=add(v[j],add(mul(step,p[j]),mul(step2,P)));p[j]=add(p[j],mul(step,Q));
  }
  if(terminal)return {v,p,q};
 }
 throw Error('root not found on exact radial clock');
}
function circle(field,side,root,old,N){
 const {v,p,q}=field;
 const w=[I(old.physicalW[0])[0],I(old.physicalW[1])[1]],wi=div(U,sq(w)),u=root.uIntervalQ160.map(BigInt),q0=old.q0Integer.map(BigInt);
 const weights=v.map((_,j)=>exp(scale(I('.035'),j)));
 const pi=norm(p,weights),qi=norm(q,weights);
 const yBound=exp(I('.035')),wm=norm(p,p.map(()=>U));
 const lowerJ=sub(A,mul(B,scale(add(yBound,div(U,yBound)),1,2)));
 if(lowerJ[0]<=0n)throw Error('Mobius inverse Jacobian pole');
 const maxStrip=div(add(U,mul(wi,add(qi,mul([0n,abs(u)],pi)))),mul(lowerJ,sqrt(rW)));
 const cut=exp(scale(I('.035'),-N)),alias=div(scale(mul(maxStrip,cut),2),sub(U,cut));
 const Ffee=div(mul(wm,Fmax),mul(rW,sqrt(rW)));
 let moment=Z;
 for(const z of rootGrid(N)){
  let zk=[U,Z],V=Z,P=Z,Q=Z,vy=Z;
  for(let j=0;j<v.length;j++){
   V=add(V,mul(v[j],zk[0]));P=add(P,mul(p[j],zk[0]));Q=add(Q,mul(q[j],zk[0]));
   vy=sub(vy,scale(mul(v[j],zk[1]),j));
   zk=complexMultiply(zk,z);
  }
  const jac=add(A,mul(B,z[0])),va=scale(mul(jac,vy),3);
  const W=sub(scale(V,2),mul(wi,add(sq(P),sq(va))));
  const Bss=sub(mul(wi,sub(Q,mul(u,P))),U);
  moment=add(moment,div(Bss,mul(jac,sqrt(W))));
 }
 moment=add(scale(moment,1,N),[-alias[1],alias[1]]);
 const kr=root.kTaylor1Through6Q160.slice(0,2).map(row=>row.map(BigInt)),epsilon=side?-1:1,
  kappa=scale(kr[0],-epsilon),kappa1=neg(kr[1]),d0=div(q0,scale(sqrt(kappa),32));
 const q1minus=neg(add(mul(mul(u,w),moment),scale(mul(u,q0),4))),Fcost=scale(mul(w,Ffee),9),
  rootHead=add(q1minus,[-Fcost[1],Fcost[1]]),
  d1=div(add(scale(rootHead,epsilon),scale(div(mul(q0,kappa1),kappa),3,2)),scale(sqrt(kappa),32));
 return {side:side?'north':'south',N,strip:'.035',momentBss:toFloat(moment),gridAlias:toFloat(alias)[1],pFContributionUpper:toFloat(Fcost)[1],qTauPlusFourQg:toFloat(rootHead),d0:toFloat(d0),d1:toFloat(d1),d0Q160:d0.map(String),d1Q160:d1.map(String)};
}
export function rootCounterterms(cache,roots,price,N=1024,packet=null){
 const id=cache.stateSha256,clock=cache.timesSha256;
 if(id!==price.identity.stateSha256||clock!==price.identity.timesSha256||id!==roots.stateSha256||
    cache.current.lambda_metric!==roots.lambdaMetric||cache.current.gamma!==roots.eta)throw Error('mismatched reference');
 packet??=packBalancedJets(cache.makeRuntime());
 if(packet.e!==97||packet.eta!==roots.eta||packet.lambdaMetric!==roots.lambdaMetric||packet.times.length!==cache.currentTimes.length||packet.times.some((x,i)=>x!==cache.currentTimes[i]))throw Error('different acceleration packet');
 const out=roots.roots.map((root,side)=>{
  const tau=[BigInt(root.lowerQ160),BigInt(root.upperQ160)];
  const field=rootFields(packet,tau,side);
  return circle(field,side,root,price.result.bounds[side],N);
 });
 return {state:id,clock,arithmetic:'Q160',N,result:out};
}
if(process.argv[2]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const json=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
 const cache=readVerifiedPhysicalCache(process.argv[2],json('./2026-12-06-e68bc6c3-R487-final-physical-cache-artifact.json').fileSha256);
 const report=rootCounterterms(cache,json('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),json('./2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json'));
 console.log(JSON.stringify(report,null,2));
}
