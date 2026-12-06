/* A weighted complete-cap Cayley estimate in the true Sturm index.
 * The inputs are the already proved whole-column R508 bounds.
 * No physical certificate is rerun.
 */
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceWeightedCapCayley(){
 const {I,U,add,sub,mul,div,scale,sq,sqrt,log,exp,toFloat,ONE}=A,
  q=exp(scale(log(I(2)),-5,6)),r=exp(scale(log(I(2)),-1,3)),
  c=I('.64'),oneMinusQ=sub(U,q),sqrt2=sqrt(I(2)),
  bigA=add(div(sqrt2,sub(sqrt2,U)),div(q,oneMinusQ)),
  bigB=div(U,sub(sqrt2,U)),
  row0=div(scale(c,2),oneMinusQ),
  row1=mul(scale(c,2),add(q,div(r,oneMinusQ))),
  decrease=sub(mul(mul(bigA,sub(U,r)),r),mul(mul(bigB,oneMinusQ),q)),
  column=sqrt(div(scale(sq(c),2),sub(U,sq(q)))),
  angular=I('3.035'),columnSafe=I('1.094'),globalR=I('.00271');
 if(!(q[1]<r[0]&&decrease[0]>0n&&row0[1]<row1[0]&&row1[1]<angular[0]&&column[1]<columnSafe[0]))
  throw Error('weighted dyadic Schur gate');
 const ceilDecimal=(v,places=6)=>{const unit=10n**BigInt(places),n=(v[1]*unit+ONE-1n)/ONE;
  return (n/unit).toString()+'.'+(n%unit).toString().padStart(places,'0');};
 const rows=[];
 for(const [J,ps,pn] of [[8192,'2.741','4.355'],[16384,'2.717','4.323'],[65536,'2.560','4.282'],[262144,'2.557','1.191'],[1048576,'2.499','1.190']]){
  const jThird=exp(scale(log(I(J)),-1,3)),jFiveSixths=mul(sq(jThird),sqrt(jThird));
  for(const [side,raw,d] of [['south',ps,'1.94'],['north',pn,'.939']]){
   const p=div(I(raw),I(d)),radial=mul(p,jThird),
    gColumn=add(sqrt(mul(globalR,radial)),mul(columnSafe,jFiveSixths)),
    cost=add(mul(add(p,angular),jThird),sq(gColumn));
   rows.push({J,side,p:toFloat(p),weightedCayleyQ160:cost.map(String),
    weightedCayley:toFloat(cost),strictQuotedUpper:ceilDecimal(cost),
    radialForm:toFloat(radial),completeColumnSquared:toFloat(sq(gColumn)),
    comparisonToHalfTurnGap:toFloat(div(cost,I('.38976')))});
  }
 }
 return {status:'directed weighted estimate for the complete polar Cayley high block',
  definitions:{weight:'N e_j=j e_j on j>=J; norm of N^(1/2) Pi_J (R_B-R_D) Pi_J N^(1/2)',
   B:'actual cap minus C1 and K_delta; outward conormal; full intermediate orders in the cap inverse',
   T:'65536 on j<4096 and actual D0 on j>=4096',
   globalRadialFormUpper:'.00271',completeAngularColumnUpper:'.64 J^(-4/3)',
   angularWeightedFormUpper:'3.035 J^(-1/3)',angularWeightedColumnUpper:'1.094 J^(-5/6)'},
  dyadic:{q:q.map(String),r:r.map(String),row0:toFloat(row0),row1:toFloat(row1),decrease:toFloat(decrease),column:toFloat(column)},
  halfTurnReferenceGap:'.38976/j = 4*.09744/j; only after same-field phase identification and basis transfer',
  rows,
  scope:'true Sturm-index weights only; optical-label transfer, central remainder, finite-low Schur and nonlinear closure remain separate'};
}
