import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
{
const P=(...x)=>x.reduce(mul,U),S=(...x)=>x.reduce(add,Z),w=I('1.725'),W=I('.63'),J=div(U,mul(W,sqrt(W))),ga=I('5.1e-12'),a=I('1.18e-6'),b=I('1.e-6'),v=I('4e-10'),K=I(5),C=I('7.525'),X=I('8.152'),M=I('1.141'),V=I('2.214'),pd=I('1.515'),ad=I('.515'),T=sqrt(I('11.971')),o=sqrt(I(19882));
const dw=S(scale(v,2),P(a,S(scale(pd,2),a)),P(b,S(scale(ad,2),b))),dJ=div(P(I('1.5'),J,dw),W),dk=I('1e-7'),dH=I('.000025'),de=I('1.1e-11');

const dc=S(P(J,dH),P(dJ,C)),ds=S(P(J,dH),P(dJ,M)),dx=S(P(J,dH),P(dJ,X)),dmat=S(dc,ds,dx),raw=I('.03'),dm=S(P(I(2),sq(w),S(P(J,dk),P(K,dJ),P(K,J,de))),div(P(I(3),raw),W));

const dF=div(P(I('.5'),J,dw),U),dP=P(w,S(P(a,S(I('3.211'),dc)),P(pd,dc),P(b,S(I('.422'),ds)),P(ad,ds),P(ga,I(6))));

const dKJV=S(P(dk,J,V),P(K,dJ,V),P(K,J,v)),dpot=P(I(2),sq(w),S(dx,dc,scale(dKJV,2),P(de,J,S(X,C,scale(P(K,V),2))))),dEta=S(P(I('13.261'),dP),P(I('1.235'),dpot),P(I('1.235'),raw,S(U,div(scale(V,6),W))));

const a0=S(dmat,div(dm,o)),m0=scale(S(P(I('13.261'),I('1.454'),dF),div(P(T,dEta),o)),1,16);

console.log(JSON.stringify([dw,dJ,dmat,dm,dP,dpot,dEta,a0,m0,sqrt(S(sq(a0),sq(m0)))].map(x=>toFloat(x)[1])));

}
{
const P=(...x)=>x.reduce(mul,U),S=(...x)=>x.reduce(add,Z),o=sqrt(I(19882)),T=sqrt(I('11.971')),theta=div(sqrt(I(2)),exp(P(I(47),I('.07158'))));
const a=I('1.605'),b=I('.421'),c=I('2.061'),g=scale(S(a,c,sqrt(S(sq(sub(a,c)),scale(sq(b),4)))),1,2);
const field=sqrt(add(sq(g),sq(div(I(64),o)))),c1=P(I('13.261'),I('1.454'));
const eta=scale(P(theta,S(P(c1,I('1.64')),div(S(P(T,I('1.235'),I(2860)),P(c1,I(454))),o))),1,16);
const kap=div(P(theta,T,I(66)),o);
const unk=P(I('8.69846e-12'),sqrt(S(sq(field),sq(eta),sq(kap))));
const known=S(I('3.006169e-12'),P(I('2.207085e-7'),I('2.798161e-6'))),frozen=P(kap,S(I('4.362e-14'),I('1.223e-17'),P(I('2.207085e-7'),I('9.551e-12'))));
const terms=[unk,known,P(I('.01'),I('2.823183e-11')),frozen,I('8.441e-13'),I('2.742e-12'),I('1.155e-13')];
console.log(JSON.stringify([g,field,eta,kap,...terms,S(...terms)].map(t=>toFloat(t)[1])));

}
