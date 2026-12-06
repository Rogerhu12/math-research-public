/** Reprice the completed original transport certificate without integrating the ODE again.
 * The only enlarged material defect is quadratic in the physical additive constant.
 * Input decimal upper budgets are the outward binary64 ends produced by the directed codes.
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {optimizeLockedLabelPrices} from './2026-12-06-e68bc6c3-amplitude-locked-label-real-complex-prices.mjs';
import {lowerPhysicalQ128} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const {ONE,I,as,cd,fd,absTop,min,max,upper,ex}=pairedFieldPrimitives();
const prod=(a,b)=>cd(a*b,ONE),lo=lowerPhysicalQ128,top=x=>as(x)[1],bot=x=>as(x)[0];
const U=x=>I(x)[1];
function finiteLabel(coefficients,height){
 let dev=0n,second=0n;
 for(let j=1;j<=coefficients.length;j++){
  const n=BigInt(j), fee=prod(3n*n*absTop(as(coefficients[j-1])),ex([n*height,n*height])[1]);
  dev+=fee;second+=n*fee;
 }
 return {min:ONE-dev,max:ONE+dev,dev,second};
}
export function extendedPhysicalClock(weighted,real=null){
 if(!weighted.complete||!weighted.transport||!weighted.phase)throw Error('whole physical parameter transport required');
 if(real&&(!real.complete||real.stateSha256!==weighted.stateSha256||real.timesSha256!==weighted.timesSha256))
  throw Error('complete common physical clock required for the optional real comparison');
 const T=weighted.transport,P=T.physicalConstant,Q=weighted.phase,b=I(T.radius)[0], extent=U('0.0000001'),a=absTop(as(Q.finalPhysicalC));
 if(a>U('.00000001'))throw Error('finite center is outside the original certified interval');
 const E0=top(Q.baseResidual), E1=top(Q.linearParameterResidual), E2=prod(U('1.000000091'),top(Q.quadraticParameterResidual));
 let delta=top(Q.halfWidth);
 const cr=real?.result??real?.certificate??real;
 if(real){
  if(!Number.isFinite(cr.physicalConstantHalfWidth))throw Error('missing real lock half-width at c=0');
  delta=min(delta,a+top(cr.physicalConstantHalfWidth));
 }
 const baseClockLower=bot(Q.clockFiniteDerivativeLower)-prod(U('.00000000000002'),absTop(as(Q.clockFiniteDerivativeLower)))-U('.000000000000000000000000000001');
 const range=a+delta;
 if(range>extent)return {bracket:false,required:upper(range),allowed:upper(extent)};
 const tangent=top(P.value), dy=top(P.angularDerivative), maxDY=top(T.derivativeUpper)+prod(range,dy),m=bot(T.realDerivativeLower)-prod(range,dy);
 const wide=E0+prod(range,E1)+prod(prod(range,range),E2),
  H=finiteLabel(Q.physicalOutputLabel,prod(b,maxDY)+U('.0000001')),Hr=finiteLabel(Q.physicalOutputLabel,0n);
 if(wide>U('.0000001')||m<=0n||H.min<=0n)return {bracket:true,priced:false,wide:upper(wide),materialSlopeLower:lo(m)};
 // Rebounding Z_osc alone by ||Z|| is valid, but avoid inflating the previously separated estimate.
 // The old E1 includes H'_old-1 times ||Z||. Our entire extra bound needs only exp(n*DeltaHeight)-1.
 // Q refers to the original full +-1e-8 E1 calculation.
 const heightChange=prod(b,prod(max(0n,range-I('.00000001')[0]),dy)),n=BigInt(Q.physicalOutputLabel.length),
  factor=ex([0n,n*heightChange])[1]-ONE,
  e1=top(Q.nonconstantE1)+prod(prod(H.dev,factor),tangent),e1r=top(Q.realNonconstantE1),
  e2=(prod(H.second,prod(tangent,tangent))+1n)/2n,e2r=(prod(Hr.second,prod(tangent,tangent))+1n)/2n,
  e0=top(Q.uncenteredE0),e0r=top(Q.realE0),d2=prod(delta,delta),
  nc=e0+prod(delta,e1)+prod(d2,e2)+prod(H.max,wide),
  nr=e0r+prod(delta,e1r)+prod(d2,e2r)+prod(Hr.max,wide),
  change=prod(H.max,prod(delta,tangent)+wide),direct=e0+change,
  corridor=fd(m*b,ONE)-wide-prod(delta,tangent),
  r0=min(fd(baseClockLower*b,ONE),fd(H.min*corridor,ONE)-e0)-U('.00000000000001');
 // The margin can be spent on the first three true input-clock derivatives after the KAM step.
 const margin=max(U('.0000001'),8n*change),rTrue=r0-margin;
 if(rTrue<=0n)return{bracket:true,priced:false,trueClockPreimageStrip:lo(rTrue)};
 const prices={radius:String(lo(rTrue)),centeredComplex:String(upper(nc)),centeredReal:String(upper(nr)),directComplex:String(upper(direct))};
 return {bracket:true,priced:true,absoluteC:upper(range),relativeToFittedCenter:upper(delta),physicalCcenter:Q.finalPhysicalC,
  secondMultiplier:'1.000000091',clockChangeInNormalizedU:upper(change),integratedDefect:upper(wide),trueClockPreimageStrip:lo(rTrue),finiteClockDerivativeLower:lo(baseClockLower),
  inputOverFiniteDerivativeLower:lo(ONE-cd(2n*change*ONE,margin)),materialSlopeLower:lo(m),
  outputLabelDerivativeLower:lo(H.min),outputLabelDerivativeUpper:upper(H.max),e0:upper(e0),e1:upper(e1),e2:upper(e2),
  prices,analyticLabels:optimizeLockedLabelPrices(prices)};
}

