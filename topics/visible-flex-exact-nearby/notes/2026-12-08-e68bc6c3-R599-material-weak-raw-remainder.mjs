/* R599: a new material weak norm for the raw nonlinear Gauss remainder.
   The R595 coefficient envelope is consumed; no root or old physical observer is rerun. */
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function weakRawRemainder(input=null){

const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
const sum=(...a)=>a.reduce(add,Z),pow=(v,n,d=1)=>exp(scale(log(v),n,d));
const maxI=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const enc=x=>({Q160:x.map(String),decimal:toFloat(x)});
function price(input){
 const [z,p,a,h11,h12,h22]=input.map(I);
 if([z,p,a,h11,h12,h22].some(x=>x[0]<0n))throw Error('Nonnegative jet upper bounds required');
 const P=I('1.512'),Q=I('.513'),X=I('8.153'),M=I('1.142'),C=I('7.526'),K=I('9.583'),d=I('.5688'),F=I('.001');
 const B=maxI(add(X,M),add(C,M)),HB=maxI(add(h11,h12),add(h22,h12));
 const LW=sum(scale(z,2),scale(mul(P,p),2),scale(mul(Q,a),2)),QW=add(sq(p),sq(a));
 const lower=sub(d,add(LW,QW));if(lower[0]<=0n)throw Error('W reserve');
 const DW=add(LW,scale(QW,2));
 const LF=sum(mul(C,h11),mul(X,h22),scale(mul(M,h12),2),mul(K,LW));
 const QF=sum(mul(h11,h22),sq(h12),mul(K,QW));
 const DF=add(LF,scale(QF,2)),Fmax=sum(F,LF,QF);
 const jm=div(U,pow(lower,3,2)),j25=div(U,pow(lower,5,2)),j35=div(U,pow(lower,7,2));
 const adot=add(mul(jm,HB),scale(mul(mul(j25,DW),add(B,HB)),3,2));
 const bdot=sum(scale(mul(mul(K,j25),DW),3),scale(mul(j25,DF),3),scale(mul(mul(Fmax,j35),DW),15,2));
 return {input,lower:enc(lower),LW:enc(LW),QW:enc(QW),DW:enc(DW),LF:enc(LF),QF:enc(QF),DF:enc(DF),Fmax:enc(Fmax),adot:enc(adot),bdot:enc(bdot)};
}
if(input)return price(input);
const e=I('.001'),u=price(Array(6).fill('.001'));
const a=u.adot.Q160.map(BigInt),b=u.bdot.Q160.map(BigInt),halfA=div(a,scale(e,2)),halfPotential=div(mul(sq(I('1.723')),b),scale(e,2));
const cS=I('.01831565'),cN=I('.009733305');
const boundaryCoefficient=mul(mul(I('1.26'),sqrt(I(2))),mul(halfA,sqrt(add(sq(sq(cS)),sq(sq(cN))))));
if(halfA[1]>=I(181)[0]||halfPotential[1]>=I(2551)[0]||boundaryCoefficient[1]>=I('.112')[0])throw Error('Strict weak remainder gate');
return {uniform:u,halfGradientCoefficient:enc(halfA),halfPotentialCoefficient:enc(halfPotential),twoCutFluxCoefficient:enc(boundaryCoefficient)};

}
console.log(JSON.stringify(weakRawRemainder()));
