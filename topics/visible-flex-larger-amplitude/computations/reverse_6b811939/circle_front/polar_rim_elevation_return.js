'use strict';
const {FFT}=require('../r389_receiver_core');
function compare(X0,X1,r,n0=null){
 const Q=X0.length;if(Q!==X1.length||Q<8||(Q&(Q-1)))throw Error('equal power-of-two full rings required');
 const F=new FFT(Q),diff=v=>F.op(v,1),max=v=>Math.max(...v.map(Math.abs));
 function ring(z){const x=z.map(v=>v[0]),y=z.map(v=>v[1]),a=z.map(v=>v[2]),xq=diff(x),yq=diff(y),aq=diff(a);
  let P=Infinity,phi=Infinity,m=0;for(let j=0;j<Q;j++){
   const P2=x[j]**2+y[j]**2;P=Math.min(P,Math.sqrt(P2));phi=Math.min(phi,(x[j]*yq[j]-y[j]*xq[j])/P2);
   m=Math.max(m,Math.abs(xq[j]**2+yq[j]**2+aq[j]**2-r*r));}
  return {P,phi,tangentialGram:m};}
 const e=X1.map((v,j)=>v[2]-X0[j][2]),f=diff(e),h=diff(f),w=X1.map((v,j)=>v.reduce((s,x,k)=>s+(x*x-X0[j][k]**2)/2,0));
 const cos=Array.from({length:Math.min(9,Q/4)},(_,j)=>e.reduce((s,x,i)=>s+x*Math.cos(4*Math.PI*i*j/Q),0)*(j?2:1)/Q);
 return {original:ring(X0),trial:ring(X1),nMin:n0&&Math.min(...n0),wJet:[max(w),max(diff(w)),max(diff(diff(w)))],heightJet:[max(e),max(f),max(h)],cos};
}
module.exports={compare};