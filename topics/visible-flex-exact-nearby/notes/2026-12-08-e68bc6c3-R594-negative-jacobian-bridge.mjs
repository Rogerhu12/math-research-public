import {I,U,add,sub,mul,div,sqrt,log,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...xs)=>xs.map(I).reduce(add),P=(...xs)=>xs.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),pw=(x,q)=>exp(P(log(I(x)),q)),up=x=>toFloat(I(x))[1];
const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('upper gate: '+up(x));};
const d=I('1e-9'),er=I('1e-6'),qmin=D(P('.99','.45'),S(14));
const bz=D(P(36,d),P(qmin,'.99','.64')),bzt=P(D(8,'.05'),bz);
lt(bz,P(480,d));lt(bzt,'.00008');
const fc=D(A(P(72,d),D(P(3,'1.724','1.724','.00334'),'.64')),pw('.64','1.5'));lt(fc,'.092');
const k=4119,c=P(2,1+3*k),v=A(1,P(d,132,c));lt(v,'1.004');
const p=P(d,exp(P(d,1920)),A(P(bz,D(P(2,c),er)),P(bzt,c),P(fc,v)));
lt(p,P(d,'2.1',1+3*k));lt(A(P(1550,p),P('.009',v)),'.1');
function opposite(J,K){
 const N=1+J,st=sub(I('.00384'),D(1,N)),ini=A(P('2.4e7',pw(N,D(1,6))),P(13500,pw(N,D(5,6))));
 const top=A('10.7',P('-.00384',J),P('.0097',K),log(P(128,1550,55000,'.1',ini)));
 return up(D(exp(top),S(P(sub(U,exp(P(-2,st))),sub(U,exp(I('-.0194')))))));
}
for(const [j,k,gate] of [[18432,46,'1.97e-7'],[20480,46,'7.85e-11'],[20480,354,'1.558e-9'],[24576,354,'2.46e-16'],[28672,4119,'2.80e-7'],[32768,4119,'4.35e-14']]){
 let y=opposite(j,k);lt(y,gate);console.log(JSON.stringify([j,k,y]));}
