import {I,U,Z,add,sub,mul,div,sq,exp,log,scale,min,max,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const bound=x=>[x,x],up=x=>x[1],lo=x=>x[0],times=(a,b)=>mul(bound(a),bound(b))[1],over=(a,b)=>div(bound(a),bound(b))[1],
 h=[['.000025','1.567708','1.960752'],['.00005','1.911621','1.493931'],['.0001','2.509558','2.035575'],['.0002','2.451152','3.458446']].map(([w,a,b])=>({w:I(w),C:[div(I(a),I(w)),div(I(b),sq(I(w)))]}));
function sums(s,j){
 const uniform=div(j?I('23.103916'):I('13.339052'),j?sq(s):s);let hi=uniform[1];
 for(const z of h)if(s[0]>=z.w[1])hi=min(hi,z.C[j][1]);
 // Each complete squared exponential sum, hence also its positive square root, is log convex.
 for(let i=1;i<h.length;i++)if(s[0]>=h[i-1].w[1]&&s[1]<=h[i].w[0]){
   const t=div(sub(s,h[i-1].w),sub(h[i].w,h[i-1].w)),b=exp(add(mul(sub(U,t),log(h[i-1].C[j])),mul(t,log(h[i].C[j]))));
   hi=min(hi,b[1]);
 }
 return hi;
}
export function optimizeLockedLabelPrices({radius,centeredComplex,centeredReal,directComplex,coarse=80}){
 const r=I(radius)[0],e0=min(I(directComplex)[1],I(centeredComplex)[1]+I(centeredReal)[1]),c0=min(I(centeredComplex)[1],e0);
 if(r<=0n||!Number.isSafeInteger(coarse)||coarse<32)throw Error('input chart / loss selection');
 function price(s0){
  let s=s0,E=e0,C=c0,S=0n,doSum=0n,diSum=0n,maxPrime=0n,paid0=null;
  for(let j=0;j<16;j++){
   const C0=sums(s,0),C1=sums(s,1),z=times(C0,C),d=times(C1,C),k=times(d,U[1]+over(E,s[0]));if(k>=I('.7')[0])return null;
   const loss=s[1]+E+z+1n;if(j===0)paid0={sigma:toFloat(s)[0],zeroMeanDerivative:toFloat(bound(d))[1]};
   S+=loss;doSum+=d;diSum+=k;maxPrime=max(maxPrime,k);E=2n*times(d,E);C=E;
   if(j>0&&E<I('1e-28')[0]){
    const sn=scale(s,1,2),qn=div(mul(I('184.831328'),bound(E)),sq(sn))[1];if(qn>=I('.01')[0])return null;
    // From here the R509 universal schedule costs at most 5 sigma_next / 2.
    S+=scale(sn,5,2)[1];const qsum=over(qn,U[0]-qn);doSum+=over(qsum,I(8)[0]);diSum+=times(over(qsum,I(8)[0]),I('1.04329')[1]);break;
   }
   s=scale(s,1,2);if(j===15)return null;
  }
  const maxSum=max(doSum,diSum),infl=exp(bound(maxSum))[1],radiusFinal=div(bound(r-S),bound(infl))[0];if(radiusFinal<=0n||doSum>=U[0]||diSum>=U[0])return null;
  const eA=exp(bound(doSum))[1]-U[0],eB=exp(bound(diSum))[1]-U[0],
   der=e=>({complexDistanceFromOne:toFloat(bound(e))[1],realSecondDerivative:toFloat(div(bound(e),bound(radiusFinal)))[1],realThirdDerivative:toFloat(scale(div(bound(e),sq(bound(radiusFinal))),2))[1]});
  return {score:radiusFinal,r:{admittedLabelStrip:toFloat(bound(radiusFinal))[0],sumOfAllStripLosses:toFloat(bound(S))[1],
   firstStep:paid0,outputDerivativeLower:toFloat(bound(U[0]-doSum))[0],inputDerivativeLower:toFloat(bound(U[0]-diSum))[0],
   output:der(eA),input:der(eB),maximumInputStepDerivativeLoss:toFloat(bound(maxPrime))[1]}};
 }
 let best=null;for(let i=1;i<=coarse;i++){const s=scale(bound(r),i,2*coarse+1);const result=price(s);if(result&&(!best||best.score<result.score))best=result;}
 return {completeScan:true,initialRadius:radius,initialDirectComplex:directComplex,initialCenteredComplex:centeredComplex,initialCenteredReal:centeredReal,
  realLockRequired:true,admissible:!!best,best:best?.r??null};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-locked-label-actual-strip-prices.mjs')){
 if(process.argv.length<6)throw Error('pass actual radius, centered complex error, centered real error, direct complex error');
 console.log(JSON.stringify(optimizeLockedLabelPrices({radius:process.argv[2],centeredComplex:process.argv[3],centeredReal:process.argv[4],directComplex:process.argv[5]}),null,2));
}
