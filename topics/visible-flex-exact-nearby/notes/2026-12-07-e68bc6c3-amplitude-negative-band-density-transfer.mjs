import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,add,sub,mul,div,sq,exp,scale,toFloat}=A;
export function densityClockPrices(){
 const qS=[I('1.00700419')[0],I('1.00700430')[1]],qN=[I('.91952735')[0],I('.91952744')[1]],QN=[I('.74163025')[0],I('1.11468657')[1]],QS=[I('.70530943')[0],I('2.21892697')[1]],
  ex=[exp(I('-.385036'))[0],exp(I('.015657'))[1]],k=mul(qS,exp(I('.400693'))),Y=div(mul(qS,ex),QN),R=div(qN,QN),ell=div(I('.651300'),I(3)),log2=add(div(I('1.73697'),I(9)),sq(ell)),
  D1=I('.917590'),D2=I('24.97461'),supLog=I('12.66904'),L=mul(k,add(supLog,D1)),LN=add(mul(ell,Y),mul(k,D1)),
  Lprime=add(add(mul(log2,sq(Y)),mul(ell,mul(Y,LN))),add(mul(sq(k),D2),mul(mul(k,D1),L))),
  Y2=mul(Y,LN),Y3=mul(Y,add(sq(LN),Lprime)),
  N2=mul(ell,sq(R)),N3=mul(mul(sq(R),R),add(scale(sq(ell),2),log2)),
  phiDs=[div(QS,qS),div(I('6.794530'),scale(qS,3)),div(I('189.42019'),scale(qS,9))];
 return {angle:'x=3theta, phi density has full period 2pi',parameterAbsUpper:2.39490e-8,northToNorthCurvatureParameter:{x1:toFloat(R),x2Abs:toFloat(N2)[1],x3Abs:toFloat(N3)[1]},southCurvatureParameterToNorthX:{x1:toFloat(Y),x2Abs:toFloat(Y2)[1],x3Abs:toFloat(Y3)[1],absLogX1Phi:toFloat(LN)[1],absLogX1PhiPhi:toFloat(Lprime)[1],prefixAbsLogX1Phi:toFloat(L)[1]},southXToSouthCurvatureParameter:{phi1:toFloat(phiDs[0]),phi2Abs:toFloat(phiDs[1])[1],phi3Abs:toFloat(phiDs[2])[1]},originalMaterialFootDerivative:toFloat(div(mul(QS,ex),QN))};
}
if(import.meta.url===new URL(process.argv[1],'file://').href)console.log(JSON.stringify(densityClockPrices(),null,2));
