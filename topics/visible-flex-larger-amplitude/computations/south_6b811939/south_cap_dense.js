'use strict';
/** Independently integrate polar Gauss--Weingarten and measure physical I, II at every spatial station. */
const {FFT}=require('../reverse_6b811939/r389_receiver_core');
const {solveCase}=require('./south_cap_probe');
function denseCartesian(cap,Q=256,N=220,observe=null) {
 if(!Number.isInteger(Q)||Q<4||(Q&(Q-1)))throw Error('physical angle count must be a power of two');
 if(observe)observe(0,0,[0,0,0],[0,0,1]);
 const ft=new FFT(Q),a=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),J=cap.coeff(1).length;
 const cos=a.map(t=>Array.from({length:J},(_,j)=>Math.cos(2*j*t))),sin=a.map(t=>Array.from({length:J},(_,j)=>Math.sin(2*j*t)));
 let y=Array.from({length:12},()=>new Float64Array(Q));
 for(let i=0;i<Q;i++){y[3][i]=Math.cos(a[i]);y[4][i]=Math.sin(a[i]);y[6][i]=-Math.sin(a[i]);y[7][i]=Math.cos(a[i]);y[11][i]=1;}
 function fields(x){let c=cap.coeff(x),lam=cap.metric(x),l=new Float64Array(Q),m=l.slice(),n=l.slice();
  for(let i=0;i<Q;i++)for(let j=0;j<J;j++){l[i]+=c[j][0]*cos[i][j];m[i]+=c[j][1]*sin[i][j];n[i]+=c[j][2]*cos[i][j];}
  return {lam,l,m,n};
 }
 function deriv(y,z){let out=Array.from({length:12},()=>new Float64Array(Q)),{lam,l,m}=z;
  for(let i=0;i<Q;i++)for(let k=0;k<3;k++){let U=y[3+k][i],T=y[6+k][i],n=y[9+k][i];
   out[k][i]=lam*U;out[3+k][i]=lam*l[i]*n;out[6+k][i]=lam*m[i]*n;out[9+k][i]=-lam*(l[i]*U+m[i]*T);}
  return out;
 }
 const add=(a,b,s)=>a.map((v,k)=>v.map((u,i)=>u+s*b[k][i]));
 let d=1/N,z=fields(0),C=0,G=0,maxGauss=0,fieldC=0,at=[];
 // At the regular pole the prescribed II is its actual Cartesian Hessian.
 for(let i=0;i<Q;i++)C=Math.max(C,Math.abs((z.l[i]+z.n[i])/2)+Math.hypot((z.l[i]-z.n[i])/2,z.m[i]));
 for(let j=0;j<N;j++){
  let x=(j+1)*d,mid=fields(x-.5*d),end=fields(x),k1=deriv(y,z),k2=deriv(add(y,k1,d/2),mid),k3=deriv(add(y,k2,d/2),mid),k4=deriv(add(y,k3,d),end);
  for(let k=0;k<12;k++)for(let i=0;i<Q;i++)y[k][i]+=d*(k1[k][i]+2*k2[k][i]+2*k3[k][i]+k4[k][i])/6;z=end;
  let r=x*z.lam,dq=y.slice(0,3).map(u=>ft.op(u,1)),du=y.slice(3,6).map(u=>ft.op(u,1)),dqq=dq.map(u=>ft.op(u,1)),K=cap.KAt(x);
  for(let i=0;i<Q;i++){
   let u=[y[3][i],y[4][i],y[5][i]],v=dq.map(f=>f[i]/r),n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],length=Math.hypot(...n);
   if(observe)observe(x,a[i],[y[0][i],y[1][i],y[2][i]],n.map(v=>v/length));
   let E=0,F=0,Gg=0,L=0,M=0,B=0;for(let k=0;k<3;k++){E+=u[k]**2;F+=u[k]*v[k];Gg+=v[k]**2;L+=z.l[i]*n[k]*y[9+k][i]/length;M+=n[k]*du[k][i]/(r*length);B+=n[k]*dqq[k][i]/(r*r*length);}
   let det=length**2,H=(Gg*L-2*F*M+E*B)/(2*det),Kg=(L*B-M*M)/det,h=Math.abs(H)+Math.sqrt(Math.max(0,H*H-Kg));if(h>C){C=h;at=[x,a[i],E,F,Gg,L,M,B];}
   G=Math.max(G,Math.abs((E+Gg)/2-1)+Math.hypot((E-Gg)/2,F));maxGauss=Math.max(maxGauss,Math.abs(z.l[i]*z.n[i]-z.m[i]**2-K));fieldC=Math.max(fieldC,Math.abs((z.l[i]+z.n[i])/2)+Math.hypot((z.l[i]-z.n[i])/2,z.m[i]));
  }
 }
 return {Q,N,stations:Q*N,actualC:C,actualGram:G,maxGaussResidual:maxGauss,peakAt:at,fieldC};
}
if(require.main===module){const fs=require('fs'),w=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),o=JSON.parse(process.argv[3]||'{}');if(o.m)w.m=o.m;
 const c=solveCase(w,(o.weights||Array(7).fill(1)).map(Math.log),o.J||7,o.nr||17,o.chart||'m');console.log(JSON.stringify(denseCartesian(c,o.Q||256,o.N||220)));}
module.exports={denseCartesian};