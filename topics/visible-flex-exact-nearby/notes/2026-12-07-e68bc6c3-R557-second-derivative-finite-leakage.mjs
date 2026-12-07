import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {currentConformalModel,currentConformalPrice} from './2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs';
import {currentRadialParameters,actualRadialTail} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
// The form and principal inequalities below retain their previously proved terms.
// Only their new exterior cuts are evaluated. The radial finite column uses
// the newly proved second derivative inequality and complete squared H moments.
const formPrice=(()=>{

const power=(x,n,d=1)=>exp(scale(log(x),n,d));
const upper=x=>[x[1],x[1]], maxI=(x,y)=>x[1]>=y[1]?upper(x):upper(y),minI=(x,y)=>x[1]<=y[1]?upper(x):upper(y);
const q128=s=>{const q=BigInt(s)<<32n;return[q,q];},norm128=z=>q128((BigInt(z[1])>-BigInt(z[0])?BigInt(z[1]):-BigInt(z[0])).toString());
function lowDerivative(orders,coeffs,all,K,v){
 const c=scale(v,2,9);let ans=mul(add(sq(I(orders[0])),c),all),best=null;
 for(let i=0;i<orders.length&&orders[i]<K;i++){
  best=best===null?coeffs[i]:minI(best,coeffs[i]);
  const hi=I(Math.min(orders[i+1]??K,K));
  const t=mul(add(sq(hi),c),minI(all,mul(best,power(hi,-2,3))));
  ans=maxI(ans,t);
 }
 return ans;
}
function priceNonlinearFullFormInLabelFourier(whole,principal,Js){
 if(whole.state!==principal.baseState)throw Error('current physical identity mismatch');
 const caps=[
 {side:'south',v:'2.520',m:'.79296',M:'1.56354',B:'20.365',L:'2.948621',gamma:'.05095',q:'1.008',d:'1.94',all:'99.541943'},
 {side:'north',v:'1.297',m:'.88214',M:'1.16503',B:'9.846',L:'1.669122',gamma:'.05120',q:'.921',d:'.939',all:'81.044709'}];
 const two13=power(I(2),1,3),dyA=add(div(I(2),sub(two13,U)),div(U,sub(U,power(I(2),-2,3)))),
  dyB=div(sq(two13),sub(two13,U)),dyadicRow=div(sq(dyA),scale(dyB,4));
 if(dyadicRow[1]>=I('4.5')[0])throw Error('whole dyadic Schur gate');
 const rows=[],constants=[];
 for(let side=0;side<2;side++){
  const c=caps[side],v=I(c.v),m=I(c.m),M=I(c.M),L=I(c.L),a=div(scale(I(c.B),5,6),power(m,2,3)),l1=power(M,4,3),
   Qe=div(power(div(I(c.q),I(3)),2,3),I(c.d)),beta2=power(add(U,scale(v,1,9)),1,3),
   dat=whole.rows.filter(r=>r.side===side),orders=dat.map(r=>r.N),r=principal.sides[side].rootDerivativesPhiQ128,
   M0=norm128(r.difference[0]),M1=scale(norm128(r.difference[1]),1,3),A0=norm128(r.a[0]),D0=norm128(r.d[0]),
   rawCoeffs=dat.map(r=>scale(q128(r.retained.exactScalarMomentCoefficient),2)),
   deltaCoeffs=dat.map(r=>div(scale(q128((BigInt(r.retained.limitingAiryCoefficient)-BigInt(r.retained.exactScalarMomentCoefficient)).toString()),2),M0)),
   mult=mul(power(M0,2,3),power(sqrt(add(scale(sq(M0),2),sq(M1))),1,3)),
   angularAll=add(add(scale(A0,4,5),scale(D0,7,10)),scale(M0,3,10));
  constants.push({side:c.side,QeUpper:toFloat(Qe)[1],M0Upper:toFloat(M0)[1],M1Upper:toFloat(M1)[1],multiplierH13Upper:toFloat(mult)[1],angularWholeUpper:toFloat(angularAll)[1]});
  for(const J of Js){
   const j=I(J),f=mul(power(j,-1,6),L),jlow=power(j,-5,6);let bestRad=null,bestMoment=null,bestAngular=null;
   const choose=(old,x)=>!old||x.total[1]<old.total[1]?x:old;
   for(const K of orders.filter(n=>n>=65536)){
    const k=I(K),ix=orders.indexOf(K),bestOf=x=>x.slice(0,ix+1).reduce(minI),
     hiFactor=mul(beta2,power(add(U,div(add(U,scale(v,1,9)),sq(k))),1,3)),
     radD=lowDerivative(orders,rawCoeffs,I(c.all),K,v),
     radLow=mul(jlow,add(mul(a,sqrt(I(c.all))),mul(l1,sqrt(radD)))),
     radHigh2=mul(sq(f),mul(hiFactor,bestOf(rawCoeffs))),
     rad=mul(mul(Qe,add(U,I(c.gamma))),add(sq(radLow),radHigh2));
    bestRad=choose(bestRad,{K,total:rad,lowSquared:sq(radLow),highSquared:radHigh2});
    const delD=lowDerivative(orders,deltaCoeffs,I('.3'),K,v),delL2=sqrt(I('.3')),delDer=sqrt(delD),
     delLow=mul(jlow,add(mul(a,delL2),mul(l1,delDer))),
     delMLow=mul(jlow,add(mul(mul(a,M0),delL2),mul(l1,add(mul(M1,delL2),mul(M0,delDer))))),
     momentLow=mul(delLow,delMLow),momentHigh=mul(sq(f),mul(mul(hiFactor,bestOf(deltaCoeffs)),mult)),
     moment=mul(Qe,add(momentLow,momentHigh));
    bestMoment=choose(bestMoment,{K,total:moment,low:momentLow,high:momentHigh});
   }
   for(const K of [8192,16384,32768,65536,131072,262144,524288,1048576]){
    const k=I(K),small=power(add(U,div(add(U,scale(v,1,9)),scale(sq(k),4))),1,3),
     ell=mul(jlow,add(a,mul(l1,sqrt(add(sq(k),scale(v,2,9)))))),
     cross=div(mul(mul(sqrt(mul(beta2,small)),I('3.41')),mul(two13,power(k,-2,3))),sqrt(sub(U,power(I(2),-4,3)))),
     high=mul(mul(mul(beta2,small),I('15.345')),power(k,-1,3)),
     loPrice=mul(angularAll,sq(ell)),crossPrice=scale(mul(mul(ell,f),cross),2),hiPrice=mul(sq(f),high),
     total=mul(Qe,add(add(loPrice,crossPrice),hiPrice));
    bestAngular=choose(bestAngular,{K,total,low:loPrice,cross:crossPrice,high:hiPrice});
   }
   const pack=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,typeof v==='number'?v:{Q160:v.map(String),upper:toFloat(v)[1]}]));
   rows.push({side:c.side,J,positiveForm:pack(bestRad),exactMoment:pack(bestMoment),angularRemainder:pack(bestAngular),
    combinedQ160:add(add(bestRad.total,bestMoment.total),bestAngular.total).map(String),
    combinedUpper:toFloat(add(add(bestRad.total,bestMoment.total),bestAngular.total))[1]});
  }
 }
 return {status:'R556 actual nonlinear zero: complete positive-form, exact finite-frequency moment, and angular-kernel remainder in actual label Fourier space; all intermediate modes retained',
  scope:'Includes designed grips through their full raw Poisson factor. Excludes the separate radial impedance-to-Airy and angular principal terms.',
  dyadicRowUpper:toFloat(dyadicRow)[1],constants,rows};
}

return priceNonlinearFullFormInLabelFourier;})();
const radialPrice=(()=>{

const rp=(x,n,d=1)=>exp(scale(log(x),n,d));
const rup=x=>[x[1],x[1]],rlo=x=>[x[0],x[0]],rmax=(x,y)=>x[1]>=y[1]?rup(x):rup(y),rmin=(x,y)=>x[1]<=y[1]?rup(x):rup(y);
function bandBound(c,lower,upper,tail){
 const ends=[0,16,32,64,128,256,512,1024,2048,4096,8192];let ans=Z;
 for(let i=0;i<c.bands.length;i++)if(upper[1]>=I(ends[i])[0]&&lower[0]<=I(ends[i+1])[1])ans=rmax(ans,I(c.bands[i]));
 if(upper[1]>=I(8192)[0])ans=rmax(ans,tail(c,I(8192)));
 ans=rmin(ans,I(c.r));
 if(lower[0]>0n){const candidate=tail(c,rlo(lower));if(candidate)ans=rmin(ans,candidate);}
 return ans;
}
function radialLowPrefixes(c,orders,tail){
 const v=I(c.v),qmin=I(c.qmin),cut=new Set([0,1,2,...orders]);for(let j=3;j<=32;j++)cut.add(j);
 for(let p=5;2**p<orders.at(-1);p++)for(let t=1;t<=32;t++)cut.add(2**p+t*2**p/32);
 const grid=[...cut].filter(j=>j<=orders.at(-1)).sort((a,b)=>a-b),prefix={},blocks=[];let ans=Z,ans2=Z,worst=null;
 for(let i=0;i<grid.length-1;i++){
  const lo=grid[i],hi=grid[i+1],lower=lo<2?Z:scale(rp(I(lo),2,3),2),upper=rp(div(add(scale(sq(I(hi)),9),v),sq(qmin)),1,3),R=bandBound(c,lower,upper,tail),
   price=mul(add(sq(I(hi)),scale(v,2,9)),R);
  if(price[1]>ans[1]){ans=rup(price);worst={lo,hi,rawUpper:toFloat(R)[1],lambdaLower:toFloat(lower)[0],lambdaUpper:toFloat(upper)[1]};}
  ans2=rmax(ans2,mul(sq(add(sq(I(hi)),scale(v,1,9))),R));
  if(orders.includes(hi))prefix[hi]={moment:ans,secondMoment:ans2,worst};
 }
 return {prefix,blocks:grid.length-1};
}
function priceActualRadialInLabelFourier(Js,parameters,tail){
 const orders=[65536,131072,262144,524288,1048576,2097152,4194304,16777216],rows=[],constants=[];
 for(const c of parameters){
  const v=I(c.v),a=div(scale(I(c.B),5,6),rp(I(c.m),2,3)),l1=rp(I(c.M),4,3),
   C=I(c.side==='south'?'7224.063':'4010.974'),
   a2=add(div(scale(C,5,6),rp(I(c.m),2,3)),div(scale(sq(I(c.B)),5,36),rp(I(c.m),5,3))),
   b2=mul(scale(I(c.B),8,3),rp(I(c.M),1,3)),c2=rp(I(c.M),7,3),beta2=rp(add(U,scale(v,1,9)),1,3),
   Qe=div(rp(div(I(c.qmax),I(3)),2,3),I(c.d)),low=radialLowPrefixes(c,orders,tail),coeffs={};
  for(const K of orders){
   const lambda=rlo(scale(rp(I(K),2,3),2));if(mul(lambda,I(c.A))[0]<I(2)[1])throw Error('lambda B monotonicity gate');
   coeffs[K]=mul(tail(c,lambda),rp(I(K),2,3));
  }
  constants.push({side:c.side,blocks:low.blocks,tailCoefficients:orders.map(K=>({K,Q160:coeffs[K].map(String),upper:toFloat(coeffs[K])[1],lowDerivativeSquaredQ160:low.prefix[K].moment.map(String),secondDerivativeMomentQ160:low.prefix[K].secondMoment.map(String),worst:low.prefix[K].worst}))});
  for(const J of Js){
   const j=I(J),f=mul(rp(j,-1,6),I(c.L));let best=null;
   for(const K of orders){
    const ell1=mul(rp(j,-5,6),add(mul(a,sqrt(I(c.r))),mul(l1,sqrt(low.prefix[K].moment)))),
     dd=add(sqrt(low.prefix[K].secondMoment),mul(scale(v,1,9),sqrt(I(c.r)))),
     ell2=mul(rp(j,-11,6),add(add(mul(a2,sqrt(I(c.r))),mul(b2,sqrt(low.prefix[K].moment))),mul(c2,dd))),
     ell=rmin(ell1,ell2),hi=mul(sq(f),mul(mul(beta2,coeffs[K]),rp(add(U,div(add(U,scale(v,1,9)),sq(I(K)))),1,3))),
     total=mul(Qe,add(sq(ell),hi));
    if(!best||total[1]<best.total[1])best={K,total,low:sq(ell),high:hi,derivativeOrder:ell2[1]<ell1[1]?2:1};
   }
   rows.push({side:c.side,J,K:best.K,derivativeOrder:best.derivativeOrder,lowColumnSquaredQ160:best.low.map(String),highColumnSquaredQ160:best.high.map(String),priceQ160:best.total.map(String),upper:toFloat(best.total)[1]});
  }
 }
 return {status:'Same actual R556 nonlinear point: full radial D0-minus-Airy in true label Fourier; every middle spectral order retained',parameters:currentRadialParameters,constants,rows};
}

return priceActualRadialInLabelFourier;})();
const principalPrice=(()=>{


const sum=(...xs)=>xs.reduce(add,Z),pow=(x,n,d=1)=>exp(scale(log(x),n,d));

function currentPrincipalFull(Js){
 const caps=[{side:'south',par:['.79296','1.56354','20.365','7224.063'],v:'2.520'},{side:'north',par:['.88214','1.16503','9.846','4010.974'],v:'1.297'}],rows=[],constants=[];
 const alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)),gammaTail=div(scale(U,5,324),sq(alpha));
 for(const c of caps){
 const [m,M,B,C]=c.par.map(I),v=I(c.v),L0=pow(M,1,3),L1=pow(M,4,3),
  Av=div(scale(B,5,2),mul(sqrt(v),pow(m,2,3))),H1v=sqrt(sum(sq(L0),sq(L1),sq(Av))),
  L23v2=mul(pow(L0,2,3),pow(H1v,4,3)),potential=mul(scale(v,7,27),L23v2),
  A1=div(scale(B,5,6),pow(m,2,3)),H11=sqrt(sum(sq(L0),sq(L1),sq(A1))),L23n2=mul(pow(L0,2,3),pow(H11,4,3)),gamma=add(scale(L23n2,1,4),gammaTail);
 const models=[];for(let d=1;d<=60;d++){const model=currentConformalModel(c.par,(d/2000).toFixed(4));if(model)models.push(model);}
 constants.push({side:c.side,potentialCoefficientQ160:potential.map(String),potentialUpper:toFloat(potential)[1],gammaCoefficientQ160:gamma.map(String),gammaUpper:toFloat(gamma)[1]});
 for(const J of Js){
 let best=null;for(const model of models){const price=currentConformalPrice(model,J);if(!best||price[1]<best.price[1])best={delta:model.delta,price};}
 const p=div(potential,I(J)),g=div(gamma,I(J)),total=sum(best.price,p,g);
 rows.push({side:c.side,J,delta:best.delta,conformalQ160:best.price.map(String),conformalUpper:toFloat(best.price)[1],potentialUpper:toFloat(p)[1],gammaUpper:toFloat(g)[1],priceQ160:total.map(String),upper:toFloat(total)[1]});
 }
 }return {caps,constants,rows};
}
return currentPrincipalFull;})();
export {formPrice,radialPrice};
export function priceSmallCurrentCaps(whole,turns,{radialParameters=currentRadialParameters,radialTail=actualRadialTail}={}){
 const Js=[2**18,2**19,2**20,2**21,2**22,2**23];
 const principal={baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))};
 const form=formPrice(whole,principal,Js),radial=radialPrice(Js,radialParameters,radialTail),angular=principalPrice(Js),from=a=>a.map(BigInt);
 const rows=form.rows.map(f=>{const r=radial.rows.find(x=>x.side===f.side&&x.J===f.J),a=angular.rows.find(x=>x.side===f.side&&x.J===f.J);
  const value=add(add(from(f.combinedQ160),from(r.priceQ160)),from(a.priceQ160));
  return {side:f.side,J:f.J,K:[f.positiveForm.K,f.exactMoment.K,f.angularRemainder.K,r.K],radialDerivativeOrder:r.derivativeOrder,
   conformalDelta:a.delta,formUpper:f.combinedUpper,radialUpper:r.upper,principalUpper:a.upper,completeQ160:value.map(String),completeUpper:toFloat(value)[1]};});
 return {status:'Same actual R556 P3/alpha complete cap graphs; second derivative finite leakage; all intermediate modes retained',state:whole.state,rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
 console.log(JSON.stringify(priceSmallCurrentCaps(read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'))));
}
