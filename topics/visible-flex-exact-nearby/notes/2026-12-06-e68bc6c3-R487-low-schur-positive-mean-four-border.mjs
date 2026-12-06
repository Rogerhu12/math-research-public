import {I,U,add,sub,mul,div,sq,scale,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function fourPhysicalResponses(){
 const prod=(...x)=>x.reduce(mul),sum=(...x)=>x.reduce(add),r=I('2.105'),rmin=I('1.0839'),w=I('1.722'),w2=I('2.966'),W=I('.63157593'),C=I('.38823342'),d=I('.00000001576721'),fi=I('.000000001004317'),T=I('11.970'),bw=I('8.525'),m=I('.312483'),mp=I('1.1093'),len=I('2.45'),r3=mul(W,sqrt(W));
 const L=div(sq(r),W),ell=sqrt(sub(L,U)),H=add(L,mul(I('9.292'),sq(L))),term=prod(d,len,sum(prod(div(w,rmin),m,add(L,mul(H,ell))),prod(L,sqrt(L),mp))),
  chiFee=div(mul(fi,sum(prod(I(2),w2,m,bw),prod(mp,w,I('1.511')))),C),
  bnu=add(term,div(mul(r,chiFee),r3)),normArea=add(chiFee,prod(I(3),w2,fi,m,div(sq(r),W))),
  enu=sub(I('.198888282'),normArea),enuMax=add(I('.842174'),normArea),
  km=prod(I(2),w2,T),bu=I('1.13737218'),bmax=I('4.001'),det=sub(mul(bu,enu),mul(bnu,km)),phase=I('.0368797'),
  F=I('7.001'),wk=prod(I(2),w,I('9.292'),sqrt(add(sq(I('1.511')),sq(I('.512'))))),
  test=sqrt(prod(T,add(prod(F,F,F),sq(prod(I('1.5'),sqrt(F),wk))))),
  fxi=mul(test,I('.000000675037')),FC=add(sum(I('4.004'),div(prod(I(3),w2,fi),W)),prod(I('1.000008'),test,add(I('.000948545'),I('.000083153')))),
  cNorm=I('27.115462'),pRow=sum(U,I('.000006352'),prod(I('.000174515'),cNorm)),fRow=sum(U,fxi,prod(FC,cNorm)),
  kNorm=div(add(mul(enuMax,pRow),mul(bnu,fRow)),det),nuNorm=div(add(mul(km,pRow),mul(bmax,fRow)),det),
  total=sqrt(sum(U,sq(cNorm),sq(kNorm),sq(nuNorm))),totalDet=mul(phase,det);
 return Object.fromEntries(Object.entries({positiveColumnAxialUpper:bnu,actualWeakAreaColumnCorrection:normArea,truePositiveColumnLowerAbs:enu,areaKwUpper:km,constantToAreaUpper:FC,centerToAreaUpper:fxi,areaTestH1:test,kwAndMetricMinorLowerAbs:det,fullDetLowerAbs:totalDet,coefficientInverseUpper:total,kwOutputUpper:kNorm,positiveMetricOutputUpper:nuNorm}).map(([k,v])=>[k,toFloat(v)]));}
console.log(JSON.stringify(fourPhysicalResponses(),null,2));
