import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,neg,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...xs)=>xs.reduce(add,Z),hi=x=>toFloat(x)[1],T=I('11.96'),delta=I('5.694558e-7'),nu=I('7.860204e-10');
const source=sum(I('2.435295e-13'),I('1.724e-16'),I('4.804e-15'),I('4.692e-15'),I('1e-15'));
function embeddings(m,interior){
 const S=[Z,Z,Z];
 for(let j=0;j<=m;j++){
  const a=sqrt(I(1+9*j*j)),p=exp(neg(scale(mul(T,a),2))),side=exp(neg(mul(I('9.32'),a)));
  const G=interior?div(sq(add(U,side)),scale(mul(a,sub(U,p)),2)):div(add(U,p),mul(a,sub(U,p)));
  for(let k=0;k<3;k++)S[k]=add(S[k],scale(G,(j?2:1)*(3*j)**(2*k)));
 }
 return S.map(sqrt);
}
const rows=[3,7].map((m,i)=>{
 const M=I(['4690.576','3091.614'][i]),base=I(['6.140770e-8','5.205175e-8'][i]),fix=mul(M,add(source,mul(delta,base))),plus=add(fix,base);
 return {m,nonbase:hi(source),differenceFromBaseCorrectionAndThreeDirections:hi(fix),basePlusDefect:hi(plus),whole:embeddings(m,false).map(hi),negative:embeddings(m,true).map(hi)};
});
console.log(JSON.stringify(rows,null,2));