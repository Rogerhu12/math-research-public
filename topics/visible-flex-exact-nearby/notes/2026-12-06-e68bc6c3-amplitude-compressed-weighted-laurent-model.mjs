/** Directed weighted Q128 Laurent model with complete angular support on a complex strip. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {complexTimeLaurentConvolution} from './2026-12-06-e68bc6c3-amplitude-exact-time-laurent-convolution.mjs';
const {ONE,I,as,cd,absTop,ex}=pairedFieldPrimitives(),abs=n=>n<0n?-n:n;
function rows(p,n){return Array.from({length:p},()=>Array(n).fill(0n));}
export function weightedCircleLaurent({strip='.004',order=7,minimumProductWidth=96,compression='0.0000000000000000002'}={}){
 const budget=I(compression)[0],cp=(a,b)=>cd(a*b,ONE),base=ex(I(strip))[1],W=[ONE],small=[65536n];
 function weight(n){n=Math.abs(n);while(W.length<=n){const v=cp(W.at(-1),base);W.push(v);small.push(cd(v*65536n,ONE));}return W[n];}
 function weighted(a,n){if(!a)return 0n;const j=Math.abs(n);if(j>=small.length)weight(j);return (a*small[j]+65535n)>>16n;}
 function model(re,im,error=0n,support=(re[0].length-1)/2){
  const K=(re[0].length-1)/2;if(!Number.isInteger(K)||!Number.isSafeInteger(support)||support<K||re.length!==im.length||error<0n)throw Error('invalid real Laurent polynomial');
  let norm=0n;for(let i=0;i<re.length;i++){if(re[i].length!==2*K+1||im[i].length!==2*K+1)throw Error('nonrectangular real model');
   for(let j=0;j<re[i].length;j++)norm+=weighted(abs(re[i][j])+abs(im[i][j]),j-K);}
  return {K,support,re,im,norm,error,total:norm+error};
 }
 function compact(re,im,error,support){
  const K=(re[0].length-1)/2;let degree=re.length-1,k=K,paidTime=0n,paidAngle=0n;
  while(degree>0){let s=0n;for(let j=0;j<re[degree].length;j++)s+=weighted(abs(re[degree][j])+abs(im[degree][j]),j-K);
   if(s+paidTime>budget)break;paidTime+=s;degree--;}
  while(k>Math.min(K,minimumProductWidth)){let s=0n;for(let i=0;i<=degree;i++)
   s+=weighted(abs(re[i][K-k])+abs(im[i][K-k])+abs(re[i][K+k])+abs(im[i][K+k]),k);
   if(s+paidAngle>budget)break;paidAngle+=s;k--;}
  const crop=z=>z.slice(0,degree+1).map(row=>k===K?row:row.slice(K-k,K+k+1));
  return model(crop(re),crop(im),error+paidAngle+paidTime,support);
 }
 function fromIntervals(R,H,fees=0n){
  const K=(R[0].length-1)/2,p=Math.min(order+1,R.length),n=2*K+1,re=rows(p,n),im=rows(p,n);let e=fees;
  for(let i=0;i<R.length;i++)for(let j=0;j<n;j++){const a=R[i][j],b=H[i][j];if(i>=p){e+=weighted(absTop(a)+absTop(b),j-K);continue;}
   const x=(a[0]+a[1])>>1n,y=(b[0]+b[1])>>1n;re[i][j]=x;im[i][j]=y;e+=weighted(a[1]-x+b[1]-y,j-K);}
  return compact(re,im,e,K);
 }
 function add(A,B,s=1){
  const K=Math.max(A.K,B.K),p=Math.max(A.re.length,B.re.length),n=2*K+1,re=rows(p,n),im=rows(p,n),sign=BigInt(s);
  for(const [a,sg] of [[A,1n],[B,sign]])for(let i=0;i<a.re.length;i++)for(let j=-a.K;j<=a.K;j++){
   re[i][K+j]+=sg*a.re[i][a.K+j];im[i][K+j]+=sg*a.im[i][a.K+j];}
  return compact(re,im,A.error+B.error,Math.max(A.support,B.support));
 }
 function multiply(A,B){
  const k=A.K+B.K,n=2*k+1,res=complexTimeLaurentConvolution(A.re,A.im,B.re,B.im),p=Math.min(order+1,res.re.length),re=rows(p,n),im=rows(p,n);
  let rem=0n;
  for(let i=0;i<res.re.length;i++)for(let j=0;j<n;j++){const x=res.re[i][j],y=res.im[i][j];
   if(i>=p)rem+=weighted(abs(x)+abs(y),j-k);else{const a=x>>128n,b=y>>128n;re[i][j]=a;im[i][j]=b;rem+=weighted((x-(a<<128n))+(y-(b<<128n)),j-k);}}
  return compact(re,im,cd(rem,ONE)+cp(A.norm,B.error)+cp(B.norm,A.error)+cp(A.error,B.error),A.support+B.support);
 }
 function derivative(A){
  const re=A.im.map(row=>row.map((x,j)=>-BigInt(j-A.K)*x)),im=A.re.map(row=>row.map((x,j)=>BigInt(j-A.K)*x));
  return model(re,im,BigInt(A.support)*A.error,A.support);
 }
 function constant(x){const a=typeof x==='number'?as(x):I(x),z=(a[0]+a[1])>>1n;return model([[z]],[[0n]],a[1]-z);}
 if(ONE!==1n<<128n)throw Error('requires Q128 fixed point');
 return {fromIntervals,add,subtract:(a,b)=>add(a,b,-1),multiply,derivative,constant,bound:a=>a.total,model,weight};
}
