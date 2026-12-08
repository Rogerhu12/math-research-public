/* New true labels from the common fixed-anchor label strip; no finite KAM head is replayed. */
import{readFileSync,writeFileSync}from'node:fs';
import{createHash}from'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pins={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-08-e68bc6c3-R605-common-nonlinear-foot-domain-receipt.json": "14145822e1fb1cff22c7d24a94509a10cf0839a4",
  "../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md": "c4f47ae11a71642e03d50b6138b0fc01d4d1ccd6",
  "../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md": "e2c7337cb434eb5a4ce1a734ba5993fca8170bc9"
};
for(const[p,sha]of Object.entries(pins)){const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(p);}
function analyticLabelRecoveryPrices(A,flow){
 const{I,U,Z,add,sub,mul,div,sq,exp,toFloat}=A;
 const q=x=>x.q160.map(BigInt), dual=x=>({decimal:toFloat(x),q160:x.map(String)});
 const M=mul(I('1.042496'),I('1.138')), wide=I('.0035'),physical=I('.00039'),
 realMin=div(mul(I('.87443078'),I('.739814705')),I('.919527625130')),
 ratio=div(physical,wide),mCalc=sub(realMin,div(mul(M,sq(ratio)),sub(U,sq(ratio)))),m=I('.688'),
 R=I('.00026'),D=I('.00001'),r0=I('.00021'),r1=I('.00023'),rho=I('.00019'),
 baseX=div(mul(mul(I('2.633590007'),I('2.57')),R),m),
 rootWeights=flow.rootWeight.map(x=>mul(q(x),M)),
 snFee=div(I('.01'),m),snLower=I('.985'),snUpper=I('1.015'),
 reserve=sub(sub(R,D),r1),future=add(U,div(D,reserve)),terminal=mul(snUpper,future),
 pullback=add(div(rho,snLower),D),
 sigma=div(rho,I(4)),epsilon=I('2e-13'),C=I('11.56'),c0=I('6.68'),
 Q=div(mul(I(8),mul(C,epsilon)),sq(sigma)),
 ds=div(Q,mul(I(8),sub(U,Q))),derivative=exp(ds),
 cost=add(mul(I(2),sigma),add(div(mul(I(2),mul(sq(sigma),Q)),mul(I(8),C)),mul(I(2),mul(div(c0,mul(I(8),C)),mul(Q,sigma))))),
 remaining=sub(rho,cost),labelRadius=div(remaining,derivative),
 shiftSum=mul(I(2),mul(div(c0,mul(I(8),C)),mul(Q,sigma))),
 normalizedShift=mul(I(2),shiftSum),
 newPhysicalDerivativeIncrement=add(I('.0085'),mul(sub(derivative,U),add(M,I('.0085'))));
 const northPhysicalRadius=I('.000079'),southReferenceRadius=I('.00008'),southPhysicalRadius=I('.000022'),
 northConjugacyInput=mul(add(M,I('.01')),northPhysicalRadius),
 southConjugacyInput=mul(snUpper,add(southReferenceRadius,D)),
 southReferenceInput=mul(mul(M,q(flow.geometry.baseSouthNorthDerivative)),southPhysicalRadius);
 const gates=[
 [mCalc[0]>m[1],'physical inverse derivative'],
 [mul(I('1.138'),wide)[1]<I('.00401975552')[0],'original h domain'],
 [R[1]<mul(m,physical)[0],'reference label inverse'],
 [baseX[1]<I('.0027')[0],'base material tube'],
 [rootWeights.every(x=>x[1]<I(22)[0]),'root velocity weights'],
 [snFee[1]<I('.015')[0],'candidate northern label'],
 [terminal[1]<I('1.53')[0],'terminal flow derivative'],
 [pullback[1]<r0[0],'true return pullback'],
 [Q[1]<I('.01')[0]&&epsilon[1]<div(sigma,I(16))[0],'uniform tail starts'],
 [labelRadius[0]>I('.0000948')[1],'recovered analytic radius'],
 [sub(U,ds)[0]>I('.9989')[1]&&sub(derivative,U)[1]<I('.0011')[0],'recovered derivative'],
 [newPhysicalDerivativeIncrement[1]<I('.01')[0],'northern label reenters radius'],
 [northConjugacyInput[1]<I('.0000948')[0]&&southConjugacyInput[1]<I('.0000948')[0]&&southReferenceInput[1]<southReferenceRadius[0],'both new label domains']
 ];
 for(const [ok,label]of gates)if(!ok)throw Error(label);
 const out={wideDerivative: M,realDerivativeLower:realMin,complexDerivativeLower:mCalc,referenceInversePhysicalWidth:div(R,m),baseMaterialWidth:baseX,
 candidateLabelDerivativeFee:snFee,futureFlowReserve:reserve,futureFlowDerivative:future,terminalFlowDerivative:terminal,returnPullbackWidth:pullback,
 tailScalar:Q,tailDerivativeSum:ds,maximumDerivative:derivative,minimumRealDerivative:sub(U,ds),widthCost:cost,remainingRadius:remaining,actualConjugacyRadius:labelRadius,
 normalizedConjugacyValue:normalizedShift,physicalNorthLabelDerivativeIncrement:newPhysicalDerivativeIncrement,northConjugacyInput,southConjugacyInput,southReferenceInput};
 return{radii:{reference:'.00026',displacement:'.00001',response:'.00021',largerResponse:'.00023',return:'.00019',KAMloss:'.0000475',newNorthPhysicalX:'.000079',newSouthReference:'.00008',newSouthPhysicalX:'.000022'},maximumReturnError:'2e-13',
 prices:Object.fromEntries(Object.entries(out).map(([k,v])=>[k,dual(v)])),rootVelocityWeights:rootWeights.map(dual),
 response:'V_i <= K_i + 1.53 A_i; H_ij <= 1.53 A_ij + (A_i V_j+A_j V_i)/.00002',
 normalization:'h(0)=0; mean-zero elementary corrections, then one real translation',gates:gates.map(x=>x[1]),
 assumptions:['all R603/R605 true-field and root seven-jet gates','the post-control true return has exact rotation alpha','weighted displacement <=1e-5','true two-foot difference <=2e-13 on the full common reference southern label strip','candidate northern derivative increment <=.01; <=.0085 for returning to the .01 ball']};
}
const flow=JSON.parse(readFileSync(new URL('2026-12-08-e68bc6c3-R605-common-nonlinear-foot-domain-receipt.json',import.meta.url),'utf8'));
const out=analyticLabelRecoveryPrices(A,flow);
const text=JSON.stringify({pins,...out},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
