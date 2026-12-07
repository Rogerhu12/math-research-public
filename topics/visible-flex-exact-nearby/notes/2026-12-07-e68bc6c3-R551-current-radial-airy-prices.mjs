import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function lowerAiryS(x,terms=32){
 let term=x,S=x,dS=U,p=1;
 const x3=mul(sq(x),x);
 for(let n=1;n<=terms;n++){
  term=div(mul(term,x3),I(3*n*(3*n+1)));p=3*n+1;S=add(S,term);dS=add(dS,div(scale(term,p),x));
 }
 return {S:[S[0],S[0]],dS:[dS[0],dS[0]]};
}
export function priceCurrentRadialAiryRemainder(){
 const constants=[{side:'south',V:'1.097297',R:'.411811',a:'.001369249464719',rootScale:'2.738515',d:'1.94'},
 {side:'north',V:'67.316863',R:'3.224214',a:'.000657458355467',rootScale:'1.314920',d:'.939'}],rows=[];
 for(const J of [262144,524288,1048576,2097152,4194304,8388608,16777216,33554432,67108864,134217728])for(const c of constants){
  const lambda=scale(exp(scale(log(I(J)),2,3)),2),X=mul(lambda,I(c.a));
  if(X[0]<I(1)[1])throw Error('monotone Airy tail price starts below X=1');
  const {S,dS}=lowerAiryS(X),V=I(c.V),R=I(c.R),
    reserve=sub(sub(U,div(scale(R,2),lambda)),div(V,sq(lambda))),
    boundary=add(div(lambda,S),div(R,dS)),
    error=add(add(div(scale(V,9,16),lambda),div(boundary,dS)),div(sq(add(div(scale(V,3,4),mul(lambda,sqrt(lambda))),mul(boundary,sqrt(div(I(2),lambda))))),reserve));
  if(reserve[0]<=0n)throw Error('zero entrance comparison is not coercive');
  const index=mul(div(I(c.rootScale),I(c.d)),mul(div(sqrt(lambda),scale(sqrt(I(2)),2)),error)),
    rawAtJ=mul(I(c.rootScale),error);
  rows.push({side:c.side,J,lambdaQ160:lambda.map(String),minimumLangerDistanceQ160:X.map(String),coercivityLower:toFloat(reserve)[0],rawAtThresholdUpper:toFloat(rawAtJ)[1],wholeTailIndexWeightQ160:index.map(String),wholeTailIndexWeightUpper:toFloat(index)[1]});
 }
 return {status:'Directed all-frequency tail bounds for D0 minus its exact Airy term and exact order-zero curvature correction',normalization:'sup j |D0-r_A*kappa1^(1/3)*nu^(2/3)-kappa2/(5*kappa1)|/D0 for j>=J; nu^2>=8j^2',terms:32,rows};
}
