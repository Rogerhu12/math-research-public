/* Actual R607 zero-turn cut traces and full-map perturbation. */
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function currentCutTrace(A){
const {I,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
const prod=(...x)=>x.reduce(mul,U),sum=(...x)=>x.reduce(add,I(0));
const side=(north)=>{
 const w=I('1.724'),W=I('4.427'),wm=I(north?'1.1245':'.6443'),b=I(north?'.4723':'.5506');
 const F=I(north?'.000159047':'.000278767');
 const qcut=prod(I(north?'.00973326':'.01831562'),I(north?'.63428':'.99799'),sub(U,mul(I('1.013'),I(north?'.00021':'.00125'))));
 const adverse=prod(I('5.75'),F,sum(div(I('1.002'),sq(b)),div(prod(w,I('1.513')),mul(b,wm))));
 const loss=north?sum(adverse,mul(sq(div(I('1.142'),b)),log(div(w,I('1.54')))),div(mul(W,sq(I('.38956'))),prod(I(2),sq(b),sq(I('1.54'))))):adverse;
 const trace=div(prod(I(north?'5.75':'4.672'),w,W,exp(loss)),prod(qcut,sq(I(north?'.232':'.402'))));
 const perp=div(sqrt(I(10)),mul(I(3),I('.13')));
 const delta=mul(I('.00000001'),add(trace,perp)),gamma=div(delta,sub(U,delta));
 const out=x=>({decimal:toFloat(x),q160:x.map(String)});
 if(gamma[1]>=I('.01')[0])throw Error('grip Poisson budget');
 return {side:north?'north':'south',Qcut:out(qcut),adverseLog:out(adverse),totalLogLoss:out(loss),zeroTurnL2Squared:out(trace),nonmeanHhalfSquared:out(perp),epsilon:'.00000001',relative:out(delta),poisson:out(gamma)};
};
return [side(false),side(true)];
}
if(typeof process!=='undefined'&&process.argv?.[1]?.endsWith('R607-zero-turn-cut-perturbations.mjs'))console.log(JSON.stringify(currentCutTrace(A),null,2));
