import {I,U,Z,ONE,rat,add,sub,mul,div,sq,sqrt,neg,exp,scale,toFloat,max,min,fd,cd} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function asinPi(){function at(q){let x=rat(1n,BigInt(q)),s=Z,y=x,xx=sq(x);for(let i=0;i<47;i++){s=(i%2?sub:add)(s,scale(y,1,2*i+1));y=mul(y,xx);}return [s[0]-scale(y,1,95)[1],s[1]];}return sub(scale(at(5),16),scale(at(239),4));}
function upperIncomplete(p,e,s,n) {
 let integral=div(e,s);for(let j=1;j<=p;j++)integral=div(add(scale(e,BigInt(n)**BigInt(j)),scale(integral,j)),s);return integral;
}
export function wideOddPrices(){
 const g=I('.09615'),pi=asinPi(),alpha=scale(sub(I(1114),scale(sqrt(I(3)),3)),1,1693),
  rows=Array.from({length:4},(_,j)=>{const s=rat(1n,BigInt(2500>>j)),M=20*(2500>>j),rate=exp(neg(scale(s,2)));return{s,M,rate:rate[1],e:ONE,v:0n,d:0n};}),cap=rows[0].M;
 for(let n=1;n<=cap;n++){
  const N=BigInt(n),l=alpha[0]*N,r=alpha[1]*N,p=fd(l+ONE/2n,ONE),m=p*ONE;
  if(fd(r+ONE/2n,ONE)!==p)throw Error('undetermined nearest integer');
  const minD=l>m?l-m:(r<m?m-r:0n),maxD=max(r-m,m-l),f=fd(pi[0]*minD,ONE),t=cd(pi[1]*maxD,ONE),
   lower=f-cd(t*t*t,6n*ONE*ONE);
  if(lower<=0n)throw Error('sine bound');
  const inverse=cd(ONE*ONE*ONE,lower*lower);
  for(const row of rows){if(n>row.M)continue;row.e=cd(row.e*row.rate,ONE);let w=cd(row.e*inverse,ONE);row.v+=w;row.d+=N*N*w;}
 }
 const result=[];for(const row of rows){const s=row.s,z=scale(s,2),r=exp(neg(scale(z,row.M))),base=div(U,scale(sq(g),4)),vf=add([row.v,row.v],mul(base,upperIncomplete(2,r,z,row.M))),df=add([row.d,row.d],mul(base,upperIncomplete(4,r,z,row.M)));result.push({denominator:row.M/20,finiteTerms:row.M,normalizedValue:toFloat(scale(mul(s,sqrt(vf)),2))[1],normalizedDerivative:toFloat(scale(mul(sq(s),sqrt(df)),2))[1]});}
 return {target:'(-1114+3sqrt(3))/1693',head:result};}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-A1693-wide-cohomology-prices.mjs'))console.log(JSON.stringify(wideOddPrices(),null,2));
