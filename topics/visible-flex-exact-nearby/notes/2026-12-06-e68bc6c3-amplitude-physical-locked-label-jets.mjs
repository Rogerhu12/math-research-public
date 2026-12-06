import {I,U,Z,add,sub,mul,div,scale,sq,sqrt,fromFloat,toFloat,min,max} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const F=fromFloat, absBox=a=>[-a[0],a[1]].reduce((p,n)=>n>p?n:p), point=x=>[x,x];
function compose(A,B){
  return [mul(A[0],B[0]),add(mul(A[1],sq(B[0])),mul(A[0],B[1])),
    add(mul(A[2],mul(sq(B[0]),B[0])),add(scale(mul(A[1],mul(B[0],B[1])),3),mul(A[0],B[2])))];
}
export function physicalCompleteLabelJets(receipt,ext){
 if(!receipt.complete||!ext?.bracket||!ext.priced)throw Error('complete same-field real locking receipt required');
 const z=receipt.phase,T=receipt.transport,b=I(z.finiteMaterialStrip),
  H=Array.from(z.physicalOutputLabel,fromFloat),h=[U,Z,Z],dev=[Z,Z,Z];
 for(let j=1;j<=H.length;j++){let a=scale(point(absBox(H[j-1])),3);for(let k=0;k<3;k++){a=scale(a,j);h[k]=add(h[k],a);dev[k]=add(dev[k],a);}}
 const prices=ext.analyticLabels;
 if(!prices.admissible)return {applicable:false,prices};
 const o=prices.best,real=k=>[F(k.realFirstDerivativeUpper),F(k.realSecondDerivative),F(k.realThirdDerivative)],
  tm=F(ext.finiteClockDerivativeLower),dt=F(ext.clockChangeInNormalizedU),hmax=F(ext.outputLabelDerivativeUpper),
  maxD=add(F(T.derivativeUpper),mul(F(ext.absoluteC),F(T.physicalConstant.angularDerivative))),
  M=mul(maxD,hmax), corridor=sub(mul(F(ext.materialSlopeLower),b),F(ext.integratedDefect)),
  inner=scale(div(corridor,[max(U[0],maxD[0]),max(U[1],maxD[1])]),999,1000);
 if(inner[0]<=0n)throw Error('no complex material starting strip');
 const error1=div(dt,inner), error2=scale(div(error1,inner),2), error3=scale(div(error2,inner),3),
  // The finite material slope has mean one. The certified strip test spent
  // half b^2 times an actual Cauchy majorant for its third derivative.
  A3=scale(div(sub(U,tm),sq(b)),2), A2=sqrt(mul(sub(M,tm),A3)),
  tighter=(a,b)=>point(min(a[1],b[1])),
  finite=[M,tighter(div(M,b),A2),tighter(scale(div(M,sq(b)),2),A3)],
  actual=finite.map((x,i)=>add(x,[error1,error2,error3][i])),
  w=F(.43),oneMinus=sub(U,w),warp=[div(add(U,w),oneMinus),div(scale(w,2),sq(oneMinus)),div(scale(mul(w,add(U,w)),2),mul(sq(oneMinus),oneMinus))],
  slope=sub(tm,error1);if(slope[0]<=0n)throw Error('true clock derivative loss');
 const lowerOut=mul(F(o.outputDerivativeLower),sub(U,dev[0])),lowerIn=div(mul(F(o.inputDerivativeLower),slope),warp[0]),
  orient=J=>[toFloat(J[0])[1],toFloat(scale(J[1],3))[1],toFloat(scale(J[2],9))[1]];
 return {applicable:true,actualLabelPrices:prices,normalization:'physical radians, derivatives through order three',
  outputDerivativeLower:toFloat(lowerOut)[0],inputDerivativeLower:toFloat(lowerIn)[0],
  outputFirstToThirdUpper:orient(compose(real(o.output),h)),
  truePhysicalMaterialStartingStrip:toFloat(inner)[0],finiteMaterialFirstToThirdUpper:finite.map(x=>toFloat(x)[1]),trueMinusFiniteMaterialFirstToThirdUpper:[error1,error2,error3].map(x=>toFloat(x)[1]),
  inputFirstToThirdUpper:orient(compose(real(o.input),compose(actual,warp)))};}

