import {I,U,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceCorrelatedPhysicalTail(){
 const p=(...a)=>a.reduce(mul),sum=(...a)=>a.reduce(add),hi=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
 const s=I('.016999'),strip=I('.017'),capStrip=I('.05'),m=46,half=I('.5');
 const W=I('.56890'),z=I('.24325'),inv=div(U,mul(W,sqrt(W))),F=I('.000000027927'),k=I('9.582'),kc=I('9.543'),w2=I('2.966');
 const d=I('.1005324265'),dr=I('1.780000544'),sr=I('.435415165'),D=sq(dr),E=mul(dr,sr),
  raw=mul(I('8.152'),inv),C=mul(add(I('8.152'),div(F,z)),inv),
  V=mul(inv,add(scale(kc,2),div(p(I(3),w2,F),W))),Vi=mul(inv,add(scale(k,2),div(scale(F,3),W))),
  h=div(U,I(12000)),loss=add(p(I(2),h,E),mul(sq(h),add(C,V))),cc=sub(U,div(loss,d)),der=mul(cc,d),rd=sqrt(d),
  ct=add(dr,div(mul(h,E),rd)),ca=add(sr,div(mul(h,C),rd)),cv=div(mul(h,V),rd),
  M=div(sum(sq(ct),sq(ca),sq(cv)),cc),fromZ=sqrt(div(M,der));
 const corrTheta=div(scale(mul(div(F,z),inv),3),sub(strip,s)),
  Lt=sum(scale(E,6*m),mul(I('1.001'),add(D,raw)),p(I('1.722'),I('1.510108'),Vi)),
  La=sum(scale(C,3*m),mul(I('2.002'),E),p(I('1.722'),I('.511009'),Vi),corrTheta),
  Lm=sqrt(sum(sq(Lt),sq(La),sq(V))),low=div(Lm,I(3*(4000+12000*m))),sc=mul(low,fromZ);
 if(mul(exp(capStrip),I('1.01'))[1]>=I('1.065')[0])throw Error('raw cap angular multiplier margin lost');
 const north=add(mul(I('.144'),add(U,scale(I('5.596'),8))),scale(I('2.405'),8));
 const south=add(mul(I('.227'),add(U,scale(I('.046951'),8))),scale(I('.031717'),8));
 if(south[1]>=north[0])throw Error('south translated cap bound is larger');
 const polar=mul(I('1.000016'),north);
 const tails=(width,n)=>mul(exp(scale(width,-(n+1-m))),sqrt(add(U,exp(scale(width,-4*m)))));
 const rows=[];
 for(const n of [497,781,978,1119,1574,2048,4096]){
  const bare=mul(tails(strip,n),sum(C,E,div(V,I(3*(n+1))))),bubble=mul(tails(s,n),sc),cap=mul(tails(capStrip,n),polar),
    total=sum(bare,bubble,cap),oneLoss=scale(total,1+3*(n+1));
  rows.push({n,bare:hi(bare),bubble:hi(bubble),bothCaps:hi(cap),complete:hi(total),oneLoss:hi(oneLoss),product:hi(mul(total,oneLoss))});
 }
 return {realToComplexCoercivityRatio:lo(cc),complexRadialLower:lo(der),translatedMeridionalInverse:hi(div(U,der)),weightedMixedSquared:hi(M),
  sourceToNodal:hi(fromZ),lowMeridionalDual:hi(low),commonLowCorrection:hi(sc),capStrip:'.05',directedPhysicalStrip:'.017',rows};
}
console.log(JSON.stringify(priceCorrelatedPhysicalTail(),null,2));
