import {I,U,add,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceAxialNonlinearCompatibility(){
 const r=I('2.105'),W=I('4.40'),den=mul(W,sqrt(W)),r0=I('2.10'),sig=I('.9998'),h=I('.9999'),pf=I('.021'),bc=I('2.20');
 const inputs=[['.01831','.01832','.00000000000374134'],['.0097332','.0097334','.000000000197642']];
 const ends=inputs.map(([width,,dp])=>{
  const w=I(width),slope=add(div(U,mul(sq(w),den)),div(mul(I('6.60'),I('.021')),mul(w,mul(W,den))));
  return scale(mul(mul(r,slope),sq(I(dp))),1,2);
 });
 const spin=inputs.map(([wl,wh,dp])=>{
  const dl=I(dp),w=I(wl),whi=I(wh),dSig=div(mul(pf,dl),mul(mul(sq(r0),sig),w));
  return div(add(mul(dSig,add(U,div(mul(mul(whi,pf),bc),mul(sq(r0),sq(sig))))),
   div(mul(dl,add(bc,div(pf,w))),mul(sq(r0),sig))),sq(h));
 });
 const curve=div(mul(mul(I('2.966'),r),I('.000000001004317')),mul(I('.63157593'),sqrt(I('.63157593')))),d=add(curve,add(...spin));
 const pure=sq(d),joint=add(pure,add(...ends)),pivot=div(joint,I('1.13737218'));
 if(joint[1]>=I('.0000000000000045')[0])throw Error('complete axial compatibility price failed');
 return Object.fromEntries(Object.entries({south:ends[0],north:ends[1],averageNorthernRotation:pure,angularDefectAtNorth:d,actualJointAllModeResidual:joint,immediateKwSource:pivot}).map(([k,v])=>[k,toFloat(v)]));
}
console.log(JSON.stringify(priceAxialNonlinearCompatibility(),null,2));
