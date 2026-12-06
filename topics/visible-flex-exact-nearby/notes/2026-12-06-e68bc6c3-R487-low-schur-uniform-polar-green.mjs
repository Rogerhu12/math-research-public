import {I,U,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

// All constants enter as exact decimal rationals. The outward time is zero at each cut.
export function uniformPolarGreenPrice(){
 const c=I('.9997'),wc=I('.0184'),hr=I('.0184'),d=I('.0000012');
 const ell=div(wc,c),h=I('.040044'),vtheta=mul(I('.02'),scale(I('.004033'),3,8));
 const rbMax=mul(I('2.12'),sqrt(add(add(sq(add(U,d)),sq(h)),sq(vtheta))));
 const rMax=add(rbMax,ell),rMin=sub(mul(I('2.09'),sub(U,d)),ell);
 const r=I('2.07'),rTop=I('2.15');
 const tangent=div(add(wc,mul(mul(rTop,I('1.02')),hr)),c);
 const support=sqrt(sub(sq(r),sq(I('.059'))));
 const mu=sq(div(I('.059'),add(r,I('2.069'))));
 const bound=I('.000204'),singleSq=div(sq(bound),mul(c,sub(U,sq(bound))));
 const joint=sqrt(scale(singleSq,2)),wcNorth=mul(I('.0097333034'),exp(I('.00001')));
 const meanMin=sqrt(div(scale(sub(I('2.211876217925568'),I('.00001')),2),I('1.001604')));
 const meanMax=sqrt(scale(add(I('2.211876217925588'),I('.00001')),2));
 for(const [x,y] of [[wcNorth,wc],[rMax,rTop],[r,rMin],[tangent,I('.059')],[I('2.069'),support],[mu,bound],[joint,I('.000289')],[I('2.09'),meanMin],[meanMax,I('2.12')]])if(x[1]>=y[0])throw Error('uniform polar Green bound failed');
 return Object.fromEntries(Object.entries({wcNorth,meanMin,meanMax,ell,rMin,rMax,tangent,support,mu,singleSq,joint}).map(([k,v])=>[k,toFloat(v)]));
}
console.log(JSON.stringify(uniformPolarGreenPrice(),null,2));
