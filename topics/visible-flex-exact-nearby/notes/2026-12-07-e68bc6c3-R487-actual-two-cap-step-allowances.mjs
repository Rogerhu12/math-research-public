import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,neg,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function actualStepCapAllowances(){
 return [[3,I('.00000001981211'),I('.45')],[7,I('.00000002486505'),I('.069')]].map(([m,node,alpha])=>{
  let sum=Z;
  for(let j=1;j<=m;j++){
   const n=I(3*j),o=sqrt(add(U,sq(n))),h=exp(neg(scale(o,12))),g=div(add(U,h),mul(o,sub(U,h)));
   let w=U;for(let k=0;k<j;k++)w=mul(w,I('1.01'));
   sum=add(sum,scale(mul(g,sq(mul(w,mul(n,sub(n,I('.9997')))))),2));
  }
  const out={m,alpha:toFloat(alpha)[1],ports:[]};
  for(const [side,w,h,initial] of [['south',exp(I(-4)),I('.998'),I('.001181174')],['north',I('.0097332741'),I('.6343'),I('.000139510')]]){
   const shift=side==='north'?I('1.000000003'):U,den=mul(I('2.09'),mul(sq(w),h)),inc=div(mul(shift,mul(node,sqrt(sum))),den);
   const base=mul(shift,mul(initial,div(I('2.104'),I('2.09')))),upper=v=>toFloat(v)[1];
   out.ports.push({side,base:upper(base),unitStepAdditional:upper(inc),chosenStep:upper(add(base,mul(alpha,inc))),fullStep:upper(add(base,inc))});
  }return out;
 });
}
