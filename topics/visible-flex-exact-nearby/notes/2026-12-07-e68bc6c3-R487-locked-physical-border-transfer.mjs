import {I,U,Z,fromFloat,add,sub,mul,div,sq,sqrt,scale,exp,neg,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pr=(...x)=>x.reduce(mul,U),sum=(...x)=>x.reduce(add,Z),up=x=>toFloat(x)[1];
export function finishLocked(price,{scalar='.00000002394898673',auxiliary='.00000000002722',frozenProfile=false}={}){
 const c=I(scalar),kap=frozenProfile?Z:I(auxiliary),radius=I('.04'),fac=div(c,sub(radius,c)),Dcap=I('.226279'),Mcap=I('.776'),W=I('.631575'),rS=div(U,pr(sub(U,div(scale(radius,2),W)),sqrt(sub(U,div(scale(radius,2),W))))),dlo=I('2.07'),dhi=I('2.14'),wr=I('.000341'),u=I('.9997'),etaMultiplier=I('1.234');
 let k=Z;for(let j=1;j<=7;j++){const n=I(3*j),o=sqrt(add(U,sq(n)));let w=U;for(let h=0;h<j;h++)w=mul(w,I('1.01'));k=add(k,pr(I(2),sq(pr(w,n,sub(n,u))),div(U,o)));}k=sqrt(k);
 const hC=div(wr,dlo),Jdev=add(scale(add(pr(I('.0431'),k),pr(I('.00027'),hC)),1,3),div(add(pr(I('.0141'),k),pr(I('1.001'),hC)),u)),J=sqrt(I(21)),raw=mul(rS,add(mul(Dcap,add(J,Jdev)),mul(Mcap,J))),capOp=pr(I('1.000016'),fac,raw),
  // Homothety column on the north. These generous full-complex absolute bounds
  // depend only on the actual entire R484 input, never an artificial m-cut input.
  rho=I('.007'),ww=I('.00974'),tv=I('.0013'),fullv=I('2.253'),ddv=div(fullv,sq(dlo)),vn=I('.000000009'),
  pout=sum(div(mul(ww,add(ww,pr(dhi,rho,I('1.004')))),u),vn,scale(pr(ww,rho,dhi,I('.00014')),1,3)),
  jout=sum(vn,pr(ww,rho,dhi,add(scale(sum(mul(I('.0431'),tv),mul(I('.00027'),ddv)),1,3),div(add(mul(I('.0141'),tv),mul(I('1.001'),ddv)),u)))),
  hcol=scale(pr(I(2),etaMultiplier,Dcap,rS,add(pout,jout),fac,I('1.000008')),1,16),
  C=I('.388'),yT=scale(div(I('4.01'),C),1),yA=div(add(mul(I('4.01'),I(3900)),I(802)),C),drift=pr(kap,I('1.00001'),add(I(100),add(mul(yT,I('1.002')),yA))),
  metricExtra=scale(pr(kap,I('1.00001'),sqrt(I('11.97')),I(12),I('1.234'),I(7)),1,16),
  field=sum(fromFloat(price.fieldBlock),drift,capOp),eta=sum(fromFloat(price.amplitudeColumn),metricExtra,hcol),kw=fromFloat(price.multiplierColumn),whole=sqrt(sum(sq(field),sq(eta),sq(kw)));
 const inv=[I('4678.08'),I('3086.18')].map(x=>up(div(x,sub(U,mul(x,whole)))));
 return {inputModeAtMost:7,normalizedAngularTraceGain:up(k),completeComplexNormalDerivativeRemainder:up(Jdev),complexRawOperatorUpper:up(raw),realTwoCapPerturbation:up(capOp),northEtaColumnChange:up(hcol),augmentedFirstOrder:up(drift),metricAuxiliary:up(metricExtra),field:up(field),eta:up(eta),kw:up(kw),totalOperatorPerturbation:up(whole),lockedFullRadialInverse:inv};
}

import { lockedBulkTransfer } from './2026-12-07-e68bc6c3-R487-locked-physical-bulk-transfer.mjs';
if (import.meta.url === `file://${process.argv[1]}`) {
  const annular = lockedBulkTransfer();
  console.log(JSON.stringify({ annular, full: finishLocked(annular) }, null, 2));
}
