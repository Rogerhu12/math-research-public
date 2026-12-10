import { I,U,Z,add,mul,div,log,exp,sqrt,sq,toFloat } from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const S=(...v)=>v.map(I).reduce(add,Z),M=(...v)=>v.map(I).reduce(mul,U);
const D=(a,b)=>div(I(a),I(b)),rt=q=>sqrt(I(q)),hi=q=>toFloat(q)[1],power=(a,k)=>exp(M(k,log(I(a))));
const freq=j=>rt(S(1,sq(I(3*j)))),K=354,sideRe=['846.243','329.548'];
const cut=q=>exp(M('-.00264',q)),graphM=D('5.227','.91952'),graphMin=D(1,M('1.977','1.008'));
function port(e) {
  const l=I(e?'.014999':'.005999'), kt=I(e?60:25),H0=I(e?870168:509057);
  const base=D(M(H0,rt(graphMin)),rt(M(2,sq(graphM)))),a=S(D(1,l),D(l,3));
  let sum=Z;
  for(let j=0;j<=K;j++){
    const b=D(M(kt,sq(l),sq(M(3,'2.011',j))),12);
    const col=M(base,exp(M('.009',j)),rt(S(1,D(b,a))));
    sum=S(sum,D(sq(col),power(freq(j),D(2,3))));
  }
  const hardy=rt(sum),maxNorm=M(rt(graphM),hardy),weak=M(sideRe[e],rt(graphM));
  const test=M(power(freq(8192),D(1,3)),weak),real=M(rt(graphM),S(test,M(hardy,cut(8192))));
  return {e,hardy,maxNorm,real};
}
const pair=[port(0),port(1)],height=power(freq(K),D(2,3));
function result(j) {
 const [s,n]=pair,ds=M(s.maxNorm,cut(j)),dn=M(n.maxNorm,cut(j));
 const p=S(M('1143.018',height,S(ds,dn)),M('5649.542',S(M(ds,n.real),M(dn,s.real),M(ds,dn))));
 return {j,southL2:hi(ds),northL2:hi(dn),fullPhysicalWronskianError:hi(p)};
}
function bodyError(j,raw) {
 const [s,n]=pair, d=(e,w,q)=>M(rt(graphM),q,power(freq(j),D(1,3)),exp(M(-3,j,w)));
 const bs=d(0,'.00022',raw?'.047871':'.107916'),bn=d(1,'.000275',raw?'.164326':'.327049');
 const a=M(bs,S(M('1143.018',height),M('5649.542',n.real))),b=M(bn,S(M('1143.018',height),M('5649.542',s.real)));
 return {j,raw,south:hi(a),north:hi(b)};
}
console.log(JSON.stringify({heights:hi(height),ends:pair.map(v=>({curvatureHardy:hi(v.hardy),physicalPressure:hi(v.real)})),body:[24576,49152,65536,81920].flatMap(j=>[false,true].map(raw=>bodyError(j,raw))),tails:[8192,12288,16384,24576,32768].map(result)}));
