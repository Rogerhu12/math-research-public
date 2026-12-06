import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,mul,div,sq,exp,scale,min,max,fromFloat:F,toFloat}=A;
const hi=x=>[x[1],x[1]];
const bound=x=>toFloat(x)[1];
function positiveRange(v){return [F(v[0])[0],F(v[1])[1]];}
function absRange(v){const t=max(-F(v[0])[0],F(v[1])[1]);return [t,t];}
export function correlatedLabelPrices(wide,ext,jets,corr,pivot){
 if(!wide.complete||!ext.analyticLabels.admissible)throw Error('the true northern KAM correction is required');
 const K=ext.analyticLabels.best,out=K.output,rate=positiveRange([K.outputDerivativeLower,out.realFirstDerivativeUpper]),
  h=jets.finiteOutputDerivatives.map(F),da=div(F(out.realSecondDerivative),rate),dda=add(div(F(out.realThirdDerivative),rate),sq(da)),
  R=mul(rate,positiveRange(corr.finiteH1OverQ)),B=add(mul(da,h[0]),absRange(corr.DxLogFiniteH1OverQ)),
  Bx=add(add(mul(dda,sq(h[0])),mul(da,h[1])),absRange(corr.DxxLogFiniteH1OverQ)),
  QS=positiveRange([1.00700419,1.00700430]),QN=positiveRange([.91952735,.91952744]),ex=[exp(I('-.385036'))[0],exp(I('.015657'))[1]],
  k=mul(QS,exp(I('.400693'))),integ1=mul(k,I('.917590')),integ2=add(mul(sq(k),I('24.97461')),mul(integ1,I('20.424990'))),
  y=I('1.37925206'),yp=I('2.315575'),r=I('1.239874'),rp=I('.333745'),
  d=add(mul(B,y),integ1),dd=add(add(mul(Bx,sq(y)),mul(B,yp)),integ2),
  gs=mul(mul(QS,ex),R),gn=mul(QN,R),gb=mul(mul(positiveRange(pivot.Q),ex),R);
 const measure=(g,h2,h3)=>{const m=[g[0],g[0]],inv=div(U,m),i2=sq(inv),i3=mul(i2,inv),i4=sq(i2),i5=mul(i4,inv);
  return {first:toFloat(g),second:bound(h2),third:bound(h3),inverseFirst:toFloat(div(U,g)),inverseSecond:bound(mul(h2,i3)),inverseThird:bound(add(mul(h3,i4),scale(mul(sq(h2),i5),3)))};};
 return {normalization:'x=3theta, full period 2pi; Phi is the normalized true curvature parameter',
  northCurvature:measure(gn,mul(gn,mul(B,r)),mul(gn,add(mul(add(Bx,sq(B)),sq(r)),mul(B,rp)))),
  southCurvature:measure(gs,mul(gs,d),mul(gs,add(sq(d),dd))),
  fullReturnBaseHarmonicDerivative:toFloat(gb),logRatioFirst:bound(B),logRatioSecond:bound(Bx),opticalDensityRatio:toFloat(R)};
}
