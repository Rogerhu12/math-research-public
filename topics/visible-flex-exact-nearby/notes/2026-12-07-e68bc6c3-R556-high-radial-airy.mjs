import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function lowerAiryS(x,terms=32){
 let term=x,S=x,dS=U,p=1;
 const x3=mul(sq(x),x);
 for(let n=1;n<=terms;n++){
  term=div(mul(term,x3),I(3*n*(3*n+1)));p=3*n+1;S=add(S,term);dS=add(dS,div(scale(term,p),x));
 }
 return {S:[S[0],S[0]],dS:[dS[0],dS[0]]};
}
export function uniformRadialTail(germ,rawLow){
 const rows=[];
 for(const q of germ.rows){
  const pos=q.side, v=q.display, V=I(Math.max(-v.potential[0],v.potential[1])), R=I(v.farNegativeRobin[1]),a=I(v.xAtFar[0]),p=I(v.rootScale[1]);
  const d=I(pos?'.939':'1.94'),slope=mul(I(rawLow[pos].airy[0]),I(v.rootScale[0])),c=I(v.rootShift[0]);
  // Check the entire interpolation range by its signed, not absolute, remainder.
  for(const b of rawLow[pos].bands.filter(b=>b.lambdaFrom>=128)){
    if(sub(add(mul(sub(slope,d),I(b.lambdaFrom)),c),I(b.minusAbsolute))[0]<=0n)throw Error('low-band impedance floor');
  }
  const byLambda=[];
  for(const base of [2048,4096,8192,16384,32768,65536]){
   const lambda=I(base),X=mul(lambda,a);
   if(X[0]<U[0])continue;
   const {S,dS}=lowerAiryS(X),reserve=sub(sub(U,div(scale(R,2),lambda)),div(V,sq(lambda)));
   if(reserve[0]<=0n)throw Error('lost Airy reserve');
   const b=add(div(lambda,S),div(R,dS));
   const err=add(add(div(scale(V,9,16),lambda),div(b,dS)),div(sq(add(div(scale(V,3,4),mul(lambda,sqrt(lambda))),mul(b,sqrt(div(I(2),lambda))))),reserve));
   const raw=mul(p,err),index=div(mul(raw,sqrt(lambda)),scale(mul(d,sqrt(I(2))),2));
   if(base===8192&&sub(add(mul(sub(slope,d),lambda),c),raw)[0]<=0n)throw Error('at infinity impedance floor');
   byLambda.push({lambda:base,X:toFloat(X)[0],rawAfter:toFloat(raw)[1],normalizedIndexAfter:toFloat(index)[1]});
  }
  rows.push({side:pos,impedanceFloorForLambdaFrom128:toFloat(d)[0],byLambda});
 }
 return rows;
}
