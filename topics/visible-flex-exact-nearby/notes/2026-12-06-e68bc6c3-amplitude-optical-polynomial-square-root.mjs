/** A finite (deliberately chosen) square-root polynomial on a real material subcell.
 * Acceptance uses its complete exact square, independent of interpolation/FFT roundoff. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,as}=pairedFieldPrimitives();
const plans=new Map();
function plan(n,d){
 const key=n+'|'+d;if(plans.has(key))return plans.get(key);
 const tw=Float64Array.from({length:n},(_,j)=>Math.cos(2*Math.PI*j/n)),sw=Float64Array.from({length:n},(_,j)=>Math.sin(2*Math.PI*j/n)),
 rev=new Int32Array(n);if(n&(n-1)||n<8)throw Error('bad angular Fourier grid');for(let j=1;j<n;j++)rev[j]=(rev[j>>1]>>1)+(j%2)*n/2;
 function fft(re,im,inv){for(let i=0;i<n;i++){const j=rev[i];if(j>i){[re[j],re[i]]=[re[i],re[j]];[im[i],im[j]]=[im[j],im[i]];}}
  for(let m=2;m<=n;m*=2){const h=m>>1,k=n/m;for(let a=0;a<n;a+=m)for(let j=0;j<h;j++){const i=a+j,l=i+h,c=tw[k*j],s=(inv?1:-1)*sw[k*j],v=c*re[l]-s*im[l],w=s*re[l]+c*im[l];re[l]=re[i]-v;im[l]=im[i]-w;re[i]+=v;im[i]+=w;}}}
 const cheb=[[1],[0,1]];
 for(let j=2;j<=d;j++){const p=[0,...cheb[j-1].map(x=>2*x)];for(let l=0;l<cheb[j-2].length;l++)p[l]-=cheb[j-2][l];cheb.push(p);}
 const xx=Float64Array.from({length:d+1},(_,j)=>Math.cos(Math.PI*j/d)),
 A=Array.from({length:d+1},(_,i)=>Float64Array.from(xx,(_,k)=>{let s=0;for(let j=i;j<=d;j++)s+=(cheb[j][i]||0)*Math.cos(Math.PI*j*k/d)*(j&&j<d?1:.5);
  return 2*s/d*(k&&k<d?1:.5);}));
 const r={fft,xx,A};plans.set(key,r);return r;
}
function midpoint(n){const b=as(n);return (b[0]+b[1])>>1n;}
function seedPair(T,W,n,K,d,reciprocal=false){
 if(W.im.some(row=>row.some(x=>x!==0n))||2*Math.max(W.K,K)>=n)throw Error('positive real cosine input required');
 const p=plan(n,d),den=Number(ONE),rows=[[],[]];for(let t=0;t<=d;t++){
  const re=new Float64Array(n),im=new Float64Array(n),x=p.xx[t];
  for(let j=0;j<=W.K;j++){let s=0;for(let m=W.re.length-1;m>=0;m--)s=s*x+Number(W.re[m][W.K+j])/den;re[j]=s;if(j)re[n-j]=s;}
  p.fft(re,im,true);const inv=new Float64Array(n);for(let i=0;i<n;i++){if(!(re[i]>0))throw Error('nonpositive sample of trial W');const v=re[i];re[i]=reciprocal?-1/v:Math.sqrt(v);inv[i]=reciprocal?re[i]:.5/re[i];}
  for(const [k,f] of [re,inv].entries()){const zero=new Float64Array(n);p.fft(f,zero,false);rows[k].push(Float64Array.from(f.slice(0,K+1),v=>v/n));}}
 return rows.map(F=>{const c=Array.from({length:d+1},(_,m)=>{const a=Array(2*K+1);for(let j=0;j<=K;j++){let v=0;for(let t=0;t<=d;t++)v+=p.A[m][t]*F[t][j];
    a[K+j]=a[K-j]=midpoint(v);}return a;});return T.model(c,c.map(r=>r.map(()=>0n)));});
}
function select(T,a,K,d){return T.model(a.re.slice(0,d+1).map(r=>r.slice(a.K-K,a.K+K+1)),a.im.slice(0,d+1).map(r=>r.slice(a.K-K,a.K+K+1)));}
export function completeOpticalSquareRootSeed(T,W,{modes=136,grid=1024,timeDegree=7,corrections=1}={}){
 let [root,inverse]=seedPair(T,W,grid,modes,timeDegree);for(let j=0;j<corrections;j++){
  const e=T.subtract(T.multiply(root,root),W),c=T.multiply(inverse,e);root=select(T,T.subtract(root,c),modes,timeDegree);}
 return root;
}
/** Produces a chosen finite approximation to 1/C for C<0. It is used only
 * to design a correction; the final physical residual is always re-evaluated. */
export function opticalReciprocalSeed(T,C,{modes=112,grid=1024,timeDegree=7}={}){
 const positive=T.subtract(T.constant(0),C),[raw]=seedPair(T,positive,grid,modes,timeDegree,true),
 refined=T.multiply(raw,T.subtract(T.constant(2),T.multiply(C,raw)));return select(T,refined,modes,timeDegree);
}

/** A selected approximation to 1/sqrt(W) for the physical scalar-constant column. */
export function opticalInverseSquareRootSeed(T,W,S,{modes=96,grid=1024,timeDegree=5}={}){
 const two=T.constant(2),half=seedPair(T,W,grid,modes,timeDegree)[1],v=T.multiply(two,half),
  candidate=T.multiply(v,T.subtract(two,T.multiply(S,v)));return select(T,candidate,modes,timeDegree);
}
