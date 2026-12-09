/* Directed price for the derivative of the moving angular chart. */
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function scalarFlowBudget(A) {
 const {I,U,Z,add,sub,mul,div,sq,exp,sqrt,toFloat}=A;
 const P=(...v)=>v.reduce(add,Z),M=(...v)=>v.reduce(mul,U),cosh=x=>div(add(exp(x),div(U,exp(x))),I(2));
 const ell=div(I(7),I(2048)),dx=I('1.349704e-8');
 const pulse=mul(dx,sqrt(M(I('.014166'),sq(ell),add(sq(I('2.32')),M(sq(ell),add(sq(I('2.32')),sq(I('.789'))))))));
 const actualS=add(I('1.07888e-8'),pulse);
 const S=I('1.080154e-8');
 if(actualS[1]>=S[0])throw Error('complete field and shell');
 const R=I('.00039'),Rw=I('.0009'),r1=I('.0002');
 const width=div(M(I('2.57'),I('2.633590007')),I(3)),xi=div(M(I(3),exp(I('.006102'))),I('.739814705'));
 const iw=I('1.124'),Wref=I('.647640182'),cref=I('.457019264');
 // Reference clock and selected held pulse are both covered by the physical H1 input.
 function trace(r){
  const theta=mul(width,r);
  let angular=Z;
  for(let j=1;j<=354;j++){
   const n=I(3*j);angular=add(angular,div(M(sq(n),sq(cosh(mul(n,theta)))),sqrt(add(U,sq(n)))));
  }
  const excess=theta[1]>I('.0009')[0]?sub(theta,I('.0009')):Z;
  const Cgap=P(I('1.1e-6'),M(I('.00101'),exp(mul(I(1062),excess))));
  const rel=div(cref,sub(cref,Cgap));
  return M(I('1.00002'),xi,iw,rel,S,sqrt(div(angular,Wref)));
 }
 const m=trace(R),wide=trace(Rw),uZ=div(wide,sub(Rw,R)),L=exp(uZ);
 const W0=I('.647633'),C0=I('.457017'),p0=I('1.54'),a0=I('.71');
 const jet=I('.00101'),Wgap=add(mul(I(2),jet),M(I(2),jet,P(p0,a0,jet))),Wlow=sub(W0,Wgap),Clow=sub(C0,jet);
 const ratioC=div(C0,Clow),ratioW=div(W0,Wlow),sqrtW=sqrt(ratioW);
 const cRatio=mul(ratioC,sqrt(add(U,div(Wgap,W0)))),cm=div(jet,Clow);
 const sqrtK=sqrt(I('9.59')),cmax=div(add(I('1.476'),mul(sqrtK,sqrt(I('7.278')))),C0);
 const cnew=add(mul(cRatio,cmax),cm);
 const first=div(M(I('1.004'),iw),sqrt(Wlow));
 const ep=add(mul(first,cm),div(mul(sqrtK,jet),Wlow));
 const hss=M(I('.00101'),exp(mul(I(1062),I('.0009'))));
 const ea=add(mul(first,div(hss,Clow)),div(M(sqrtK,add(mul(cm,p0),mul(cnew,jet))),Wlow));
 const cr=M(I('1.00002'),ratioC,sqrt(add(U,div(Wgap,W0))));
 const rr=[ratioW,mul(cRatio,sqrtW),mul(cRatio,ratioW),mul(ratioC,sqrtW)];
 if(rr.some(v=>v[1]>=I('1.022')[0])||cr[1]>=I('1.009')[0])throw Error('coefficient comparison');
 let ce=U;
 for(let j=1;j<=354;j++)ce=add(ce,M(I(2),sq(cosh(mul(I(3*j),I('.0009'))))));
 const KP=I('5.547077');
 const tail=M(KP,sqrt(M(I('1.561'),ce,add(sq(ep),sq(ea)))));
 const B=M(S,cr,add(M(I('1.022'),I('438.398579')),tail));
 const eta=I('1.85154e-12'),control=I('1.349704e-8');
 const metric=P(M(I('10100'),eta),M(I('.879'),control));
 const x=div(M(I('3.142'),I('1.138'),R),I('.0144'));
 const inverse=div(I('1.16'),mul(I('.957504'),sub(U,div(sq(x),I(2)))));
 if(inverse[1]>=I('1.23')[0])throw Error('inverse northern label');
 const omega0=M(I('1.23'),I('2.630147e-6'));
 const D=add(omega0,M(L,P(mul(I('1.00002'),B),metric)));
 const T=div(R,L),travel=add(mul(I(2),m),D);
 const reserve=sub(T,M(L,add(r1,travel)));
 const derivative=M(sq(L),add(U,div(D,reserve)));
 if(reserve[0]<=0n||derivative[1]>=I(3)[0]||travel[1]>=I('.0001')[0])throw Error('flow margins');
 return Object.fromEntries(Object.entries({actualS,pulse,inverse,m,wide,uZ,L,Wgap,hss,ep,ea,cr,B,metric,omega0,D,T,travel,reserve,derivative}).map(([k,v])=>[k,toFloat(v)]));
}
console.log(JSON.stringify(scalarFlowBudget(A)));
