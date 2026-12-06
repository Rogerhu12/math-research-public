import {I,U,add,mul,div,sqrt,exp,sq,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function physicalThreeBorder(){
 const e=I('.0368797'),b=I('1.13737218'),n=I('9.40925'),g=I('4.20525946'),
 Rinv=mul(div(mul(I('2.966'),I('7.70')),I('.63234425828')),exp(I('2.112980'))),
 d=mul(Rinv,I('.00001502118')),c=mul(I('.000050441'),sqrt(I('11.970'))),
 a=div(mul(I('.000002838703'),n),g),cNorm=div(sqrt(add(U,sq(d))),e),k0=div(U,b),kc=div(c,b),
 // A Frobenius bound is enough here. Upper row uses Euclidean norms of separate sources.
 kNorm=add(div(sqrt(add(U,sq(a))),b),mul(kc,cNorm)),
 inv=sqrt(add(add(U,sq(kNorm)),sq(cNorm))),physical=sqrt(add(sq(add(div(n,g),mul(sqrt(I('11.970')),cNorm))),sq(kNorm))),det=mul(b,e);
 return Object.fromEntries(Object.entries({inverseAngularJacobian:Rinv,centerIntoFrozenPhase:d,constantIntoAxialField:c,centerIntoAxialField:a,rawThreeBorderDetLower:det,phaseOutputUpper:cNorm,kwOutputUpper:kNorm,threeCoefficientInverseUpper:inv,physicalFieldAndKwInverseUpper:physical}).map(([k,v])=>[k,toFloat(v)]));}
console.log(JSON.stringify(physicalThreeBorder(),null,2));