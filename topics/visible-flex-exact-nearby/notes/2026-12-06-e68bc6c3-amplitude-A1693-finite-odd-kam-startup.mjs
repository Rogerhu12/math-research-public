import {I,U,Z,ONE,rat,add,sub,mul,div,sq,sqrt,neg,exp,scale,toFloat,max,min,fd,cd} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function asinPi(){function at(q){let x=rat(1n,BigInt(q)),s=Z,y=x,xx=sq(x);for(let i=0;i<47;i++){s=(i%2?sub:add)(s,scale(y,1,2*i+1));y=mul(y,xx);}return [s[0]-scale(y,1,95)[1],s[1]];}return sub(scale(at(5),16),scale(at(239),4));}
function upperIncomplete(p,e,s,n) {
 let integral=div(e,s);for(let j=1;j<=p;j++)integral=div(add(scale(e,BigInt(n)**BigInt(j)),scale(integral,j)),s);return integral;
}
export function finiteOddPrices(error='.00000000155'){
 const g=I('.09615'),pi=asinPi(),alpha=scale(sub(I(1114),scale(sqrt(I(3)),3)),1,1693),
  rows=Array.from({length:4},(_,j)=>{const s=rat(1n,5000n<<BigInt(j)),M=100000<<j,rate=exp(neg(scale(s,2)));return{s,M,rate:rate[1],e:ONE,v:0n,d:0n};}),cap=rows.at(-1).M;
 for(let n=1;n<=cap;n++){
  const N=BigInt(n),l=alpha[0]*N,r=alpha[1]*N,p=fd(l+ONE/2n,ONE),m=p*ONE;
  if(fd(r+ONE/2n,ONE)!==p)throw Error('undetermined nearest integer');
  const minD=l>m?l-m:(r<m?m-r:0n),maxD=max(r-m,m-l),f=fd(pi[0]*minD,ONE),t=cd(pi[1]*maxD,ONE),
   lower=f-cd(t*t*t,6n*ONE*ONE);
  if(lower<=0n)throw Error('sine bound');
  const inverse=cd(ONE*ONE*ONE,lower*lower);
  for(const row of rows){if(n>row.M)continue;row.e=cd(row.e*row.rate,ONE);let w=cd(row.e*inverse,ONE);row.v+=w;row.d+=N*N*w;}
 }
 const d0=div(pi,mul(sqrt(I(6)),g)),d1=div(pi,mul(sqrt(I(2)),g)),v0=I(error);let E=v0,ds=Z,ks=Z,mx=Z;
 const output=[];for(const row of rows){
   const s=row.s,z=scale(s,2),r=exp(neg(scale(z,row.M))),base=div(U,scale(sq(g),4)),
    vf=add([row.v,row.v],mul(base,upperIncomplete(2,r,z,row.M))),df=add([row.d,row.d],mul(base,upperIncomplete(4,r,z,row.M))),
    D0=scale(mul(s,sqrt(vf)),2),D1=scale(mul(sq(s),sqrt(df)),2),t=div(E,sq(s)),dv=mul(D1,t),K=mul(D0,t),dk=mul(dv,add(U,div(scale(E,16),s)));
   if(K[1]>=I('.125')[0]||dk[1]>=I('.3')[0]||E[1]>=scale(s,1,16)[0])throw Error('startup inverse budget');
   ds=add(ds,dv);ks=add(ks,dk);mx=[0n,max(mx[1],K[1])];
   output.push({sigma:toFloat(s),finiteTerms:row.M,valueConstant:toFloat(D0)[1],derivativeConstant:toFloat(D1)[1],newOutputDerivativeFee:toFloat(dv)[1],newInputDerivativeFee:toFloat(dk)[1]});
   E=mul(scale(dv,2),E);
 }
 const s=scale(rows.at(-1).s,1,2),q=div(mul(scale(d1,8),E),sq(s));
 if(q[1]>=I('.5')[0])throw Error('uniform all-frequency tail');
 let sum=Z,p=q;for(let j=0;j<5;j++){sum=add(sum,p);p=sq(p);}sum=add(sum,div(p,sub(U,p)));
 ds=add(ds,scale(sum,1,8));ks=add(ks,mul(scale(sum,1,8),add(U,div(U,d1))));
 if(exp(ks)[1]>=I('1.5')[0]||exp(ds)[1]>=I('1.5')[0])throw Error('common analytic chart');
 return {target:'(-1114+3 sqrt(3))/1693',normalizedStrip:'.0006',requiresAlreadyLockedRotation:true,requiredComplexEvenDefectUpper:toFloat(v0)[0],head:output,
  maximumInputShiftOverSigma:toFloat(mx)[1],tailInitialNewtonScalar:toFloat(q)[1],outputRealDerivative:[toFloat(sub(U,ds))[0],toFloat(exp(ds))[1]],
  inputRealDerivative:[toFloat(sub(U,ks))[0],toFloat(exp(ks))[1]],physicalChangesNormalizedStrip:'.00006666666666666'};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-A1693-finite-odd-kam-startup.mjs'))console.log(JSON.stringify(finiteOddPrices(),null,2));