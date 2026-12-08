import {I,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function bound(cap,J,K){
 if(!Number.isSafeInteger(J)||J<20480||!Number.isSafeInteger(K)||K<0||K>=J)throw Error('two separated cuts');
 const a=(...v)=>v.map(I).reduce(add),m=(...v)=>v.map(I).reduce(mul),d=(x,y)=>div(I(x),I(y)),r=x=>sqrt(I(x)),pow=(x,a)=>exp(m(log(I(x)),a)),sq=x=>m(x,x);
 const s=cap?'.00033':'.00043',l='.005999',n=3*J,k=3*K,b=pow('1.5',d(1,3));
 const mm=cap?'1.565':'.903',mg=cap?31300:18060,kt=cap?'.03163':'.125856',M=cap?585:1100,wp=cap?'4.218':'3.275';
 const small=r(a(m(sq(mm),a(d(1,l),d(l,3))),m(d(m(kt,l),3),sq(a(mg,m(mm,k))))));
 const multi=m(4,b,pow(a(1,k),d(1,6)));
 const du=m(b,'1.05',r(2),r(n),wp,M,multi,small);
 const trace=m(sq(b),'1.05',r(2),pow(n,d(1,6)),4,pow(a(1,k),d(1,6)),sq(mm),'1.2e6');
 return sub(log(a(du,trace)),m(3,s,J-K));
}
export function offBand(J,K){
 const s=bound(0,J,K),n=bound(1,J,K);
 return {J,K,logS:toFloat(s)[1],logN:toFloat(n)[1],S:toFloat(exp(s))[1],N:toFloat(exp(n))[1]};
}
if(process.argv[1]?.endsWith('R596-optical-cap-frequency-gap.mjs'))
 console.log(JSON.stringify([[20480,354],[32768,355],[49152,16384],[65536,32768],[98304,49152],[131072,65536],[229376,114688],[262144,131072],[1048576,524288],[4194304,2097152]].map(([j,k])=>offBand(j,k))));
