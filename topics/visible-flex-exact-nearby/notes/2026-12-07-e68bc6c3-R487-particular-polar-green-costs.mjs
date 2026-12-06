import {I,U,Z,fromFloat,add,sub,mul,div,sq,sqrt,exp,neg,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function absoluteCollar(row,p,feedback){
 const Q=fromFloat,up=x=>toFloat(x)[1],m=p.m,S=row.side===0,nodal=I(m===3?'.00000001981211':'.00000002486505'),
  H=I(m===3?'.00000002585952':'.00000003398475'),h0=mul(nodal,I('1.000007')),z=I(m===3?'.000000038200':'.000000055712'),
  eta=scale(nodal,1,16),kap=nodal,T2=Q(row.endpointWi2),wi=Q(row.radialReciprocalUpper),
  d=Q(S?.225620999:.143429934),cap=I(S?'.000948545':'.000083153'),
  capMean=I(S?'.000036073':'.000004124'),capOff=I(S?'.000000047624':'.0000000010362'),raw=I(S?'.000000000000846263':'.000000000000048289'),
  external=S?Z:mul(eta,I('.000011165')),V=I('.631575'),wfac=div(U,mul(V,sqrt(V))),F=I('.000000001885'),K=Q(row.Kabs),
  // Under unit eta the northern radius changes by the constant integral of c1.
  // Include both F terms in the area normalization and the R501 cutoff term.
  bEta=S?Z:mul(I('1.234'),mul(wfac,add(scale(add(I('15.677'),mul(I('4.425'),K)),2),mul(I(70),F)))),
  body=add(add(mul(wfac,F),mul(bEta,eta)),add(mul(scale(wfac,2),kap),mul(mul(wfac,add(scale(K,2),div(scale(F,3),V))),z))),
  q0=div(body,d),q1=scale(mul(sqrt(I(2)),q0),m),umin=I(S?(row.len<=3?'.9':'.18'):'.75');
 let ss=Z,hh=Z;for(let j=1;j<=m;j++){const n=I(3*j),o=sqrt(add(U,sq(n))),g=div(add(U,exp(neg(scale(o,12)))),mul(o,sub(U,exp(neg(scale(o,12))))));ss=add(ss,mul(sq(n),o));hh=add(hh,mul(sq(sq(n)),g));}
 const tr=sqrt(scale(ss,2)),data=div(mul(wi,add(scale(add(mul(capOff,h0),raw),3*m),mul(tr,external))),d),
  mean=add(div(mul(wi,add(add(mul(capMean,h0),raw),external)),d),div(q0,scale(umin,2))),
  outer=mul(T2,mul(H,sqrt(scale(hh,2)))),rhs=add(outer,add(data,add(scale(q1,5,2),mul(Q(feedback.meanCoefficient),mean)))),
  gain=feedback.knownDataGain;if(gain===null)return null;const L=mul(Q(gain),rhs),a=add(Q(p.ER),Q(p.EX)),g=add(Q(p.GR),Q(p.GX)),mh=mul(div(mul(cap,scale(sqrt(scale(sqrt(I(10)),1,2)),1,9)),d),L),
  my=div(add(mean,add(mh,mul(add(Q(p.meanR),Q(p.meanX)),L))),sub(U,Q(p.meanD))),
  chartInc=div(mul(L,I('1.000000003')),mul(I('2.09'),I(S?'.998':'.6343')));
  let rw=U;for(let j=0;j<m;j++)rw=mul(rw,I('1.01'));
  return{side:row.side,len:row.len,m,outer:up(outer),bodyValue:up(body),coeffFeedback:feedback.principalFeedbackUpper,wholeWeightedAngularAndMixed:up(L),meanRadialUpper:up(my),additionalNonlinearChart:up(mul(rw,chartInc))};
}