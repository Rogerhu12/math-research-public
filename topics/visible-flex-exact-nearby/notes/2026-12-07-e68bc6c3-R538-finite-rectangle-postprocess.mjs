import {readFileSync,writeFileSync} from 'node:fs';
import {I,U,mul,div,scale,toFloat,sqrt,sub} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function finiteThinRectangle(r){
 if(r.thinDeltaPower!==48||r.zetaAbs!==100000000||
   r.scaledEulerDensity[0]<.26039978501064||r.scaledEulerDensity[1]>.40500085912587||
   r.WLower<1.149||r.Qlower<.736||r.curvatureRatioLower<2.2735)
  throw Error('actual finite Euler receipt fails the stated rectangle');
 const pi=[I('3.14159265358979323846264338327950288')[0],I('3.14159265358979323846264338327950289')[1]];
 const lo=div(mul(I('.26039978501064'),I('.01276402591877')),scale(pi,3));
 const hi=div(mul(I('.40500085912587'),I('.21240129470575')),scale(pi,3));
 const delta=div(U,I(2n**48n)),delta3=mul(mul(delta,delta),delta),delta25=mul(mul(delta,delta),sqrt(delta)),zeta=I(40000000);
 const gain=mul(zeta,lo),phase=scale(mul(zeta,delta3),1000);
 const pointF=scale(mul(zeta,delta25),28),pointN=scale(mul(zeta,delta25),59),l2=mul(pointN,sqrt(delta));
 return {status:'Q160 finite thin-control range, phase margin, and physical source bounds',
  directDb:[toFloat(lo)[0],toFloat(hi)[1]],zetaExistenceBox:40000000,
  bGainAtFacesLower:toFloat(gain)[0],worstBroadOffset:13647,
  bFaceMarginLower:toFloat(sub(gain,I(13647)))[0],
  zetaAtAnyRootAbs:toFloat(div(I(13647),lo))[1],
  positiveFootShiftAbs:toFloat(phase)[1],originalPositiveFootBracketMarginLower:1.73033e-9,
  physicalGaussChangeAbs:toFloat(pointF)[1],normalizedGaussChangeAbs:toFloat(pointN)[1],
  normalizedGaussL2ChangeAbs:toFloat(l2)[1],angularMeasure:'dtheta/(2pi); radial measure dtau',
  eulerReceiptSha256:'4f20a816d7525dbe67ab9f65bc4d6f2b67535803860f8a6e651ac63e0211744a'};
}
if(process.argv[1]?.endsWith('R538-finite-rectangle-postprocess.mjs')){
 const r=finiteThinRectangle(JSON.parse(readFileSync(process.argv[2],'utf8')));
 if(process.argv[3])writeFileSync(process.argv[3],JSON.stringify(r,null,2)+'\n');
 console.log(JSON.stringify(r,null,2));
}
