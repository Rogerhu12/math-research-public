import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=Q;
const S=(...t)=>t.reduce(add,Z),P=(...t)=>t.reduce(mul,U),rt=x=>sqrt(I(x)),lo=(a,b)=>a[1]<b[1]?a:b;
const T=rt('11.971'),w=I('1.725'),g=I('1.235'),gn=I('13.261'),ng=mul(gn,I('1.454')),k=I('5.000001'),b=I('.24320');
const s=I('.07158'),r=I('.0165'),t=log(I('1.01')),J=x=>div(U,mul(x,sqrt(x)));
const wide={pw:I('1.565'),aw:I('1.326'),X:I('8.356'),M:I('2.815'),C:I('36.021'),W:I('8.662'),v:I('6.44'),j:J(I('.37667'))};
const narrow={pw:I('1.516'),C:I('7.526'),j:J(I('.5683'))};
const H=I('.000055'),dW=I('.0000102');
const Fb=I('1.885e-9'),power=div(r,s),Fbn=exp(add(mul(sub(U,power),log(Fb)),mul(power,log(I(353)))));
const F=S(Fbn,P(H,I('7.525')),P(H,I('8.152')),P(I(2),H,I('1.141')),scale(sq(H),2),P(k,dW),P(I('1e-7'),I('7.003')));
const narrowT=div(mul(narrow.j,F),b),etaVal=P(narrowT,sq(w),S(P(gn,narrow.pw),P(I(2),g,add(U,narrow.C))));
const Fwide=S(P(wide.X,wide.C),sq(wide.M),P(k,wide.W));
const VV=P(sq(w),wide.j,S(scale(k,2),div(scale(Fwide,3),I('.37667'))));
const dg=P(w,wide.j,S(P(wide.pw,wide.C),P(wide.aw,wide.M)));
const val=P(sq(w),wide.j,S(scale(S(wide.X,wide.C,P(I(2),k,wide.v)),2),P(Fwide,S(U,div(scale(wide.v,6),I('.37667'))))));
const geom=mul(wide.j,S(wide.C,wide.M)); // C exceeds X, across either gradient direction.
const weight=(m,width)=>exp(scale(width,-m));
function one(m){
 const o=rt(1+9*m*m),v=div(U,o),h=div(U,sqrt(o)),p=lo(I('.0000883871'),P(I('1.0000161'),S(P(I(2450),h,weight(m,log(I('1.04')))),P(I('2.1e-9'),sqrt(o),weight(m,t)))));
 const raw=P(rt(2),weight(m-46,s),sqrt(S(sq(geom),sq(mul(VV,v)))));
 const type=P(rt(2),weight(m-46,r),narrowT);
 const fld=S(raw,type,p);
 const eta=S(P(rt(2),weight(m,s),I('.0625'),S(div(ng,sqrt(I('.37667'))),P(v,S(mul(ng,dg),P(g,T,val))))),
 P(rt(2),weight(m,r),I('.0625'),v,T,etaVal),P(I('3.566e-6'),weight(m,t),h));
 const kap=P(rt(2),weight(m,s),I(66),T,v);
 const a=I('.43'),anchor=P(I('1.000008'),I(m),sub(U,sq(a)),weight(m-1,sub(Z,log(a))),sqrt(div(I(2),sub(U,sq(scale(a,m+1,m))))));
 return [m,...[raw,type,p,eta,kap,sqrt(S(sq(fld),sq(eta),sq(kap))),sqrt(S(sq(fld),sq(anchor)))].map(x=>toFloat(x)[1])];
}
console.log(JSON.stringify({Fbn:toFloat(Fbn)[1],F:toFloat(F)[1],narrowT:toFloat(narrowT)[1],rows:[256,355,512,768,1024,1536,2048,4096].map(one)}));