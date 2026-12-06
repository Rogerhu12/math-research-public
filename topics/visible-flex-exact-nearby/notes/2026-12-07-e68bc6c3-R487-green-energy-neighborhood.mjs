/* Actual-neighborhood transfer for the complete-cylinder energy test.
 * No small Beltrami norm or pointwise Green gradient is assumed.
 */
import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function certifyGreenEnergyNeighborhood(harmonic){
 const e=I('.00002'),vlo=I('1.17482'),vhi=I('4.42424'),wlo=I('.63157593'),
  g=sqrt(add(sq(I('1.511')),sq(I('.512')))),
  dg=add(mul(g,div(sub(exp(e),U),e)),mul(exp(e),sqrt(I(2)))),
  dn=add(I(2),add(mul(mul(I(2),g),dg),mul(sq(dg),e))),
  vn=sub(vlo,mul(I(2),e)),wn=sub(wlo,mul(dn,e)),
  rn=div(U,sqrt(mul(vn,wn))),
  ratio=div(U,sqrt(mul(sub(U,div(mul(I(2),e),vlo)),sub(U,div(mul(dn,e),wlo))))),
  dr=div(sub(ratio,U),e),
  cp=add(mul(rn,dn),mul(dr,sqrt(div(vhi,wlo)))),
  cs=mul(I('2.15'),cp);
 if(cs[1]>=I(87)[0])throw Error('conductivity price exceeds declared bound');
 const f=harmonic,sigma=I(.002),sides=[];
 for(const side of ['south','north']){
  const k=side==='south'?0:f.time.length-2,dt=sub(I(f.time[k+1]),I(f.time[k]));
  if(dt[0]<=scale(sigma,2)[1])throw Error('endpoint convolution reaches another FE knot');
  let st=Z,sa=Z;
  for(let j=0;j<=f.degree;j++){
   const p=div(sub(I(f.H[k+1][j]),I(f.H[k][j])),dt),d=sub(p,I(j?0:1));
   st=add(st,[abs(d),abs(d)]);
   if(j)sa=add(sa,scale([abs(p),abs(p)],3*j));
  }
  sides.push({side,tau:scale(st,1,2),theta:mul(mul(sigma,I(109395)),div(sa,I(1179648)))});
 }
 let en=Z;
 for(const s of sides)en=add(en,mul(mul(I('1.001'),sigma),add(sq(s.tau),sq(s.theta))));
 const cap=sqrt(en);
 if(cap[1]>=I('.000001063')[0])throw Error('C9 endpoint price exceeds declared bound');
 return{
  status:'directed neighborhood conductivity and actual exterior C9 comparison',
  maxTotalRadius:toFloat(e),gradientBase:toFloat(g),gradientIncrementPerRadius:toFloat(dg),
  numeratorAndWIncrementPerRadius:toFloat(dn),newVLower:toFloat(vn),newWLower:toFloat(wn),
  inverseSqrtIncrementPerRadius:toFloat(dr),
  physicalConductivityIncrementPerRadius:toFloat(cp),scaledConductivityIncrementPerRadius:toFloat(cs),
  declaredScaledConductivityIncrementPerRadius:87,
  frozenHarmonicBlob:'06884e98284f039250d88d3af7ae484ebe5567e4',
  smoothing:.002,capComparisonConductivityUpper:1.001,
  capC9Comparison:sides.map(s=>({side:s.side,tauDerivativeDifference:toFloat(s.tau),thetaDerivativeDifference:toFloat(s.theta)})),
  fullC9ExteriorEnergyUpper:toFloat(cap)[1],
  scope:'matrix transfer and C9 endpoint comparison only; actual Green trial fluxes must come from their completed receipt'
 };
}

export function boundGreenEnergyFromReceipt(base,{epsilon='.00001',constantRadius='.00000001',endTime=11.969690529955187,polarFluxEnergy='.000289'}={}){
 const e=add(I(epsilon),I(constantRadius));
 if(e[1]>I('.00002')[0])throw Error('actual total neighborhood exceeds certificate');
 for(const x of [base.conductivityOperatorUpper,...base.radialScaleRange,base.fullRsWienerUpper,base.fullRtWienerUpper,base.trialBounds.maxH,base.trialBounds.maxMeanDerivativeCorrection])
  if(!Number.isFinite(x)||x<0)throw Error('missing certified final-field input');
 if(base.radialScaleRange[0]<.84||base.radialScaleRange[1]>2.15)throw Error('coordinate scale outside proved range');
 const da=mul(I(87),e),L=add(I(base.conductivityOperatorUpper),da),
  factor=sqrt(div(mul(L,I(endTime)),I(base.radialScaleRange[0]))),
  rs=I(base.fullRsWienerUpper),rt=I(base.fullRtWienerUpper),
  flux=add(sqrt(add(sq(rs),sq(rt))),mul(da,I(base.trialBounds.maxH))),
  dt=mul(I(base.radialScaleRange[1]),add(I('.014723707'),I(base.trialBounds.maxMeanDerivativeCorrection))),
  dh=sqrt(add(sq(dt),sq(I('.001245899')))),
  eFlux=add(mul(factor,flux),I(polarFluxEnergy)),
  eFrozen=add(mul(factor,dh),I('.000001063')),
  total=add(eFlux,eFrozen);
 return{status:'whole-cylinder energy price transferred to the actual joint neighborhood',
  totalRadius:toFloat(e),conductivityIncrement:toFloat(da),neighborhoodConductivityUpper:toFloat(L),
  annularVolumeFactor:toFloat(factor),trueGreenToTrialEnergyUpper:toFloat(eFlux),
  trialToFrozenC9EnergyUpper:toFloat(eFrozen),wholeGreenToFrozenC9EnergyUpper:toFloat(total),
  scope:'requires actual closed caps in the proved R484 domain and the R501 joint ball; does not construct the nonlinear zero'};
}
