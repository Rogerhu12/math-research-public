import {I,U,fromFloat,add,sub,mul,div,sq,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const Q=fromFloat,pow2=sq,upper=x=>toFloat(x)[1],top=(x,y)=>x[1]>=y[1]?x:y,low=(x,y)=>x[1]<=y[1]?x:y;
export function frameSpecificBounds(ritz,base,actual,old){
 return ritz.rows.map((r,i)=>{
  const records=actual.rows[i],previous=old.ritz.o.RITZ_PHYSICAL_TWO_DIRECTION_RESIDUALS[i];
  if(records.m!==r.m||!records.oldFrameByteIdentity)throw Error('certified frame identity missing');
  const g=Q(r.thirdThreshold),F=Q(base.rows[i].reducedSourceUpper),sg=previous.sig.map(Q),band=r.bands.map(y=>y.map(Q)),
   pair=records.rigorousPair.map(t=>Q(t.reducedPairUpper)),eps=r.directionalErrors.map(Q),gram=Q(Math.max(...previous.gramDeviation)),est=[];
  for(let k=0;k<2;k++) {
   const s=sg[k],edge=k?g:band[1][0],d=sub(sq(edge),sq(s));
   let a=div(s,d),b=div(edge,d);
   if(k){const l=band[0][1],dl=sub(sq(s),sq(l));a=top(a,div(s,dl));b=top(b,div(l,dl));}
   const err=mul(sqrt(mul(I(2),add(U,gram))),mul(eps[k],sqrt(add(sq(a),sq(b))))),
    co=sqrt(sub(sub(U,gram),sq(err))),applied=div(add(pair[k],mul(F,err)),co);
   est.push({err,applied:low(applied,F)});
  }
  // Linear optimization over x_j=|<f,l_j>|^2. The smaller singular
  // value has the larger coefficient, so fill that allowance first.
  const x0=sq(est[0].applied),x1=low(sq(est[1].applied),sub(sq(F),x0)),
   tot=add(div(sq(F),sq(g)),add(mul(x0,sub(div(U,sq(band[0][0])),div(U,sq(g)))),mul(x1,sub(div(U,sq(band[1][0])),div(U,sq(g)))))),
   node=sqrt(tot),Z=div(I('.000000007608'),mul(I(1449),I('3.14'))),H=Q(r.zeroNodalToH1),
   full=add(mul(node,add(U,mul(H,sqrt(add(sq(Q(r.closureFactor)),sq(Q(r.leftParameterClosureFactor))))))),div(mul(H,Z),Q(r.zeroNodalCoercivityLower)));
  return {m:r.m,leftLeakageUpper:est.map(t=>upper(t.err)),trueLeftForcingUpper:est.map(t=>upper(t.applied)),nodalNewtonUpper:upper(node),wholeNewtonUpper:upper(full)};
 });
}
