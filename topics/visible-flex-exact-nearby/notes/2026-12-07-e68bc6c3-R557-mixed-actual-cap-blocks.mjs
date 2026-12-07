import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {formPrice,radialPrice} from './2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs';
import {currentRadialParameters} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {currentConformalModel,currentConformalPrice} from './2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs';
const pw=(x,n,d=1)=>exp(scale(log(x),n,d)),up=x=>[x[1],x[1]],lo=x=>[x[0],x[0]];
const mn=(x,y)=>x[1]<=y[1]?up(x):up(y),mx=(x,y)=>x[1]>=y[1]?up(x):up(y),q128=s=>{const q=BigInt(s)<<32n;return[q,q];};
const norm128=z=>q128((BigInt(z[1])>-BigInt(z[0])?BigInt(z[1]):-BigInt(z[0])).toString());
const unq=q=>q.map(BigInt);
function lowDerivative(orders,coeffs,all,K,v){
 const c=scale(v,2,9);let ans=mul(add(sq(I(orders[0])),c),all),best=null;
 for(let i=0;i<orders.length&&orders[i]<K;i++){
  best=best===null?coeffs[i]:mn(best,coeffs[i]);
  const hi=I(Math.min(orders[i+1]??K,K));
  ans=mx(ans,mul(add(sq(hi),c),mn(all,mul(best,pw(hi,-2,3)))));
 }
 return ans;
}
export function mixedCurrentCaps(whole,turns,{H=2**50,Ls=[2**18,2**19,2**20,2**21,2**22,2**24]}={}){
 const Js=[...Ls,H],principal={baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},
  forms=formPrice(whole,principal,Js),radial=radialPrice(Js,currentRadialParameters,widerRadialTail),rows=[];
 const alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)),gammaTail=div(scale(U,5,324),sq(alpha)),two13=pw(I(2),1,3);
 for(let side=0;side<2;side++){
  const c=currentRadialParameters[side],v=I(c.v),m=I(c.m),M=I(c.M),B=I(c.B),C=I(side?'4010.974':'7224.063'),
   L13=I(c.L),a=div(scale(B,5,6),pw(m,2,3)),l1=pw(M,4,3),
   Qe=div(pw(div(I(c.qmax),I(3)),2,3),I(c.d)),beta2=pw(add(U,scale(v,1,9)),1,3),
   dat=whole.rows.filter(r=>r.side===side),orders=dat.map(r=>r.N),r=principal.sides[side].rootDerivativesPhiQ128,
   M0=norm128(r.difference[0]),M1=scale(norm128(r.difference[1]),1,3),A0=norm128(r.a[0]),D0=norm128(r.d[0]),
   deltaCoeffs=dat.map(r=>div(scale(q128((BigInt(r.retained.limitingAiryCoefficient)-BigInt(r.retained.exactScalarMomentCoefficient)).toString()),2),M0)),
   LM=mul(pw(M0,2,3),pw(sqrt(add(scale(sq(M0),2),sq(M1))),1,3)),
   Ua=add(add(scale(A0,4,5),scale(D0,7,10)),scale(M0,3,10)),
   L0=pw(M,1,3),L1=pw(M,4,3),
   Av=div(scale(B,5,2),mul(sqrt(v),pw(m,2,3))),H1v=sqrt(add(add(sq(L0),sq(L1)),sq(Av))),
   potentialCoefficient=mul(scale(v,7,27),mul(pw(L0,2,3),pw(H1v,4,3))),
   H11=sqrt(add(add(sq(L0),sq(L1)),sq(a))),
   gammaCoefficient=add(scale(mul(pw(L0,2,3),pw(H11,4,3)),1,4),gammaTail);
  const models=[];for(let d=1;d<=60;d++){const model=currentConformalModel([c.m,c.M,c.B,side?'4010.974':'7224.063'],(d/2000).toFixed(4));if(model)models.push(model);}
  for(const L of Ls){
   const j=I(H),l=I(L),fJ=mul(pw(j,-1,6),L13),fL=mul(pw(l,-1,6),L13),prodF=mul(fJ,fL),
    ell=(J,R,D)=>mul(pw(J,-5,6),add(mul(a,R),mul(l1,D)));
   let bestMoment=null,bestAngular=null,bestConformal=null;
   for(const K of orders.filter(n=>n>=65536)){
    const k=I(K),ix=orders.indexOf(K),tail=deltaCoeffs.slice(0,ix+1).reduce(mn),
     hiFactor=mul(beta2,pw(add(U,div(add(U,scale(v,1,9)),sq(k))),1,3)),
     d=sqrt(lowDerivative(orders,deltaCoeffs,I('.3'),K,v)),r0=sqrt(I('.3')),
     awJ=ell(j,r0,d),awL=ell(l,r0,d),
     bmJ=mul(pw(j,-5,6),add(mul(mul(a,M0),r0),mul(l1,add(mul(M1,r0),mul(M0,d))))),
     bmL=mul(pw(l,-5,6),add(mul(mul(a,M0),r0),mul(l1,add(mul(M1,r0),mul(M0,d))))),
     finite=scale(add(mul(awJ,bmL),mul(bmJ,awL)),1,2),
     high=mul(prodF,mul(mul(hiFactor,tail),LM)),total=mul(Qe,add(finite,high));
    if(!bestMoment||total[1]<bestMoment.total[1])bestMoment={K,total};
   }
   for(let p=13;p<=30;p++){
    const K=2**p,k=I(K),small=pw(add(U,div(add(U,scale(v,1,9)),scale(sq(k),4))),1,3),
     ellJ=ell(j,U,sqrt(add(sq(k),scale(v,2,9)))),ellL=ell(l,U,sqrt(add(sq(k),scale(v,2,9)))),
     X=div(mul(mul(sqrt(mul(beta2,small)),I('3.41')),mul(two13,pw(k,-2,3))),sqrt(sub(U,pw(I(2),-4,3)))),
     high=mul(mul(mul(beta2,small),I('15.345')),pw(k,-1,3)),
     total=mul(Qe,add(add(mul(Ua,mul(ellJ,ellL)),mul(X,add(mul(ellJ,fL),mul(fJ,ellL)))),mul(high,prodF)));
    if(!bestAngular||total[1]<bestAngular.total[1])bestAngular={K,total};
   }
   const geometricCut=lo(sqrt(mul(j,l)));
   for(const model of models){
    const total=currentConformalPrice(model,geometricCut);
    if(!bestConformal||total[1]<bestConformal.total[1])bestConformal={delta:model.delta,total};
   }
   const get=(arr,J)=>arr.find(x=>x.side===c.side&&x.J===J),
    pos=sqrt(mul(unq(get(forms.rows,H).positiveForm.total.Q160),unq(get(forms.rows,L).positiveForm.total.Q160))),
    rad=sqrt(mul(unq(get(radial.rows,H).priceQ160),unq(get(radial.rows,L).priceQ160))),
    potentials=div(potentialCoefficient,geometricCut),gammas=div(gammaCoefficient,geometricCut),
    total=[pos,rad,bestMoment.total,bestAngular.total,bestConformal.total,potentials,gammas].reduce(add,Z);
   rows.push({side:c.side,H,L,positiveUpper:toFloat(pos)[1],radialUpper:toFloat(rad)[1],momentUpper:toFloat(bestMoment.total)[1],
    angularKernelUpper:toFloat(bestAngular.total)[1],conformalUpper:toFloat(bestConformal.total)[1],potentialUpper:toFloat(potentials)[1],
    gammaUpper:toFloat(gammas)[1],momentK:bestMoment.K,angularK:bestAngular.K,conformalDelta:bestConformal.delta,
    completeQ160:total.map(String),completeUpper:toFloat(total)[1]});
  }
 }
 return {status:'Both directions of the complete same-P3 raw and designed cap blocks at unequal actual Fourier cuts',state:whole.state,rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8'));
 console.log(JSON.stringify(mixedCurrentCaps(read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'))));
}
