// Prices for the full one-foot primitive on the two R540 candidates.
import {I,U,add,sub,mul,div,scale,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function moderatePrimitive() {
 const P=(...v)=>v.reduce(mul,U),A=(...v)=>v.reduce(add,I(0)),upper=x=>toFloat(x)[1],lower=x=>toFloat(x)[0];
 const old=I('.008'),R=I('.00027'),r=I('.00025'),Hlo=I('.54'),Hhi=I('1.46'),margin=I('.000525'),E=I('.00002303');
 if(upper(mul(margin,I('1.141')))>=.00060319||lower(mul(margin,Hlo))<=upper(R))throw Error('northern inverse');
 const xn=div(R,Hlo),y=div(add(xn,E),I('.39464')),x=mul(y,I('2.55')),J=div(E,sub(I('.00310'),add(xn,E)));
 const Xp=div(U,P(Hlo,sub(U,J),I('.39464'),I('.39'))),Xlo=div(U,P(Hhi,add(U,J),I('2.531'),I('2.55')));
 const W=I('.568'),q=div(P(I('1.723'),I('17')),sqrt(W)),qi=div(sqrt(I('7.002')),P(I('.9987'),I('.243'))),z=sqrt(I('.914')),zi=div(U,sqrt(I('.00000227')));
 const Wtheta=div(scale(A(P(I('5.71'),I('2.56')),P(I('1.95'),I('17'))),2),W);
 const det=A(P(I('18.10'),I('17')),sq(I('2.56'))),g=A(I('.39'),div(P(I(2),I('5.71'),det),P(W,I('.243'))));
 const F=A(det,P(I(3),I('7.002'))),w3WV=P(I('1.723'),sq(I('1.723')),A(div(I(6),sqrt(W)),div(scale(F,3),P(W,sqrt(W)))));
 const L=div(I('20.56'),scale(I('.00000227'),2)),D=A(div(P(q,sq(add(L,g)),zi),I(8)),scale(P(w3WV,zi),1,2),scale(P(z,qi,sq(Wtheta)),1,8));
 const mid=P(D,Xp,I('1.561'));
 const t=I('.0001'),cut=I('.000001'),kap=I('21.1'),kl=I('2.09'),C=I('.475'),Q=I('2.51'),Wt=I('4.46'),Wb=I('.595'),wt=I('1.61');
 const drift=I('2.09'),speed=scale(add(drift,div(sqrt(mul(t,kap)),C)),3),xRoot=add(x,mul(t,speed));
 const Jroot=mul(Xp,exp(div(mul(t,speed),sub(old,xRoot))));
 const Ltheta=div(scale(Wt,3),mul(sub(old,xRoot),Wb)),Gt=A(I('.41'),div(Wt,P(I('.0003'),Wb)),mul(drift,Ltheta));
 const tL=scale(add(U,div(mul(t,kap),P(I('.0003'),kl))),1,2);
 const B=P(Jroot,A(div(P(Q,sq(add(tL,mul(t,Gt)))),scale(sqrt(kl),8)),div(P(sq(t),wt,Wt,I('121')),scale(sqrt(kl),2)),div(P(t,sq(t),sqrt(kap),sq(Ltheta)),scale(C,8))));
 const T=sqrt(cut),Rsig=I('.01'),fp=mul(B,A(div(I(2),P(I(3),cut,T)),div(I(2),P(t,T)),div(scale(T,2),P(sq(t),sub(U,div(T,Rsig))))));
 const loss=sub(R,r),face=scale(A(div(Wt,P(I(2),Wb,loss)),scale(A(div(Xp,mul(Xlo,loss)),div(Q,mul(C,loss))),5,36)),3);
 const total=A(mid,scale(fp,2),face);
 const tails=[65536,98304,131072,196608,262144].map(J=>{
   // exp(-x) is bounded by (1+x/8192)^(-8192) without any underflow branch.
   let a=div(U,add(U,scale(r,2*J,8192)));for(let j=0;j<12;j++)a=sq(a);
   return {J,halfWeightedHankel:upper(P(mul(total,a),a))};
 });
 return {fullComplexWidth:'.00025',largerWidth:'.00027',materialWidth:upper(x),mobiusWidth:upper(y),rayDerivativeUpper:upper(Xp),rayDerivativeLower:lower(Xlo),middle:upper(mid),rootRayWidth:upper(xRoot),rootJacobian:upper(Jroot),eachFinitePart:upper(fp),faces:upper(face),fullPrimitive:upper(total),tails};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-single-leg-primitive.mjs'))console.log(JSON.stringify(moderatePrimitive(),null,2));