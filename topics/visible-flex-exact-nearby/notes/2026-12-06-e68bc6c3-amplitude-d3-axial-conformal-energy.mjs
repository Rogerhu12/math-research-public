import {I,U,Z,add,sub,neg,mul,div,sq,scale,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function exactD3AxisPrice(){
 const K=I('1.000201'),k=I('.999799'),pinch=I('.000201'),t=I('.03'),rho=exp(scale(t,-2)),
  C=div(neg(log(sub(U,rho))),scale(rho,3)),
  onset=sqrt(div(I(2),mul(mul(C,K),rho))),
  conflict=div(mul(exp(U),mul(C,K)),scale(mul(k,sqrt(k)),2));
 if(onset[1]>=I('1.46')[0]||conflict[1]>=I('1.46')[0])throw Error('first amplitude exclusion');
 let A=I('1.46');const massIter=[];
 let piSum=Z;for(let j=1;j<=20;j++)piSum=add(piSum,div(U,I(j*j)));piSum=add(piSum,I('.05'));
 const L0=scale(piSum,1,6),T0=scale(piSum,2,9);
 for(let j=0;j<5;j++){A=div(exp(scale(mul(K,mul(L0,sq(A))),1,3)),sqrt(k));massIter.push(toFloat(A)[1]);}
 if(A[1]>=I('1.123')[0])throw Error('subcritical angular contraction');
 let b,force;const oscillation=[];
 for(let j=0;j<3;j++){
   const q=mul(T0,sq(A)),co=scale(q,2);
   if(co[1]>=I(1)[0])throw Error('angular inverse');
   b=div(mul(q,pinch),sub(U,co));A=div(exp(b),sqrt(k));oscillation.push({g:toFloat(b)[1],A:toFloat(A)[1]});}
 force=mul(sq(A),add(pinch,scale(b,2)));
 const dy=mul(I('.741'),force),allA=I('1.0004'),J=I('.72899530'),e=I('.00001'),moving=exp(mul(I('13.7'),e)),
  capD=x=>sqrt(sub(sq(I(x)),I('.00002002'))),
  cut=mul(scale(allA,2),mul(exp(add(I('.5005'),e)),add(div(exp(I(-4)),capD('2.0901')),div(I('.0097333034'),capD('2.0967'))))),
  area=div(I(2),sub(U,mul(I('.0002'),moving))),eff=mul(scale(sub(moving,U),2),mul(mul(sqrt(scale(K,2)),allA),area)),
  en=div(sub(J,div(add(cut,eff),I('1.99947'))),mul(allA,sqrt(J)));
 if(A[1]>=allA[0]||b[1]>=I('.00029')[0]||dy[1]>=I('.0006')[0]||en[0]<=I('.81')[1])throw Error('final D3 axis/energy budget');
 return {stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',Krange:[.999799,1.000201],
   completeLogLevelConstant:toFloat(C)[1],firstBranchThreshold:toFloat(onset)[1],contradictoryAxisUpper:toFloat(conflict)[1],
   sumInverseSquaresUpper:toFloat(piSum)[1],massIter,oscillation,fullAngularSourceUpper:toFloat(force)[1],
   bothLogGradientNonmean:toFloat(dy)[1],axisUpper:toFloat(A)[1],entireCutCost:toFloat(cut)[1],effectiveProfileCost:toFloat(eff)[1],greenEnergyThresholdLower:toFloat(en)[0]};
}
export function nearlyRoundKWConstants(base){
 const b=I(base.oscillation.at(-1).g),D=I(base.bothLogGradientNonmean),
  lo=I('.999799'),hi=mul(I('1.000201'),add(U,mul(scale(exp(scale(b,2)),2),sq(b)))),
  a=div(lo,hi),delta=sub(div(hi,lo),U),mc=scale([0n,log(hi)[1]>-log(lo)[0]?log(hi)[1]:-log(lo)[0]],1,2),
  conf=add(b,add(mc,div(mul(delta,log(I(2))),sq(a)))),
  ext=scale(add(D,div(delta,scale(a,2))),2),e=I('.00001'),ej=exp(mul(I('13.7'),e)),ar=div(I(2),sub(U,scale(ej,1,5000))),
  areaFactor=exp(scale(conf,2)),cap=I('.000052'),
  cutArea=add(cap,scale(add(I('.000208954'),I('.000058640')),1,2)),cutRound=mul(areaFactor,cutArea),
  error=add(scale(sub(mul(ej,areaFactor),U),2),add(scale(cutRound,2),mul(mul(ej,ar),ext)));
 if(conf[1]>=I('.000657')[0]||ext[1]>=I('.00153')[0]||error[1]>=I('.0065')[0])throw Error('round comparison budget');
 return {logConformalDistance:toFloat(conf)[1],divergenceToRoundHeight:toFloat(ext)[1],
  missingCutRoundAreaPerTwoPi:toFloat(cutRound)[1],differenceOfPairingOverFrozenNormalization:toFloat(error)[1],
  varianceEnergyRequired:toFloat(scale(sq(error),3,2))[1]};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-d3-axial-conformal-energy.mjs')){
 const axis=exactD3AxisPrice(); console.log(JSON.stringify({axis,round:nearlyRoundKWConstants(axis)},null,2));
}
