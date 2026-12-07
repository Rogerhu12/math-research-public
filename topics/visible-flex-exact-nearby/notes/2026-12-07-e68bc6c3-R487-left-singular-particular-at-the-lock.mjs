import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,neg,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const nuRows=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R487-positive-response-at-the-lock-receipt.json',import.meta.url),'utf8')).results;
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
 const M=I(['4690.576','3091.614'][i]),base=I(['2.585952e-8','3.398475e-8'][i]),fix=mul(M,add(source,mul(delta,base))),plus=add(fix,base);
 const row=nuRows[i],E=I(row.fullRadialResponseH1Error),h=add(I(row.fullTrialH1),E),field=add(plus,mul(nu,h)),absEta=add(neg(I(row.eta)),scale(E,1,16)),eta=add(scale(add(fix,I(['1.981211e-8','2.486505e-8'][i])),1,16),mul(nu,absEta)),c=I('8.959390e-11'),norm=add(field,I('3.100244e-10')),negCost=embeddings(m,true),w=I('.9987');
 return {m,weightedMetricCurvature:hi(mul(eta,I('1833.044332'))),unitPositiveResponse:hi(h),newtonH1:hi(norm),etaComponent:hi(eta),distanceFromBaseAndSelected:hi(add(fix,mul(nu,E))),wholeValue:hi(add(c,mul(embeddings(m,false)[0],field))),negativeValue:hi(add(c,mul(negCost[0],field))),negativeSlopeOverW:hi(div(mul(negCost[1],field),w)),negativeThetaThetaOverW2:hi(div(mul(negCost[2],field),sq(w))),nonbase:hi(source),differenceFromBaseCorrectionAndThreeDirections:hi(fix),basePlusDefect:hi(plus),whole:embeddings(m,false).map(hi),negative:embeddings(m,true).map(hi)};
});
console.log(JSON.stringify(rows,null,2));