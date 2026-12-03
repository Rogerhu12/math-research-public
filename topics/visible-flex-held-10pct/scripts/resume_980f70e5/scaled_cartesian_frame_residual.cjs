'use strict';
// Exact full-position/full-frame residual numerators in the original xi chart.
// Columns are X,A,T,n; all vectors have three Cartesian components.
function cartesianResiduals(z,op){
 const {add,sub,mul}=op,{r,rpp,M,N,J,V,X,A,T,normal,Xs,As,Ts,ns,Xx,Ax,Tx,nx}=z;
 const C=sub(mul(M,M),mul(r,rpp)),Jr=mul(J,r),JN=mul(J,N),rN=mul(r,N),JrN=mul(J,rN);
 const d=(s,x)=>sub(mul(J,s),mul(V,x));
 return {
  X:X.map((_,i)=>sub(d(Xs[i],Xx[i]),mul(J,A[i]))),
  A:A.map((_,i)=>sub(mul(N,d(As[i],Ax[i])),mul(mul(J,C),normal[i]))),
  T:T.map((_,i)=>sub(mul(r,d(Ts[i],Tx[i])),mul(mul(J,M),normal[i]))),
  normal:normal.map((_,i)=>add(add(mul(rN,d(ns[i],nx[i])),mul(mul(Jr,C),A[i])),mul(mul(JN,M),T[i]))),
  denominators:{X:J,A:JN,T:Jr,normal:JrN}
 };
}
module.exports={cartesianResiduals};
