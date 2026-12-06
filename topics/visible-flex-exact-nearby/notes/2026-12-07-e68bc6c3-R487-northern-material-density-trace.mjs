import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {completeOpticalSquareRootSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
const {ONE,as,cd,fd,I}=pairedFieldPrimitives();
const abs=x=>x<0n?-x:x,mid=x=>(x[0]+x[1])>>1n,upmul=(a,b)=>cd(a*b,ONE);
const asFloat=x=>Number(x)/Number(ONE);
export function endpointModel(T,P,side=1){
 const n=2*P.K+1,R=Array(n).fill(0n),A=R.slice();
 for(let i=0;i<P.re.length;i++){const w=side<0&&i%2?-1n:1n;for(let j=0;j<n;j++){R[j]+=w*P.re[i][j];A[j]+=w*P.im[i][j];}}
 return T.model([R],[A],P.error,P.support);
}
export function finiteNorthMaterialDerivative(T,H,warp,L=416){
 const a=mid(as(warp)),den=ONE-a,blank=()=>Array(L+1).fill(0n),coeff=blank();
 coeff[0]=ONE;let prev=blank(),prop=0n,fee=0n;prev[0]=ONE;
 for(let j=1;j<=H.length;j++){
  const next=blank();let rem=0n;
  for(let n=0;n<=L;n++){
   const numer=a*prev[n]+(n?ONE*prev[n-1]-a*next[n-1]:0n),v=fd(numer,ONE);
   next[n]=v;rem+=abs(numer-v*ONE);
  }
  rem+=abs(a*next[L]-ONE*prev[L]);prop+=cd(rem,den);
  const q=BigInt(3*j)*mid(as(H[j-1]));fee+=upmul(abs(q),prop);
  for(let n=0;n<=L;n++){const z=q*next[n],o=fd(z,ONE);coeff[n]+=o;fee+=cd(abs(z-o*ONE),ONE);}
  prev=next;
 }
 const R=Array(2*L+1).fill(0n),A=R.slice();R[L]=coeff[0];
 for(let j=1;j<=L;j++){R[L-j]=R[L+j]=coeff[j]>>1n;fee+=abs(coeff[j]-2n*R[L+j]);}
 return T.model([R],[A],fee);
}
function atReal(P,y){
 let a=0;for(let j=-P.K;j<=P.K;j++){a+=asFloat(P.re[0][j+P.K])*Math.cos(j*y)-asFloat(P.im[0][j+P.K])*Math.sin(j*y);}return a;
}
export function northDensityTrace(T,H,op,ph,warp,modes){
 const h=finiteNorthMaterialDerivative(T,H,warp),C=endpointModel(T,op.C),
  B=endpointModel(T,T.multiply(op.W,ph.invW2)),S=completeOpticalSquareRootSeed(T,B,{modes:100,grid:1024,timeDegree:1}),
  sq=T.subtract(T.multiply(S,S),B);
 if(S.re[0].reduce((a,b)=>a+b,0n)<=S.error||sq.total>I('.0001')[1])throw Error('northern terminal square root branch');
 const V=Array(2*(modes+1)).fill(0),N=512;
 for(let i=0;i<N;i++){const y=2*Math.PI*i/N,v=-atReal(h,y)*atReal(S,y)/atReal(C,y);
  for(let j=0;j<=modes;j++){V[2*j]+=v*Math.cos(j*y)/N;}}
 const a=V.map(x=>{const q=mid(as(x));return [q,q];}),R=Array(2*modes+1).fill(0n),A=R.slice();
 for(let j=0;j<=modes;j++)R[modes-j]=R[modes+j]=a[2*j][0];
 const r=T.model([R],[A]),num=T.add(T.multiply(C,r),T.multiply(h,S));
 // sqrt(W)/w >sqrt(.6315)/1.723>.46. With the squared residual, S+sqrt(B)>.9.
 const err=cd((num.total+upmul(h.total,cd(sq.total*ONE,I('.90')[0])))*ONE,I('.388')[0]);
 return {incoming:a,error:err,finiteCompositionError:h.error};
}
