import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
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
export function priceNonlinearFullFormInLabelFourier(whole,principal){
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
  for(const J of [16777216,33554432,67108864,134217728,268435456]){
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
