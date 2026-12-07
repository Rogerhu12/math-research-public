import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...a)=>a.reduce(add,Z),pow=(a,n)=>{let b=U;for(let i=0;i<n;i++)b=mul(b,a);return b;};
export function priceCurrentInverseThird(){
 const checks=[],gate=(name,x,bound)=>{if(x[1]>=I(bound)[0])throw Error(name);checks.push({name,upperQ160:String(x[1]),strictBound:String(bound)});};
 const oldDefect=I('2.306e-10'),oldRadius=I('.0027122'),
   d1=div(oldDefect,oldRadius),d2=div(scale(oldDefect,2),sq(oldRadius)),d3=div(scale(oldDefect,6),pow(oldRadius,3)),
   oldB2=add(mul(I('.05403418'),sq(add(U,d1))),mul(I('1.00002714'),d2)),
   oldB3=sum(mul(I('79.78923'),pow(add(U,d1),3)),scale(mul(mul(I('.05403418'),add(U,d1)),d2),3),mul(I('1.00002714'),d3));
 gate('old southern correction second',oldB2,'.0542');gate('old southern correction third',oldB3,'80');
 const m0=I('.9999727'),i1=div(U,m0),i2=div(I('.0542'),pow(m0,3)),
   i3=add(div(I(80),pow(m0,4)),div(scale(sq(I('.0542')),3),pow(m0,5))),
   v1=mul(I('1.0001'),i1),v2=add(mul(I('.079712'),sq(i1)),mul(I('1.0001'),i2)),
   v3=sum(mul(I('95.6544'),pow(i1,3)),scale(mul(mul(I('.079712'),i1),i2),3),mul(I('1.0001'),i3)),
   c1=mul(I('1.023691'),v1),c2=add(mul(I('53.332'),sq(v1)),mul(I('1.023691'),v2)),
   c3=sum(mul(I('142792'),pow(v1,3)),scale(mul(mul(I('53.332'),v1),v2),3),mul(I('1.023691'),v3));
 gate('new to old correction first',c1,'1.02383');gate('new to old correction second',c2,'54');gate('new to old correction third',c3,'143100');
 // C_b has degree at most 98 in the material Mobius angle, whose imaginary part is <.008.
 const strip=I('.003'),phiPrimeComplex=div(mul(I('1.723'),add(mul(I('7.525'),exp(I('.784'))),I('1e-8'))),mul(sqrt(I('.568')),I('.9195'))),
   phiSecond=div(phiPrimeComplex,strip),r1diff=I('1e-7'),
   rThird=sum(div(div(scale(r1diff,2),sq(strip)),sq(I('.18'))),div(mul(div(r1diff,strip),phiSecond),pow(I('.18'),3)));
 gate('complex current curvature density',phiPrimeComplex,'42');gate('third derivative of current to old curvature change',rThird,'100');
 const rows=[];
 for(const c of [
  {side:'south',old:['1.22927531','2.097284','333.93424'],newLower:'.6408939',roundThird:'1800000'},
  {side:'north',old:['1.10505216','.324526','164.11543'],newLower:'.8601663',roundThird:'390000'}]){
  const [b,d,e]=c.old.map(I),r1=I('1.0000001'),r2=I('.001'),r3=I(100),
   b1=mul(b,r1),b2=add(mul(d,sq(r1)),mul(b,r2)),
   b3=sum(mul(e,pow(r1,3)),scale(mul(mul(d,r1),r2),3),mul(b,r3)),
   forward2=add(mul(I(54),sq(b1)),mul(I('1.02383'),b2)),
   forward3=sum(mul(I(143100),pow(b1,3)),scale(mul(mul(I(54),b1),b2),3),mul(I('1.02383'),b3)),
   m=I(c.newLower),inverse3=add(div(forward3,pow(m,4)),div(scale(sq(forward2),3),pow(m,5)));
  gate(c.side+' complete inverse third derivative',inverse3,c.roundThird);
  rows.push({side:c.side,forwardSecondQ160:forward2.map(String),forwardThirdQ160:forward3.map(String),inverseThirdQ160:inverse3.map(String),forwardSecondUpper:toFloat(forward2)[1],forwardThirdUpper:toFloat(forward3)[1],inverseThirdUpper:toFloat(inverse3)[1],strictInverseThird:c.roundThird});
 }
 return {status:'Current R540 fields and actual R545 labels, normalized period 2pi; complete real inverse third derivatives',precision:'directed Q160 integers',physicalStrip:'.003',MobiusDegree:98,checks,rows};
}
