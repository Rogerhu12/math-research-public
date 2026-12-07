import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const rp=(x,n,d=1)=>exp(scale(log(x),n,d));
const rup=x=>[x[1],x[1]],rlo=x=>[x[0],x[0]],rmax=(x,y)=>x[1]>=y[1]?rup(x):rup(y),rmin=(x,y)=>x[1]<=y[1]?rup(x):rup(y);
export const currentRadialParameters=[
 {side:'south',A:'.0013692494643700',p:'2.738515',V:'1.097297',R:'.411811',r:'17.199',qmin:'1.0070',qmax:'1.008',v:'2.520',d:'1.94',m:'.79296',M:'1.56354',B:'20.365',L:'2.948621',bands:['14.929','13.818','16.291','12.989','5.152','6.278','8.356','11.755','17.199','.003681']},
 {side:'north',A:'.0006574583502205',p:'1.314920',V:'67.316871',R:'3.224214',r:'82.779',qmin:'.9195',qmax:'.921',v:'1.297',d:'.939',m:'.88214',M:'1.16503',B:'9.846',L:'1.669122',bands:['11.795','5.897','13.806','42.465','76.549','82.779','72.450','24.095','7.511','13.063']}];
function lowerS32(x){
 let term=x,S=x,D=U;const x3=mul(sq(x),x);
 for(let n=1;n<=32;n++){term=div(mul(term,x3),I(3*n*(3*n+1)));S=add(S,term);D=add(D,div(scale(term,3*n+1),x));}
 return {S:rlo(S),D:rlo(D)};
}
export function actualRadialTail(c,lambda){
 const A=I(c.A),V=I(c.V),R=I(c.R),p=I(c.p),X=mul(A,lambda),alpha=sub(sub(U,div(scale(R,2),lambda)),div(V,sq(lambda)));
 if(X[0]<U[0]||alpha[0]<=0n)return null;
 const {S,D}=lowerS32(X),b=add(div(lambda,S),div(R,D));
 return mul(p,add(add(div(scale(V,9,16),lambda),div(b,D)),div(sq(add(div(scale(V,3,4),mul(lambda,sqrt(lambda))),mul(b,sqrt(div(I(2),lambda))))),alpha)));
}
function bandBound(c,lower,upper){
 const ends=[0,16,32,64,128,256,512,1024,2048,4096,8192];let ans=Z;
 for(let i=0;i<c.bands.length;i++)if(upper[1]>=I(ends[i])[0]&&lower[0]<=I(ends[i+1])[1])ans=rmax(ans,I(c.bands[i]));
 if(upper[1]>=I(8192)[0])ans=rmax(ans,actualRadialTail(c,I(8192)));
 ans=rmin(ans,I(c.r));
 if(lower[0]>0n){const tail=actualRadialTail(c,rlo(lower));if(tail)ans=rmin(ans,tail);}
 return ans;
}
function radialLowPrefixes(c,orders){
 const v=I(c.v),qmin=I(c.qmin),cut=new Set([0,1,2,...orders]);for(let j=3;j<=32;j++)cut.add(j);
 for(let p=5;2**p<orders.at(-1);p++)for(let t=1;t<=32;t++)cut.add(2**p+t*2**p/32);
 const grid=[...cut].filter(j=>j<=orders.at(-1)).sort((a,b)=>a-b),prefix={},blocks=[];let ans=Z,worst=null;
 for(let i=0;i<grid.length-1;i++){
  const lo=grid[i],hi=grid[i+1],lower=lo<2?Z:scale(rp(I(lo),2,3),2),upper=rp(div(add(scale(sq(I(hi)),9),v),sq(qmin)),1,3),R=bandBound(c,lower,upper),
   price=mul(add(sq(I(hi)),scale(v,2,9)),R);
  if(price[1]>ans[1]){ans=rup(price);worst={lo,hi,rawUpper:toFloat(R)[1],lambdaLower:toFloat(lower)[0],lambdaUpper:toFloat(upper)[1]};}
  if(orders.includes(hi))prefix[hi]={moment:ans,worst};
 }
 return {prefix,blocks:grid.length-1};
}
export function priceActualRadialInLabelFourier(){
 const orders=[65536,262144,1048576,4194304,16777216],rows=[],constants=[];
 for(const c of currentRadialParameters){
  const v=I(c.v),a=div(scale(I(c.B),5,6),rp(I(c.m),2,3)),l1=rp(I(c.M),4,3),beta2=rp(add(U,scale(v,1,9)),1,3),
   Qe=div(rp(div(I(c.qmax),I(3)),2,3),I(c.d)),low=radialLowPrefixes(c,orders),coeffs={};
  for(const K of orders){
   const lambda=rlo(scale(rp(I(K),2,3),2));if(mul(lambda,I(c.A))[0]<I(2)[1])throw Error('lambda B monotonicity gate');
   coeffs[K]=mul(actualRadialTail(c,lambda),rp(I(K),2,3));
  }
  constants.push({side:c.side,blocks:low.blocks,tailCoefficients:orders.map(K=>({K,Q160:coeffs[K].map(String),upper:toFloat(coeffs[K])[1],lowDerivativeSquaredQ160:low.prefix[K].moment.map(String),worst:low.prefix[K].worst}))});
  for(const J of [16777216,33554432,67108864,134217728,268435456]){
   const j=I(J),f=mul(rp(j,-1,6),I(c.L));let best=null;
   for(const K of orders){
    const ell=mul(rp(j,-5,6),add(mul(a,sqrt(I(c.r))),mul(l1,sqrt(low.prefix[K].moment)))),
     hi=mul(sq(f),mul(mul(beta2,coeffs[K]),rp(add(U,div(add(U,scale(v,1,9)),sq(I(K)))),1,3))),
     total=mul(Qe,add(sq(ell),hi));
    if(!best||total[1]<best.total[1])best={K,total,low:sq(ell),high:hi};
   }
   rows.push({side:c.side,J,K:best.K,lowColumnSquaredQ160:best.low.map(String),highColumnSquaredQ160:best.high.map(String),priceQ160:best.total.map(String),upper:toFloat(best.total)[1]});
  }
 }
 return {status:'Same actual R556 nonlinear point: full radial D0-minus-Airy in true label Fourier; every middle spectral order retained',parameters:currentRadialParameters,constants,rows};
}
