import {I,U,add,sub,mul,div,exp,sqrt,sq,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
/** Scalar inequality arithmetic only. The base full-cap Riccati certificate is used as input. */
export function actualPositiveCapTransfer(){
 const nu=I('.0000009'),c=I('.0000001'),z=I('1.276'),W=I('4.4243'),Wmin=I('.631575'),K=I('.9961'),u=U;
 const ep=exp(I('2.5')),em=div(U,ep),uStar=sqrt(sub(U,sq(I('.998')))),wmin=div(I(2),add(add(ep,em),mul(uStar,sub(ep,em))));
 if(wmin[0]<=I('.15')[1])throw Error('southern support radius');
 const A=div(mul(I('1.108'),nu),I('.15')),log=mul(I('.313'),nu),dlog=mul(mul(nu,I('1.108')),I('1.01')),D=sub(exp(scale(log,2)),U),
 tp=add(mul(mul(nu,I('1.108')),I('1.511')),D),tm=mul(mul(nu,I('1.108')),I('.512')),q=mul(nu,I('10.45')),
 denom=sub(I('.38823'),tp),r=add(U,div(tp,denom)),dB=I('15.678'),Wchange=add(scale(c,2),mul(D,add(sq(I('1.511')),sq(I('.512'))))),
 F=mul(exp(scale(log,4)),[I('1.885e-9'),mul(dB,tp),mul(I('2.282'),tm),sq(tp),sq(tm),mul(q,W),mul(mul(W,add(K,q)),D),mul(mul(scale(c,2),exp(scale(log,2))),add(K,q))].reduce(add)),
 Kchange=mul(exp(scale(log,2)),add(q,mul(K,D))),deltaVW=add(mul(scale(Kchange,2),W),scale(mul(F,add(U,div(Wchange,sub(Wmin,Wchange)))),3)),
 Vmax=add(scale(add(K,Kchange),2),div(scale(F,3),sub(Wmin,Wchange))),N1=add(deltaVW,mul(W,[mul(Vmax,sub(exp(scale(log,4)),U)),mul(mul(z,A),dB),mul(scale(add(u,dlog),2),A)].reduce(add))),
 N2=div(mul(W,add(mul(scale(K,2),tp),mul(mul(u,dB),add(A,mul(mul(I('2.001'),nu),z))))),denom),
 price=add(mul(r,N1),N2),outF=add(I('1.885e-9'),mul(I('4.954'),c)),outRatio=div(Wmin,sub(Wmin,scale(c,2))),
 outFee=mul(scale(outF,3),outRatio),conormal=mul(outRatio,sqrt(outRatio)),sRobin=mul(mul(I('1.347590'),I('1.27551544394')),conormal),
 nRobin=mul(mul(I('.459476'),I('3.04280989653')),conormal),Dover=mul(I(2),exp(scale(log,2)));
 if(Dover[1]>=I('2.001')[0]||price[1]>=I('.002626')[0]||outFee[1]>=I('.005')[0]||sRobin[1]>=I('1.720')[0]||nRobin[1]>=I('1.399')[0])
  throw Error('positive cap transfer did not reach the original slack');
 const high=x=>toFloat(x)[1];
 return {physicalState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',constant:'1e-7',southernMetric:'9e-7',
  supportRadiusLower:toFloat(wmin)[0],supportResidualUpper:high(F),supportWChange:high(Wchange),potentialChangeTimesW:high(deltaVW),numeratorPrice:high(mul(r,N1)),denominatorPrice:high(N2),
  fullRiccatiPerturbation:high(price),outsideSupportPerturbation:high(outFee),available:'.005',southRobinMagnitude:high(sRobin),northRobinMagnitude:high(nRobin)};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-positive-cap-parameter-transfer.mjs'))console.log(JSON.stringify(actualPositiveCapTransfer(),null,2));
