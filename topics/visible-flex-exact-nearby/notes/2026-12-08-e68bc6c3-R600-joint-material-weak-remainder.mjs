/* R600: complete joint scalar/logmetric weak Taylor coefficients.
   Consumes the R595/R596 actual coefficient envelope; no physical producer is replayed. */
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function jointWeakRawRemainder(jets=null,metric=null){

const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
const sum=(...v)=>v.reduce(add,Z),pw=(v,n,d=1)=>exp(scale(log(v),n,d)),maxI=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const enc=x=>({Q160:x.map(String),decimal:toFloat(x)});
function joint(jets,metric){
 const [z,p,q,h11,h12,h22]=jets.map(I),[g,g1,g2]=metric.map(I);
 if([...jets,...metric].some(x=>I(x)[0]<0n))throw Error('nonnegative inputs');
 const X=I('8.153'),M=I('1.142'),C=I('7.526'),P=I('1.512'),Q=I('.513'),K=I('9.583'),F=I('.001'),v=I('2.218'),w=I('1.723'),d=I('.5688');
 const E=exp(scale(g,2)),Em=sub(E,U),PB=add(P,p),QB=add(Q,q),GB=add(sq(PB),sq(QB)),Gbase=add(sq(P),sq(Q));
 const DX=add(mul(Em,add(X,U)),mul(E,add(h11,mul(g1,PB))));
 const DM=add(mul(Em,M),mul(E,add(h12,mul(g1,QB))));
 const DC=add(mul(Em,add(C,U)),mul(E,add(h22,mul(g1,PB))));
 const Xm=add(X,DX),Mm=add(M,DM),Cm=add(C,DC);
 const Xd=mul(E,add(add(h11,mul(g1,add(P,scale(p,2)))),scale(mul(g,sum(X,U,h11,mul(g1,PB))),2)));
 const Md=mul(E,add(add(h12,mul(g1,add(Q,scale(q,2)))),scale(mul(g,sum(M,h12,mul(g1,QB))),2)));
 const Cd=mul(E,add(add(h22,mul(g1,add(P,scale(p,2)))),scale(mul(g,sum(C,U,h22,mul(g1,PB))),2)));
 const Gm=mul(E,GB),Gd=scale(mul(E,sum(mul(g,GB),mul(PB,p),mul(QB,q))),2);
 const Wdiff=sum(scale(z,2),mul(Em,Gbase),mul(E,sum(scale(mul(P,p),2),scale(mul(Q,q),2),sq(p),sq(q))));
 const Wlow=sub(d,Wdiff);if(Wlow[0]<=0n)throw Error('joint W reserve');
 const Wd=add(scale(z,2),Gd),Vm=add(v,z),Wm=scale(Vm,2);
 const Km=mul(E,add(K,g2)),Kd=mul(E,add(g2,scale(mul(g,add(K,g2)),2)));
 const Fd=sum(mul(Xd,Cm),mul(Xm,Cd),scale(mul(Md,Mm),2),mul(Kd,Wm),mul(Km,Wd)),Fm=add(F,Fd);
 const J=div(U,pw(Wlow,3,2)),J25=div(U,pw(Wlow,5,2)),J35=div(U,pw(Wlow,7,2));
 const Jd=scale(mul(J25,Wd),3,2);
 const Bm=maxI(add(Xm,Mm),add(Cm,Mm)),Bd=maxI(add(Xd,Md),add(Cd,Md));
 const Pd=add(mul(J,Bd),mul(Jd,Bm)),betad=scale(mul(J,Wd),1,2);
 const Um=sum(scale(mul(Km,J),2),scale(mul(Fm,J25),3));
 const Ud=mul(mul(sq(w),E),sum(scale(mul(g,Um),2),scale(mul(Kd,J),2),scale(mul(mul(Km,J25),Wd),3),scale(mul(Fd,J25),3),scale(mul(mul(Fm,J35),Wd),15,2)));
 const Td=mul(w,add(mul(J,sum(mul(Cd,PB),mul(Cm,p),mul(Md,QB),mul(Mm,q))),mul(Jd,add(mul(Cm,PB),mul(Mm,QB)))));
 const Lm=sum(scale(Fm,2),scale(mul(Km,Vm),4),scale(add(Xm,Cm),2),scale(div(mul(Fm,Gm),Wlow),3));
 const Ld=sum(scale(Fd,2),scale(add(mul(Kd,Vm),mul(Km,z)),4),scale(add(Xd,Cd),2),scale(sum(div(mul(Fd,Gm),Wlow),div(mul(Fm,Gd),Wlow),div(mul(mul(Fm,Gm),Wd),sq(Wlow))),3));
 const M0d=mul(mul(sq(w),E),add(mul(J,Ld),mul(add(scale(mul(g,J),2),Jd),Lm)));
 return {jets,metric,Wlow:enc(Wlow),Xm:enc(Xm),Mm:enc(Mm),Cm:enc(Cm),Gm:enc(Gm),Km:enc(Km),Fm:enc(Fm),Pd:enc(Pd),betad:enc(betad),Ud:enc(Ud),Td:enc(Td),M0d:enc(M0d)};
}
if(jets!==null)return joint(jets,metric);
const e=I('.001'),out=joint(Array(6).fill('.001'),Array(3).fill('.001'));
const coefficients=Object.fromEntries(['Pd','betad','Ud','Td','M0d'].map(k=>[k,enc(div(out[k].Q160.map(BigInt),scale(e,2)))]));
const cut=mul(mul(I('1.26'),sqrt(I(2))),mul(coefficients.Pd.Q160.map(BigInt),sqrt(add(sq(sq(I('.01831565'))),sq(sq(I('.009733305')))))));
for(const [key,bound] of Object.entries({Pd:'367',betad:'6.72',Ud:'12930',Td:'831',M0d:'45466'})){
 if(coefficients[key].Q160.map(BigInt)[1]>=I(bound)[0])throw Error('joint bound '+key);
}
if(cut[1]>=I('.228')[0])throw Error('joint cut bound');
return {out,coefficients,twoCutFluxCoefficient:enc(cut)};

}
console.log(JSON.stringify(jointWeakRawRemainder()));
