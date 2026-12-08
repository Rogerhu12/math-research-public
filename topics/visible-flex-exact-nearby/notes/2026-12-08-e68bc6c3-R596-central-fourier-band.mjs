import {I,U,add,sub,mul,div,sq,sqrt,exp,neg,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...a)=>a.reduce(add,I(0)),prod=(...a)=>a.reduce(mul,U),up=a=>toFloat(a)[1];
const check=(a,s)=>{if(a[1]>=I(s)[0])throw Error('upper gate '+s);};
const delta=I('.07158'),amp=exp(mul(I(46),delta)),scale=exp(I('8.586e-12')),first=exp(I('4.293e-12')),dgScaled=I('4.969e-10');
const dp=add(mul(first,prod(amp,I('.00000118'))),mul(sub(first,U),I('1.564')));
const da=add(mul(first,prod(amp,I('.000001'))),mul(sub(first,U),I('1.325')));
const dW=sum(prod(I(2),amp,I('4e-10')),mul(dp,add(I('3.128'),dp)),mul(da,add(I('2.65'),da)));
const dH=sum(mul(sub(scale,U),I('37.02')),mul(scale,sum(mul(amp,I('.000025')),prod(dgScaled,add(I('1.564'),mul(amp,I('.00000118')))))));
check(dW,'.000248');check(dH,'.00072');
// Bounds below round the two old strip tables outwards before perturbing.
const W=I('8.662'),w0=I('.3766'),w=I('1.726'),iw=I('1.112'),P=I('1.565'),A=I('1.326');
const X=I('8.356'),M=I('2.815'),C=I('36.020'),c=I('.0305'),K=I('5.001');
const J=div(U,mul(w0,sqrt(w0))),F=sum(mul(X,C),sq(M),mul(K,W));
const ang=mul(J,div(add(sq(M),mul(K,W)),c)),grad=add(ang,mul(J,M));
const potential=prod(sq(w),J,add(K,div(prod(I(3),add(mul(X,C),sq(M))),w0)));
const g=I('1.236'),gp=I('23'),twoG=mul(I(2),g),dX=add(mul(twoG,add(X,U)),prod(gp,P,iw));
const dC=add(mul(twoG,add(C,U)),prod(gp,P,iw)),dM=add(mul(twoG,M),prod(gp,A,iw));
const dotsW=mul(twoG,add(sq(P),sq(A))),dotsK=add(mul(twoG,K),I('2501'));
const eta=prod(div(sq(w),I(16)),J,sum(mul(C,dX),mul(X,dC),prod(I(2),M,dM),mul(W,dotsK),mul(K,dotsW),
mul(F,sum(twoG,div(prod(I(3),g,add(sq(P),sq(A))),w0),div(dC,c)))));
check(grad,'7300');check(potential,'32000');check(eta,'1260000');
const tail=n=>div(mul(I(2),exp(neg(mul(I(n),delta)))),sub(U,exp(neg(delta))));
const Kmax=708,N=2048,t=tail(Kmax+1),alias=tail(N-Kmax),length=sqrt(I('2.82'));
const field=mul(I('32000'),t);
const param=prod(length,div(I('1260066'),I(3*(Kmax+1))),t);
const aliasFull=mul(alias,add(I('32000'),mul(length,I('1260066'))));
const nearest=(gap,head)=>prod(tail(gap),add(I('7300'),div(sum(I('32000'),prod(length,I('1260066'))),I(3*(gap+head)))));
const out={field:up(field),border:up(param),full:up(add(field,param)),alias:up(aliasFull),
 cross354to1063:up(nearest(709,354)),cross46to755:up(nearest(709,46))};
check(add(field,param),'9e-17');check(aliasFull,'1.5e-34');console.log(JSON.stringify(out));
