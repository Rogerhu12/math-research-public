/* Actual compact C9 smoothing of the frozen physical-angle FE harmonic.
 * Each coefficient comes with a directed centered first-order time model.
 */
import {I,Z,U,add,sub,mul,div,sq,scale,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const bin=[1,8,28,56,70,56,28,8,1];
export function frozenC9LinearModels(harmonic,options={}){
 const sigma=I(options.smoothing??.002),n=div(I(109395),I(65536)),
   t=harmonic.time.map(I),values=harmonic.H.map(row=>Array.from(row,I)),N=t.length-1,e=values[0].length,
   slopes=Array.from({length:N},(_,i)=>values[i].map((v,j)=>div(sub(values[i+1][j],v),sub(t[i+1],t[i])))),
   base=Array.from({length:e},(_,j)=>j?Z:U),jumps=Array.from({length:N+1},(_,i)=>base.map((_,j)=>sub(i===N?base[j]:slopes[i][j],i?slopes[i-1][j]:base[j])));
 function first(q){let l=0,r=N+1;while(l<r){const m=(l+r)>>1;if(t[m][1]<q)l=m+1;else r=m;}return l;}
 function kernel(x){
  const z=div(x,sigma),z2=sq(z);let power=z,sum=Z;
  for(let k=0;k<=8;k++){sum=add(sum,scale(power,(k%2?-1:1)*bin[k],2*k+1));power=mul(power,z2);}
  const C=add(I('.5'),mul(n,sum));let v=sub(U,z2),v2=sq(v),v4=sq(v2),v8=sq(v4);
  return {C,S:add(mul(x,C),scale(mul(mul(sigma,n),mul(v8,v)),1,18))};
 }
 return function interval(l,r){
  const L=I(l),R=I(r),center=scale(add(L,R),1,2),h=scale(sub(R,L),1,2);
  const i0=first(center[0])-1,ix=Math.max(0,Math.min(N,i0)),sl=i0<0||i0>=N?base:slopes[ix],h0=values[ix].map((v,j)=>add(v,mul(sub(center,t[ix]),sl[j]))),h1=sl.slice(),curv=base.map(()=>Z);
  for(let i=first(sub(L,sigma)[0]);i<=N&&t[i][0]<=add(R,sigma)[1];i++){
   const x=sub(center,t[i]);for(let j=0;j<e;j++)curv[j]=add(curv[j],mul([0n,abs(jumps[i][j])],div(n,sigma)));
   if(x[1]<=-sigma[1]||x[0]>=sigma[1])continue;
   const {C,S}=kernel(x),right=i<=i0,cv=sub(S,right?x:Z),cd=sub(C,right?U:Z);
   for(let j=0;j<e;j++){h0[j]=add(h0[j],mul(jumps[i][j],cv));h1[j]=add(h1[j],mul(jumps[i][j],cd));}
  }
  return h0.map((v,j)=>({value:toFloat(v),slope:toFloat(mul(h,h1[j])),error:toFloat(scale(mul(sq(h),curv[j]),1,2))[1]}));
 };
}
