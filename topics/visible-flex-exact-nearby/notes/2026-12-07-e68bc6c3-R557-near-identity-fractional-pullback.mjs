import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pow=(x,n,d=1)=>exp(scale(log(x),n,d));
const pi=[I('3.14159265358979323846264338327950288419716939937510')[0],I('3.14159265358979323846264338327950288419716939937511')[1]];
const maxUpper=(x,y)=>{const q=x[1]>y[1]?x[1]:y[1];return[q,q];};
export function priceNearIdentityFractionalPullbacks(){
 const checks=[],lt=(name,x,b)=>{if(x[1]>=I(b)[0])throw Error(name);checks.push({name,direction:'upper',bound:b,endpointQ160:String(x[1])});},
  gt=(name,x,b)=>{if(x[0]<=I(b)[1])throw Error(name);checks.push({name,direction:'lower',bound:b,endpointQ160:String(x[0])});};
 const oldDefectPrime=div(I('2.306e-10'),I('.0027122')),
  currentCLower=div(mul(I('.976457'),I('.9999')),mul(I('1.00002714'),add(U,oldDefectPrime)));
 gt('current correction first lower',currentCLower,'.97633');
 gt('inverse correction first lower',div(U,I('1.02383')),'.9767');
 lt('inverse correction first upper',div(U,I('.97633')),'1.0243');
 lt('inverse correction second upper',div(I(54),pow(I('.97633'),3)),'58.1');
 lt('inverse curvature comparison second upper',div(I('.001'),pow(I('.9999999'),3)),'.001000001');
 const near=(m0,M0,B0)=>{
  const m=I(m0),M=I(M0),B=I(B0),delta=maxUpper(sub(pow(M,5,6),U),sub(U,pow(m,5,6))),
   lip=div(scale(B,5,6),pow(m,1,6)),
   commutator=mul(div(I(9),scale(pi,2)),mul(pow(scale(delta,2),2,3),pow(lip,1,3))),
   composition=mul(pow(m,-1,3),pow(maxUpper(pow(m,-1,2),sqrt(M)),1,3)),
   norm=mul(add(add(U,delta),commutator),composition);
  return {norm,delta,lip,commutator,composition};
 };
 const nearC=near('.9767','1.0243','58.1'),nearR=near('.99999989','1.00000011','.001000001'),rows=[];
 for(const c of [
  {side:'south',m:'.81348742',M:'1.52339064',B:'7.414657'},
  {side:'north',m:'.90493466',M:'1.13516476',B:'.474707'}]){
  const m=I(c.m),M=I(c.M),B=I(c.B),l0=pow(M,1,3),l1=pow(M,4,3),a=div(scale(B,5,6),pow(m,2,3)),
   h1=sqrt(add(add(sq(l0),sq(l1)),sq(a))),
   old=mul(pow(l0,2,3),pow(h1,1,3)),whole=mul(mul(nearC.norm,old),nearR.norm);
  rows.push({...c,oldNormUpper:toFloat(old)[1],currentNormQ160:whole.map(String),currentNormUpper:toFloat(whole)[1],currentNormSquaredQ160:sq(whole).map(String),currentNormSquaredUpper:toFloat(sq(whole))[1]});
 }
 const encode=r=>Object.fromEntries(Object.entries(r).map(([k,x])=>[k,{Q160:x.map(String),upper:toFloat(x)[1]}]));
 return {status:'Current R540 full weighted pullback T_(5/6) on the normalized C^(1/3) scale; all Fourier modes retained',proof:'Bessel commutator and exact current/old/curvature composition, not a high compression',checks,nearC:encode(nearC),nearR:encode(nearR),rows};
}
