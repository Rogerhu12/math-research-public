import {I,U,Z,add,sub,neg,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const hi=q=>toFloat(q)[1],lo=q=>toFloat(q)[0],sum=(...a)=>a.reduce(add,Z);
const h=scale(U,1,262144),rh=sqrt(h),h0=scale(U,1,3072),a=scale(U,1,1024),L=scale(mul(h,add(U,a)),22),
 p=I('.28637612745'),n=I('.26046835910'),i0=I('.012008602'),i1=I('.062666146'),g0=I('.031280526'),g1=I('.132662520'),g2=I('1.015138113');
const primary=scale(mul(rh,sub(mul(exp(neg(L)),p),mul(exp(L),n))),1,2),
 regular=mul(exp(L),sum(scale(mul(sq(h),i1),39),scale(mul(mul(sq(h),h),i0),109))),single=div(sub(primary,regular),I('1.154693')),
 phase=scale(mul(single,I('.88967364')),2),pRow=sqrt(add(sq(I('2.254315')),sq(scale(I('3.7'),1,16)))),
 trial=I('1.000000001'),crit=sqrt(I('.63144')),
 weak=sum(div(mul(mul(h,rh),sqrt(mul(i1,g1))),crit),mul(trial,sum(scale(mul(sq(h),i1),420),scale(mul(mul(sq(h),h),i0),1700)))),
 hpar=mul(I('.00002'),div(h,h0)),rows=[['4690.576','3.264217e-8'],['3091.614','3.908859e-8']].map(([G,H])=>{
 const inv=I(G),rr=mul(inv,weak),back=mul(pRow,rr),sg=sub(phase,back),s=div(sg,rh),hr=div(rr,rh),w=div(U,s),
  // Output (f,scalar radians), input (old X, sqrt(h) times the physical log-radius parameter).
  cross=mul(pRow,inv),c11=mul(inv,add(U,mul(hr,mul(w,pRow)))),c12=mul(hr,w),c21=mul(w,cross),c22=w,
  frob=sqrt(sum(sq(c11),sq(c12),sq(c21),sq(c22))),
  sourceAct=mul(pRow,I(H)),prm=div(sourceAct,sg),x=add(I(H),mul(rr,prm));
 if(sg[0]<=0n)throw Error('nonpositive physical pivot');
 return {oldInverse:hi(inv),response:hi(rr),annularFeedback:hi(back),absoluteUnscaledPivotLower:lo(sg),scaledPivotLower:lo(s),
 scaledResponseUpper:hi(hr),fullInverseUpper:hi(frob),oldParticularPhaseUpper:hi(sourceAct),particularPhysicalParameterUpper:hi(prm),newParticularOldBlockNormUpper:hi(x)};
});
console.log(JSON.stringify({state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',width:'1/262144',rootGapInWidths:'1/1024',weakMetricColumn:hi(weak),returnHeadNorm:hi(pRow),singleFootLower:lo(single),directTrueReturnLower:lo(phase),rootPreservingPhysicalRadius:lo(hpar),finiteShapeBounds:[hi(mul(mul(hpar,sq(h)),g0)),hi(div(mul(mul(hpar,h),g1),I('1.589'))),hi(div(mul(hpar,g2),sq(I('1.589'))))],rows},null,2));