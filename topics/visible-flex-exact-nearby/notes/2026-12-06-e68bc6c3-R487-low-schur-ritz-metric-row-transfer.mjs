import {I,U,add,mul,div,scale,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function trueMetricBorderTransfer(){
 const W=I('.63157593'),w2=I('2.966'),w=I('1.722'),T=I('11.97'),
  f=sqrt(mul(I('.000000001885'),I('.000000001004317'))),c=I('.38823342'),g=I('1.235'),
  raw=mul(div(f,mul(c,mul(W,sqrt(W)))),add(mul(scale(w2,2),mul(g,I('8.525'))),mul(I('13.261'),mul(w,I('1.511'))))),
  ksource=mul(mul(mul(I('.00000000000004362'),I('42.217')),g),mul(add(U,div(I('4.4311'),W)),sqrt(T))),
  h=div(U,I(1450)),gain=add(U,mul(I('2.525'),div(h,I('3.14159')))),
  whole=div(mul(raw,gain),I(16)),old=div(mul(add(raw,ksource),gain),I(16));
 return Object.fromEntries(Object.entries({trueMetricUnscaledRawL2:raw,oldKwColumnCorrection:ksource,reducedToZeroAuxiliaryR501:whole,oldGaugeToNewReducedOperatorFee:old}).map(([k,v])=>[k,toFloat(v)]));}
console.log(JSON.stringify(trueMetricBorderTransfer(),null,2));