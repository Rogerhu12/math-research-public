'use strict';
// Finite diagnostic reader of the original physical six jets.
// No world-position Fourier differentiation, mode filtering, or frame projection.
const {fft}=require('./fixed_chart_signed_body.cjs');
function finite(x){if(!Number.isFinite(x))throw Error('Nonfinite terminal value');return x;}
function spectralRows(state,n,components){
 if(!Number.isInteger(n)||n<4||(n&(n-1))||state.length!==n*components)throw Error('Invalid full terminal state');
 return Array.from({length:components},(_,a)=>{
  const re=Float64Array.from(state.slice(a*n,(a+1)*n)),im=new Float64Array(n);
  if(!Array.from(re).every(Number.isFinite))throw Error('Nonfinite terminal row');
  fft(re,im);
  const cosine=Float64Array.from({length:n/2+1},(_,k)=>re[k]*(k===0||k===n/2?1:2)/n);
  const sine=Float64Array.from({length:n/2+1},(_,k)=>k===0||k===n/2?0:-2*im[k]/n);
  return {cosine,sine};
 });
}
function evaluate(row,u,derivative=false){
 let value=row.cosine[0],du=0;
 // Keep every resolved mode, including the real Nyquist cosine.
 for(let k=1;k<row.cosine.length;k++){
  const c=Math.cos(k*u),s=Math.sin(k*u);
  value+=row.cosine[k]*c+row.sine[k]*s;
  if(derivative)du+=k*(-row.cosine[k]*s+row.sine[k]*c);
 }
 return derivative?[finite(value),finite(du)]:finite(value);
}
function sixJets({r,rp,rpp,M,N,e,v,vu,frame}){
 if(!(r>0&&N<0)||e.length!==3||v.length!==3||vu.length!==3||frame.length!==4||frame.some(x=>x.length!==3))throw Error('Invalid physical terminal data');
 const [X,A,T,n]=frame,[a,b,c]=e,[P,Q,S]=v,[Pu,Qu,Su]=vu,W=r+Q,L=(M*M-r*rpp)/N;
 const mix=(x,y,z)=>A.map((_,j)=>finite(x*A[j]+y*T[j]+z*n[j]));
 return [Array.from(X,finite),Array.from(A,finite),mix(P,W,S),mix(0,0,L),
  mix(0,rp+c,M-b),
  mix(Pu-(rp+c)*W-(M-b)*S,P*(rp+c)+Qu-(N/r+a)*S,P*(M-b)+W*(N/r+a)+Su)];
}
function terminalCoefficients({K,g,y,fy,dense},physicalEnd){
 const i=g.length-2,h=g[i+1]-g[i],t=(physicalEnd-g[i])/h;
 if(!(h>0)||physicalEnd<.8||Math.abs(physicalEnd-g.at(-1))>Number.EPSILON*Math.max(1,Math.abs(physicalEnd)))throw Error('Original terminal domain or inactive chart differs');
 if(y[i].length!==2*K+1||!fy||fy.length!==g.length)throw Error('Original dense derivative words absent');
 return y[i].map((a,k)=>{
  let z=(1-t)**2*(1+2*t)*a+t*(1-t)**2*h*fy[i][k]+t*t*(3-2*t)*y[i+1][k]+t*t*(t-1)*h*fy[i+1][k];
  if(dense)z+=t*t*(1-t)**2*(dense[i][0][k]+t*dense[i][1][k]);
  return finite(z);
 });
}
function reconstruct({context,physicalEnd,angles,bodyState,frameState,rays}){
 const {K,pr,meanShift}=context,[r,rp,rpp]=pr.at(physicalEnd),z=terminalCoefficients(context,physicalEnd);
 const body=spectralRows(bodyState,rays,6),frame=spectralRows(frameState,rays,12);
 const final=angles.map(u=>{
  let M=0,N=z[K]+meanShift;
  for(let k=0;k<K;k++){M+=z[k]*Math.sin((2*k+2)*u);N+=z[K+k+1]*Math.cos((2*k+2)*u);}
  const ev=body.map((row,j)=>evaluate(row,u,j>=3)),e=ev.slice(0,3),v=ev.slice(3).map(x=>x[0]),vu=ev.slice(3).map(x=>x[1]);
  const values=frame.map(row=>evaluate(row,u)),vectors=Array.from({length:4},(_,i)=>values.slice(3*i,3*i+3));
  return sixJets({r,rp,rpp,M,N,e,v,vu,frame:vectors});
 });
 return {r,r_s:rp,r_ss:rpp,final,terminal_coefficients:z,
  angular_modes_retained:rays/2,position_fourier_derivative_order:0,
  body_fourier_derivative_order:1,continuous_certificate:false};
}
module.exports={spectralRows,evaluate,sixJets,terminalCoefficients,reconstruct};
