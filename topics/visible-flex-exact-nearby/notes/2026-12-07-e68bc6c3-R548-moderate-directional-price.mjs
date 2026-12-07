// Complete normalized directional comparison on the two R540 locks.
import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function moderateDirectionalPrice(){
 const A=(...xs)=>xs.reduce(add,I(0)),P=(...xs)=>xs.reduce(mul,U),up=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
 const C=I('.387'),M=I('1.143'),W=I('.63'),Qinv=I('5.463'),dC=I('8.287e-11'),dM=I('5.002e-10'),dW=I('3.488e-10');
 const D0=div(add(dM,div(mul(M,dC),C)),C),D1=mul(Qinv,add(div(dC,C),div(dW,scale(W,2))));
 const old=I('4.005e-11'),E=I('2.303e-5'),width=I('.00310');
 const raw=A(mul(I('.781'),D0),mul(I('.462'),D1)),drift=A(scale(old,2),P(I(3),I('2.55'),I('2.531'),raw));
 const full=div(add(scale(I('3.392e-9'),2),I('2.306e-10')),I('.8591')),oldSlope=add(U,div(old,width));
 const er=add(full,mul(oldSlope,drift)),es=add(E,old);
 const der=div(P(exp(U),er,log(div(es,er))),width);
 const cauchyOld=div(old,width),R1=div(der,sub(U,cauchyOld)),R2=div(P(I('1.141'),er),P(I('.006'),I('.8591')));
 const rrLo=P(div(I('.9764570'),I('1.00002714')),sub(U,R1),sub(U,R2)),rrHi=P(div(I('1.0236910'),I('.99997286')),add(U,R1),add(U,R2));
 const dx=A(I('.00003894'),mul(I('1.08806'),er)),newMin=mul(I('.5672941791'),rrLo),rInv=sub(div(U,rrLo),U),rInv2=sub(U,div(U,rrHi)),rMax=[rInv[0]>rInv2[0]?rInv[0]:rInv2[0],rInv[1]>rInv2[1]?rInv[1]:rInv2[1]];
 const d=['.006693124823','.006754694398','.091678005965'],re=['.24163480900','.05628315359','.02983719726'],im=['.14795461586','.01801985900','.00629674706'];
 const gam=d.map((x,j)=>sqrt(A(sq(scale(I(x),3)),sq(I(re[j])),sq(I(im[j])))));
 const q0=A(P(I(3),I('3.141592653589794'),I('.70254181488')),scale(A(...gam),2)),q1=scale(A(...gam.map((x,j)=>scale(x,j+1))),2);
 const b0=A(q0,scale(add(I('.796623'),I('.302652')),1,2),I('.060653411'));
 const b1=A(q1,scale(add(I('34.398324'),I('33.551814')),1,2),I('33.976851'));
 const material=div(I('.065841785'),newMin),ratio=mul(rMax,b0),translation=mul(dx,b1);
 const single=A(material,ratio,translation),paired=add(I('.030518996'),scale(single,2,3));
 const ep=I('.000101'),epp=div(scale(I('2.491e-7'),2),sq(I('.00249'))),il=div(U,I('.99997286'));
 const lmin=div(P(I('.9764570'),sub(U,ep)),I('1.00002714')),l2=A(P(sq(il),A(P(I('53.332'),sq(add(U,ep))),P(I('1.0236910'),epp))),P(I('1.0236910'),add(U,ep),I('.054035'),il,sq(il)));
 const face=(old)=>A(div(I(old),lmin),div(scale(l2,5,12),sq(lmin)),I('.00005'));
 const fs=face('.796623'),fn=face('.302652'),gabs=A(scale(A(...d.map(I)),2),scale(A(fs,I('.796623')),1,6)),df=scale(gabs,2),adev=add(df,paired),B=P(I('3.141592653589794'),I('.70254181488'));
 const s=scale(A(single,scale(A(...gam),2),I('.060653411'),scale(A(I('.796623'),I('.302652'),fs,fn),1,2)),1,3);
 const budget=[1024,2048,4096,8192,11700,65536,262144].map(k=>{
  const j=I(k),V=exp(div(df,j)),e0=div(A(P(add(s,B),adev),P(I(2),s,B)),sub(j,s)),amp=div(V,sub(U,div(s,j)));
  const total=A(paired,P(V,e0),div(scale(P(B,B,B),2,3),sq(j)),P(sub(V,U),A(df,scale(B,2),adev)));
  return {J:k,known:up(total),unpricedMultiplier:up(amp),sufficientRemaining:lo(div(sub(I('.612394'),total),amp))};
 });
  return {southFace:up(fs),northFace:up(fn),gaugeAbs:up(gabs),oneLegDeviationOver3:up(s),budget,southernSelectorDrift:up(drift),wholeChangeFromSouth:up(full),middlePhysicalFootChange:up(er),complexMiddleChange:up(es),
 derivativeChange:up(der),ratio:[lo(rrLo),up(rrHi)],midAngleChange:up(dx),newMidMinimum:lo(newMin),oldTrialBody:up(b0),oldTrialBodyDerivative:up(b1),
 material:up(material),densityRatio:up(ratio),translation:up(translation),singleBodyChange:up(single),completePairedRemainder:up(paired),signedArithmeticBudget:lo(sub(I('.612394'),paired))};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-directional-price.mjs'))console.log(JSON.stringify(moderateDirectionalPrice(),null,2));