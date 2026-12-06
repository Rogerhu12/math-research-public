/** Fixed-point Taylor-Laurent models for full-strip angular transport residuals.
 * A coefficient carries its exact midpoint and a single weighted Wiener error.
 * Every time power is bounded on the real normalized panel [-1,1].
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {complexTimeLaurentConvolution} from './2026-12-06-e68bc6c3-amplitude-exact-time-laurent-convolution.mjs';
const {ONE,as,I,qr,fd,cd,absTop,ex,scalar}=pairedFieldPrimitives(),ab=x=>x<0n?-x:x;
export function completeTimeLaurentModel({order=8,strip='.035',compression='0'}={}){
 const d=I(strip),weights=[ONE],w=n=>{while(weights.length<=n)weights.push(ex(scalar(d,weights.length))[1]);return weights[n];},
  prod=(x,y)=>cd(x*y,ONE),zeroRow=n=>Array(n).fill(0n),zeros=(p,n)=>Array.from({length:p},()=>zeroRow(n));
 function model(re,im,error=0n){
  const K=(re[0].length-1)/2;if(!Number.isInteger(K)||re.length!==im.length||re.length>order+1||error<0n)throw Error('bad finite model');
  let norm=0n;for(let i=0;i<re.length;i++){if(re[i].length!==2*K+1||im[i].length!==2*K+1)throw Error('nonrectangular Laurent model');
   for(let j=-K;j<=K;j++)norm+=prod(ab(re[i][j+K])+ab(im[i][j+K]),w(Math.abs(j)));}
  return {K,re,im,error,norm,total:norm+error};
 }
 const budget=I(compression)[0];
 function enclosure(re,im,error){if(budget<=0n)return model(re,im,error);
  const K=(re[0].length-1)/2,rows=Array(re.length).fill(0n),bands=Array(K+1).fill(0n);
  for(let i=0;i<re.length;i++)for(let j=0;j<=2*K;j++){const n=Math.abs(j-K),v=prod(ab(re[i][j])+ab(im[i][j]),w(n));rows[i]+=v;bands[n]+=v;}
  let i=re.length-1,fr=0n;while(i>0&&fr+rows[i]<=budget){fr+=rows[i--];}if(i+1<re.length){re=re.slice(0,i+1);im=im.slice(0,i+1);}
  let k=K,fc=0n;while(k>0&&fc+bands[k]<=budget){fc+=bands[k--];}
  if(k<K)for(let t=0;t<re.length;t++){re[t].fill(0n,0,K-k);re[t].fill(0n,K+k+1);im[t].fill(0n,0,K-k);im[t].fill(0n,K+k+1);}
  return model(re,im,error+fr+fc);
 }
 function fromIntervals(R,H,fees=0n){
  const n=R[0].length,K=(n-1)/2,p=Math.min(order+1,R.length),re=zeros(p,n),im=zeros(p,n);let e=fees;
  for(let i=0;i<R.length;i++)for(let j=0;j<n;j++){const a=R[i][j],b=H[i][j],weight=w(Math.abs(j-K));
   if(i>order)e+=prod(absTop(a)+absTop(b),weight);else{const x=(a[0]+a[1])>>1n,y=(b[0]+b[1])>>1n;
    re[i][j]=x;im[i][j]=y;e+=prod((a[1]-x)+(b[1]-y),weight);}}
  return enclosure(re,im,e);
 }
 function add(A,B,sign=1){const K=Math.max(A.K,B.K),p=Math.max(A.re.length,B.re.length),n=2*K+1,re=zeros(p,n),im=zeros(p,n),b=BigInt(sign);
  for(let i=0;i<p;i++)for(let j=-K;j<=K;j++){re[i][K+j]=(A.re[i]?.[A.K+j]??0n)+b*(B.re[i]?.[B.K+j]??0n);
   im[i][K+j]=(A.im[i]?.[A.K+j]??0n)+b*(B.im[i]?.[B.K+j]??0n);}
  return model(re,im,A.error+B.error);}
 function multiply(A,B){let fee=prod(A.norm,B.error)+prod(B.norm,A.error)+prod(A.error,B.error),K=A.K+B.K,
  C=complexTimeLaurentConvolution(A.re,A.im,B.re,B.im),p=Math.min(order+1,C.re.length),n=2*K+1,re=zeros(p,n),im=zeros(p,n);
  for(let i=0;i<C.re.length;i++)for(let j=0;j<n;j++){const x=C.re[i][j],y=C.im[i][j],weight=w(Math.abs(j-K));
   if(i>=p)fee+=cd((ab(x)+ab(y))*weight,ONE*ONE);else{const z=fd(x,ONE),t=fd(y,ONE);re[i][j]=z;im[i][j]=t;fee+=cd(((x-z*ONE)+(y-t*ONE))*weight,ONE*ONE);}}
  return enclosure(re,im,fee);}
 function derivative(A){const re=A.im.map(row=>row.map((x,j)=>-BigInt(j-A.K)*x)),im=A.re.map(row=>row.map((x,j)=>BigInt(j-A.K)*x));
  return model(re,im,BigInt(A.K)*A.error);}
 function constant(x){const a=typeof x==='number'?as(x):I(x),z=(a[0]+a[1])>>1n;return model([[z]],[[0n]],a[1]-z);}
 const bound=A=>A.total;
 return {fromIntervals,add,subtract:(a,b)=>add(a,b,-1),multiply,derivative,constant,bound,model,weight:w};
}
