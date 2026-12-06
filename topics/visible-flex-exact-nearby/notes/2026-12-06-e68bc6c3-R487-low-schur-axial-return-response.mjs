import {I,U,add,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function axialPhaseResponseBudget(){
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
 const dAnn=add(curve,spin[0]),t=I('3.12'),maxc=I('26.8'),omega=I('.63234425828'),suffix=exp(I('.829237')),eps=mul(r,dAnn);
 const volMixed=div(mul(mul(mul(mul(suffix,t),maxc),I('1.722')),dAnn),omega),volThroughAngular=mul(mul(I('24.582827'),sqrt(I('1.56'))),eps),L2=add(volMixed,volThroughAngular);
 const volumePoint=div(mul(mul(suffix,t),add(mul(I('190'),eps),mul(mul(maxc,I('1.722')),dAnn))),omega),g=div(eps,omega);
 const twoEnds=mul(add(U,suffix),g),rawL2=add(L2,twoEnds),rawPoint=add(volumePoint,twoEnds);
 const normalization=I('4.20525946');
 return Object.fromEntries(Object.entries({dAnn,suffix,baseCoboundary:g,twoEnds,rawL2,rawL2PerCenter:div(rawL2,normalization),rawPoint,rawPointPerCenter:div(rawPoint,normalization),pointwiseRegular:volumePoint,pointwiseRegularPerCenter:div(volumePoint,normalization),trueAngularPart:volThroughAngular,remainingTangentPart:volMixed,wholeRegularL2:L2,wholeRegularL2PerUnitCenter:div(L2,normalization)}).map(([k,z])=>[k,toFloat(z)]));}
console.log(JSON.stringify(axialPhaseResponseBudget(),null,2));
