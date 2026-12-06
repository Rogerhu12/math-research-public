import {I,U,add,sub,mul,div,sq,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function extendedPositivePhaseWindow(){
 const n=I('.0000009'),w2=div(U,sq(I('.998'))),g=I('.312483'),a=I('1.1070'),b=I('10.450');
 const delta=mul(n,g),stretch=exp(scale(delta,2)),W2=mul(w2,stretch),D2=mul(b,w2),A=mul(add(sq(I('1.512')),sq(I('.513'))),stretch),
 k=add(mul(sq(I('.998')),w2),mul(n,D2));
 const G2=mul(I('2.45'),add(mul(scale(W2,4),sq(g)),add(mul(mul(scale(k,6),A),sq(g)),mul(mul(scale(A,6),g),D2))));
 const slope=sub(I('.198888282'),mul(sub(n,I('.00000035')),G2)),cmax=sub(div(mul(n,slope),I(4)),I('.000000000001225')),
 physicalR=I('.00000004465'),nu=div(scale(add(physicalR,I('.000000000001225')),4),slope),
 price=[physicalR,mul(nu,g),mul(nu,a),mul(nu,b)],maxP=price.reduce((x,y)=>x[1]>y[1]?x:y),
 Klo=div(sub(sq(I('.998')),mul(n,b)),stretch);
 if(cmax[0]<=physicalR[1]||maxP[1]>=I('.00001')[0]||Klo[0]<=I('.99')[1])throw Error('phase or augmented neighborhood');
 const smaller=div(sub(mul(I('.00000035'),I('.198888282')),scale(I('.000000000001225'),4)),I(4));
 return{localTime:[-2.5,-.05],maxAbsSecondSignedMeanDerivative:toFloat(G2)[1],minAbsFirstSignedMeanDerivative:toFloat(slope)[0],
  fullMetricWindow:toFloat(n)[1],meanCompensatedRadius:toFloat(cmax)[0],smallMetricWindowCompensatedRadius:toFloat(smaller)[0],
  usePhysicalRadius:toFloat(physicalR)[1],positiveCurvatureLower:toFloat(Klo)[0],maxAbsCompensatingMetricParameter:toFloat(nu)[1],
  initialScalarAndThreeMetricPrices:price.map(p=>toFloat(p)[1]),remainingFrozenReferenceEpsilon:toFloat(sub(I('.00001'),maxP))[0],
  normalizedEvenGateAtOutputSlope0848:toFloat(mul(mul(physicalR,I('.6659933')),I('.848')))[0],
  solePhysicalPhaseGateAtOutputSlope0848:toFloat(mul(I('.00001'),mul(I('.6659933'),I('.848'))))[0]};}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-expanded-physical-mean-phase-window.mjs'))console.log(JSON.stringify(extendedPositivePhaseWindow(),null,2));
