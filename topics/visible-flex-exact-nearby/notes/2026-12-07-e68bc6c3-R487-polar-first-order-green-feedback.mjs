import {I,U,Z,fromFloat,add,sub,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function collarContraction(row,p){
 const q=fromFloat,nu=I(p.m),south=!row.side,d=q(south?.225620999:.143429934),cap=I(south?'.000948545':'.000083153');
 let ss=Z;for(let j=1;j<=p.m;j++){const n=I(3*j);ss=add(ss,mul(sq(n),sqrt(add(U,sq(n)))));}
 const h=scale(sqrt(scale(sqrt(I(10)),1,2)),1,9),capMean=div(mul(cap,h),d),capNon=mul(sqrt(scale(ss,2)),capMean),
   er=add(q(p.ER),q(p.EX)),gg=add(q(p.GR),q(p.GX)),ez=q(p.E0),gz=q(p.G0),em=q(p.meanD),me=add(q(p.meanR),q(p.meanX)),
   mf=div(add(scale(ez,7,2),scale(gz,5,2)),sub(U,em)),
   principal=add(add(scale(er,7,2),scale(gg,5,2)),add(capNon,mul(mf,add(me,capMean))));
 return {side:row.side,length:row.len,m:p.m,meanCoefficient:toFloat(mf)[1],capFeedback:toFloat(capNon)[1],principalFeedbackUpper:toFloat(principal)[1],knownDataGain:principal[1]<U[0]?toFloat(div(U,sub(U,principal)))[1]:null};
}
