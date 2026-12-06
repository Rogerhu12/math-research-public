import {I,U,Z,add,sub,mul,div,sq,exp,log,scale,min,max,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const bound=x=>[x,x],up=x=>x[1],lo=x=>x[0],times=(a,b)=>mul(bound(a),bound(b))[1],over=(a,b)=>div(bound(a),bound(b))[1],
 h=[['.000025','1.567708','1.960752'],['.00005','1.911621','1.493931'],['.0001','2.509558','2.035575'],['.0002','2.451152','3.458446'],['.0004','1.664558','3.180350'],['.0008','1.541710','1.738578'],['.0016','1.606813','1.935080'],['1/312','2.110001','1.413533']].map(([label,a,b])=>{const w=label==='1/312'?div(U,I(312)):I(label);return {w,C:[div(I(a),w),div(I(b),sq(w))]};});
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
function composeRealJet(old,d1,d2,d3){
 const [a,b,c]=old,one=U[0],a2=times(a,a);
 old[0]=times(one+d1,a);old[1]=times(d2,a2)+times(one+d1,b);
 old[2]=times(d3,times(a2,a))+3n*times(d2,times(a,b))+times(one+d1,c);
}
export function optimizeLockedLabelPrices({radius,centeredComplex,centeredReal,directComplex,coarse=80}){
 const r=I(radius)[0],e0=min(I(directComplex)[1],I(centeredComplex)[1]+I(centeredReal)[1]),c0=min(I(centeredComplex)[1],e0);
 if(r<=0n||!Number.isSafeInteger(coarse)||coarse<32)throw Error('input chart / loss selection');
 function price(s0){
  let s=s0,E=e0,C=c0,eReal=min(e0,2n*I(centeredReal)[1]),S=0n,doSum=0n,diSum=0n,maxPrime=0n,paid0=null;
  const realOutput=[U[0],0n,0n],realInput=[U[0],0n,0n];let outputRealLoss=0n,inputRealLoss=0n;
  for(let j=0;j<16;j++){
   if(r-S<=s[1])return null;
   // The complex modulus of every real sine/cosine is at most cosh of the imaginary argument.
   const reflected=sub(scale(bound(r-S),2),s),pair=j=>(sums(s,j)+sums(reflected,j)+1n)>>1n;
   const C0=pair(0),C1=pair(1),z=times(C0,C),d=times(C1,C),k=times(d,U[1]+over(E,s[0]));if(k>=I('.7')[0])return null;
   const R=r-S,half=bound(R>>1n),rest=R-half[1],zr=times(sums(bound(R),1),C),
    zh=times((sums(half,1)+sums(sub(scale(bound(R),2),half),1)+1n)>>1n,C),
    z2=over(zh,rest),z3=2n*over(z2,rest),dv=over(C,R),d2=2n*over(dv,R),d3=3n*over(d2,R),
    f=U[0]+dv,kr=times(zr,f),f2=times(f,f),k2=times(z2,f2)+times(zr,d2),
    k3=times(z3,times(f,f2))+3n*times(z2,times(f,d2))+times(zr,d3);
   composeRealJet(realOutput,zr,z2,z3);composeRealJet(realInput,kr,k2,k3);
   outputRealLoss+=zr;inputRealLoss+=kr;
   const loss=s[1]+E+z+1n;if(j===0)paid0={sigma:toFloat(s)[0],zeroMeanDerivative:toFloat(bound(d))[1]};
   S+=loss;doSum+=d;diSum+=k;maxPrime=max(maxPrime,k);C=times(d,E);const remReal=times(zr,eReal);E=C+remReal;eReal=2n*remReal;
   if(j>0&&E<I('1e-28')[0]){
    const sn=scale(s,1,2),qn=div(mul(I('184.831328'),bound(E)),sq(sn))[1];if(qn>=I('.01')[0])return null;
    // From here the R509 universal schedule costs at most 5 sigma_next / 2.
    S+=scale(sn,5,2)[1];const qsum=over(qn,U[0]-qn),a=over(qsum,I(8)[0]),b=times(a,I('1.04329')[1]);
    if(S>=r)return null;
    const w=div(bound(r-S),exp(bound(b)))[0];
    for(const [jets,fee] of [[realOutput,a],[realInput,b]]){const z=exp(bound(fee))[1]-U[0],h2=over(z,w);composeRealJet(jets,z,h2,2n*over(h2,w));}
    outputRealLoss+=a;inputRealLoss+=b;doSum+=a;diSum+=b;break;
   }
   s=scale(s,1,2);if(j===15)return null;
  }
  const maxSum=max(doSum,diSum),infl=exp(bound(maxSum))[1],radiusFinal=div(bound(r-S),bound(infl))[0];if(radiusFinal<=0n||doSum>=U[0]||diSum>=U[0])return null;
  const eA=exp(bound(doSum))[1]-U[0],eB=exp(bound(diSum))[1]-U[0],
   der=(e,jets)=>({complexDistanceFromOne:toFloat(bound(e))[1],realFirstDerivativeUpper:toFloat(bound(jets[0]))[1],
    realSecondDerivative:toFloat(bound(min(jets[1],over(e,radiusFinal))))[1],realThirdDerivative:toFloat(bound(min(jets[2],2n*over(over(e,radiusFinal),radiusFinal))))[1]});
  return {score:radiusFinal,r:{admittedLabelStrip:toFloat(bound(radiusFinal))[0],sumOfAllStripLosses:toFloat(bound(S))[1],
   firstStep:paid0,outputDerivativeLower:toFloat(bound(U[0]-outputRealLoss))[0],inputDerivativeLower:toFloat(bound(U[0]-inputRealLoss))[0],
   output:der(eA,realOutput),input:der(eB,realInput),maximumInputStepDerivativeLoss:toFloat(bound(maxPrime))[1]}};
 }
 let best=null;for(let i=1;i<=coarse;i++){const s=scale(bound(r),i,2*coarse+1);const result=price(s);if(result&&(!best||best.score<result.score))best=result;}
 return {completeScan:true,initialRadius:radius,initialDirectComplex:directComplex,initialCenteredComplex:centeredComplex,initialCenteredReal:centeredReal,
  realLockRequired:true,admissible:!!best,best:best?.r??null};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-locked-label-real-complex-prices.mjs')){
 if(process.argv.length<6)throw Error('pass actual radius, centered complex error, centered real error, direct complex error');
 console.log(JSON.stringify(optimizeLockedLabelPrices({radius:process.argv[2],centeredComplex:process.argv[3],centeredReal:process.argv[4],directComplex:process.argv[5]}),null,2));
}
