import {I,add,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const sum=(...x)=>x.map(I).reduce(add), product=(...x)=>x.map(I).reduce(mul);
const quotient=(x,y)=>div(I(x),I(y)),root=x=>sqrt(I(x)),upper=x=>toFloat(I(x))[1];
const floor=I('.7369748'),ceil=I('1.216867'),pi=I('3.141592653589794');
const e=exp(I('.267336')),omegaGrad=quotient(product(2,'.267336'),product('3.141592653589793','.007'));
const gradR=sum(product('4.591',sq(quotient(e,'.919527'))),product(ceil,e,'1.977',omegaGrad));
const graphRate=quotient(product(pi,e,'86.1'),product(2,sq(floor)));
const ux2=quotient('86.1',sq(floor)),invUx2=quotient(ux2,sq(I('.754')));
const height=I('3.025'),amplitude=I('1.86');
const carrier=quotient('1.52441e-10',ceil),envelope=quotient('7.43645e-7',ceil);
const h2=sum('3.435762e-11','1.510133e-10',quotient('1.169492e-12',product('1.39',ceil)));
const h2theta=sum('8.395306e-9','1.771085e-8',quotient('4.800515e-9',product(4,'1.39')));
const A0=quotient('1.515',product('.6299','.89')),dxD=quotient('1.977',floor);
const slope=I('.246'),mux=sum(product(2,slope,ux2,carrier),
      product(dxD,sum(product(110,h2),quotient(product(A0,h2theta),3))));
const activeLo=root(product('2.1964','.000018999996989'));
const bmax=quotient(product(A0,'.00031'),product(activeLo,floor));
const scalar=sum(quotient(sum('1.15284e-7','4.65755e-8','1.54188e-8'),floor),
      product(quotient(product(12,'86.1'),sq(product(2,floor))),carrier),'2.6040e-8',
      product('1.065',bmax,carrier));
const w=L=>L?I(6*L):I('.63');
function at(L,M,a){
  const hp=sum(product(height,'1.246'),quotient(product(3,amplitude,graphRate),a));
  const hm=sum(quotient(height,'.754'),quotient(product(3,height,invUx2),a),
                 quotient(product(3,amplitude,graphRate),product(a,'.754')));
  const plus=root(product(height,hp)),minus=root(product(height,hm));
  const y=k=>root(quotient(k?root(sum(sq(I(a)),sq(I(3*k)))):a,w(k)));
  const mw=root(product(carrier,sum(carrier,quotient(product(3,mux),a))));
  const den=root(product(w(L),w(M)));
  const value=quotient(product(4,sq(height),scalar),den);
  const amp=quotient(product(8,height,amplitude,envelope),den);
  const phase=quotient(product(4,plus,minus,sum(y(L),y(M)),mw),root(2));
  return {lambda:a,pure:upper(sum(value,amp,phase)),value:upper(value),amp:upper(amp),phase:upper(phase)};
}
const result={gradR:upper(gradR),graphRate:upper(graphRate),ux2:upper(ux2),recip:upper(invUx2),
 carrier:upper(carrier),envelope:upper(envelope),h2:upper(h2),h2theta:upper(h2theta),
 mux:upper(mux),bmax:upper(bmax),scalar:upper(scalar),bands:{}};
for(const L of [0,7,47,355,1024,8192,80000,170000]){
  const options=[100,300,1000,3000,10000,30000,100000,300000,1000000,Math.max(1,3*L)];
  const best=M=>options.map(a=>at(L,M,a)).sort((a,b)=>a.pure-b.pure)[0];
  result.bands[L]={both:best(L),toWhole:best(0)};
}
console.log(JSON.stringify(result));
