import {I,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

// K and J are frequencies in Z. The drift, canonical multiplier and cap
// trace estimates are evaluated in x=Z/3, with physical frequency 3K.
export function oppositeCap(J) {
 if(!Number.isSafeInteger(J)||J<4096)throw Error('exterior cutoff');
 const a=(...v)=>v.map(I).reduce(add),m=(...v)=>v.map(I).reduce(mul);
 const d=(x,y)=>div(I(x),I(y)),r=x=>sqrt(I(x)),l=x=>log(I(x)),E=x=>exp(I(x));
 const neg=x=>sub(I(0),I(x)),dif=(x,y)=>sub(I(x),I(y)),mn=(x,y)=>I(x)[1]<I(y)[1]?I(x):I(y);
 const beta=I('.004085'),alpha=I('.0014683'),u=1+J;
 const off=(k,v)=>{const z=a(l(32),123,m(3,a(l(u),l(1+k))),neg(m(alpha,J)),m(beta,k),
   m('-.5',a(l(dif(1,E(m(-2,dif(alpha,d(3,u)))))),l(dif(1,E(m(-2,beta)))))));return v&&z[0]>=l(v)[1]?I(v):E(z);};
 // This high-tail formula also covers lambda=0 through the separate low head.
 function pairTail(k,side) {
  const k0=20480,theta=side?'.00033':'.00043',p=side?'.090162':'.000859410';
  const h=k<k0?E(m(d(2,3),l(d(k0,k)))):I(1);
  const cap=m(p,h,r(d(k,k0)),E(m(-3,theta,k-k0)));
  const free=m('2e11',1+k,E(m('-.0038',k)));
  return a(cap,free);
 }
 function oneSide(side) {
  let sum=m('1e13',off(1023,'1e12'));
  for(let k=1024;k<65536;k+=256){
   const v=k<20480?'1e12':65000;
   sum=a(sum,m(mn(off(k+255,v),v),d(pairTail(k,side),1+k)));
  }
  // The free connection is diagonal in frequency, separately including its large j weights.
  return a(sum,m(65000,d(pairTail(65536,side),65537)),m(3,pairTail(J,side)));
 }
 const S=oneSide(0),N=oneSide(1);
 return [J,...[S,N,m('1.041',r(a(m(S,S),m(N,N))))].map(x=>toFloat(x)[1])];
}

if(process.argv[1]?.endsWith('R596-opposite-cap-wave-coupling.mjs'))
 console.log(JSON.stringify([196608,204800,212992,221184,229376,245760,262144,294912,327680].map(oppositeCap)));
