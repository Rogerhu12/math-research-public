import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,neg,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function weights(){
 return [[3,'1.981211e-8','2.585952e-8'],[7,'2.486505e-8','3.398475e-8']].map(([m,nf,hf])=>{
  const num=s=>{const [a,b]=s.split('e-');return div(I(a),I(10n**BigInt(b)));},nd=num(nf),H=num(hf),de=scale(nd,1,16);
  const S=[Z,Z,Z];
  for(let j=0;j<=m;j++){const n=3*j,o=sqrt(I(1+n*n)),e=exp(neg(scale(o,12))),kernel=div(add(U,e),mul(o,sub(U,e)));
   for(let k=0;k<3;k++)S[k]=add(S[k],scale(kernel,(j?2:1)*(n**(2*k))));}
  const upper=a=>toFloat(a)[1];
  return{m,absoluteEtaUpper:upper(de),metricLogSlopeCurvatureUpper:['1.234','13.261','2499.092'].map(a=>upper(mul(I(a),de))),scalarAndTwoAngularDerivativeUpper:S.map(s=>upper(mul(H,sqrt(s))))};
 });
}
