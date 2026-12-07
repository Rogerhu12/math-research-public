import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pow=(x,n,d=1)=>exp(scale(log(x),n,d)),maxU=(x,y)=>x[1]>=y[1]?[x[1],x[1]]:[y[1],y[1]];
const pi=[I('3.14159265358979323846264338327950288419716939937510')[0],I('3.14159265358979323846264338327950288419716939937511')[1]];
function inverseJets(m,M,B,C){return {m:div(U,M),M:div(U,m),B:div(B,pow(m,3)),C:add(div(C,pow(m,4)),div(scale(sq(B),3),pow(m,5)))};}
function fractionalNear({m,M,B}){
 const delta=maxU(sub(pow(M,5,6),U),sub(U,pow(m,5,6))),lip=div(scale(B,5,6),pow(m,1,6)),
  comm=mul(div(I(9),scale(pi,2)),mul(pow(scale(delta,2),2,3),pow(lip,1,3))),
  comp=mul(pow(m,-1,3),pow(maxU(pow(m,-1,2),pow(M,1,2)),1,3));
 return {norm:mul(add(add(U,delta),comm),comp),delta,lip,comm,comp};
}
export function priceNonlinearInverseAndFractional(){
 const oldCorrection=inverseJets(I('.9999727'),I('1.00002714'),I('.05403418'),I('79.78923')),
 rows=[],caps=[
  {side:'south',old:['.81348742','1.52339064','7.414657','1906.74791'],defect:'5.963e-7',epsilon:'.000007634'},
  {side:'north',old:['.90493466','1.13516476','.474707','273.10714'],defect:'0',epsilon:'.000002231'}];
 for(const c of caps){
  const [om,oM,oB,oC]=c.old.map(I),d=I(c.defect),r=I('.023'),
   d1=div(d,r),d2=div(scale(d,2),sq(r)),d3=div(scale(d,6),pow(r,3)),
   lm=sub(oldCorrection.m,mul(d1,oM)),lM=add(oldCorrection.M,mul(d1,oM)),
   lB=add(oldCorrection.B,add(mul(d2,sq(oM)),mul(d1,oB))),
   lC=add(oldCorrection.C,add(add(mul(d3,pow(oM,3)),scale(mul(mul(d2,oM),oB),3)),mul(d1,oC))),
   cm=mul(I('.9744'),lm),cM=mul(I('1.0258'),lM),
   cB=add(mul(I('7.56'),sq(lM)),mul(I('1.0258'),lB)),
   cC=add(add(mul(I('2679'),pow(lM,3)),scale(mul(mul(I('7.56'),lM),lB),3)),mul(I('1.0258'),lC)),
   ci=inverseJets(cm,cM,cB,cC),eps=I(c.epsilon),
   ri=inverseJets(sub(U,eps),add(U,eps),div(eps,I('.05')),div(scale(eps,2),sq(I('.05')))),
   pM=mul(oM,ci.M),pB=add(mul(oB,sq(ci.M)),mul(oM,ci.B)),
   pC=add(add(mul(oC,pow(ci.M,3)),scale(mul(mul(oB,ci.M),ci.B),3)),mul(oM,ci.C)),
   nm=mul(mul(ri.m,om),ci.m),nM=mul(ri.M,pM),
   nB=add(mul(ri.B,sq(pM)),mul(ri.M,pB)),
   nC=add(add(mul(ri.C,pow(pM,3)),scale(mul(mul(ri.B,pM),pB),3)),mul(ri.M,pC)),
   nearC=fractionalNear(ci),nearR=fractionalNear(ri),
   old0=pow(oM,1,3),oldA=div(scale(oB,5,6),pow(om,2,3)),old1=sqrt(add(add(sq(old0),pow(oM,8,3)),sq(oldA))),
   old13=mul(pow(old0,2,3),pow(old1,1,3)),whole=mul(mul(nearC.norm,old13),nearR.norm),
   pack=x=>({Q160:x.map(String),lower:toFloat(x)[0],upper:toFloat(x)[1]});
  rows.push({side:c.side,old:c.old,defect:c.defect,epsilon:c.epsilon,correction:{m:pack(cm),M:pack(cM),B:pack(cB),C:pack(cC)},
   inverse:{m:pack(nm),M:pack(nM),B:pack(nB),C:pack(nC)},
   inverseCorrection:{m:pack(ci.m),M:pack(ci.M),B:pack(ci.B),C:pack(ci.C)},
   nearCorrectionNorm:pack(nearC.norm),nearCurvatureNorm:pack(nearR.norm),oldFractionalNorm:pack(old13),
   fullFractionalNorm:pack(whole),fullFractionalNormSquared:pack(sq(whole))});
 }
 return {status:'Actual R556/R561 field: complete inverse curvature-label jets and full H^(1/3) weighted pullback, including every mode',factorization:'chi_new=C_e o chi_old o R_e, C_e=h o (h_*^-1 + D_e o psi_old); psi_new=R_e^-1 o psi_old o C_e^-1',rows};
}
