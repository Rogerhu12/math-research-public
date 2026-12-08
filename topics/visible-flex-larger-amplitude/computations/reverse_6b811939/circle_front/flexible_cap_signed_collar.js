'use strict';
const donor=require('./explicit_flexible_cap');
function step(t){return t<=0?0:t>=1?1:1/(1+Math.exp(1/t-1/(1-t)));}
function extend(a=4,y=.215,eps=.002,Q=256,nr=96,K0=1,kNeg=.2){
 const initial=donor.rim(a,y,Q,K0),r0=initial.r,p0=initial.p,s0=initial.t,Kroot=Math.sqrt(K0),ds=eps/nr,hq=2*Math.PI/Q,stride=14,nField=Q*stride;
 function K(s){let t=y;for(let i=0;i<5;i++)t-=(2*(t-t**3/3)/Kroot-s0-s)/(2*(1-t*t)/Kroot);
 const v=step((s/eps-.2)/.5);return (1-v)*K0/(1-t*t)**4-v*kNeg;}
 function derivative(v,off,j){let t=0;const c=[.8,-.2,4/105,-1/280];for(let k=1;k<=4;k++)t+=c[k-1]*(v[((j+k)%Q)*stride+off]-v[((j-k+Q)%Q)*stride+off]);return t/hq;}
 function qfield(arr,j){let t=0;const c=[.8,-.2,4/105,-1/280];for(let k=1;k<=4;k++)t+=c[k-1]*(arr[(j+k)%Q]-arr[(j-k+Q)%Q]);return t/hq;}
 function rates(s,v){const k=K(s),r=v[nField],p=v[nField+1],o=new Float64Array(v.length),ell=new Float64Array(Q);
 for(let j=0;j<Q;j++){const i=j*stride;ell[j]=(k+v[i+1]**2)/v[i];}
 for(let j=0;j<Q;j++){const i=j*stride,n=v[i],m=v[i+1],l=ell[j];o[i]=(derivative(v,1,j)+p*(l-n))/r;o[i+1]=(qfield(ell,j)-2*p*m)/r;
 for(let d=0;d<3;d++){const U=v[i+5+d],T=v[i+8+d],N=v[i+11+d];o[i+2+d]=U;o[i+5+d]=-l*N;o[i+8+d]=-m*N;o[i+11+d]=l*U+m*T;}}
 o[nField]=p;o[nField+1]=-r*k;return o;}
 let state=new Float64Array(nField+2);state[nField]=r0;state[nField+1]=p0;
 for(let j=0;j<Q;j++){const v=initial.records[j];state.set([v.n,v.m,...v.X,...v.U,...v.T,...v.N],j*stride);}
 const add=(v,d,t)=>v.map((e,i)=>e+t*d[i]);let minN=Infinity,maxFormC=0,gram=0,maxWorldC=0,maxCompat=0;
 function audit(s,v){const r=v[nField],k=K(s),uq=Array.from({length:3},(_,d)=>Float64Array.from({length:Q},(_,j)=>derivative(v,2+d,j)));
 for(let j=0;j<Q;j++){const i=j*stride,n=v[i],m=v[i+1],l=(k+m*m)/n;minN=Math.min(n,minN);maxFormC=Math.max(maxFormC,Math.abs((n+l)/2)+Math.hypot((n-l)/2,m));const U=Array.from(v.subarray(i+5,i+8)),T=v.subarray(i+8,i+11),N=v.subarray(i+11,i+14),b=uq.map(z=>z[j]/r),bq=uq.map(z=>qfield(z,j)/(r*r)),du=[0,1,2].map(d=>derivative(v,5+d,j)/r),O=U.map((_,d)=>U[(d+1)%3]*b[(d+2)%3]-U[(d+2)%3]*b[(d+1)%3]),jac=Math.hypot(...O);const dot=(x,y)=>x.reduce((a,e,k)=>a+e*y[k],0),normal=O.map(e=>e/jac),E=dot(U,U),F=dot(U,b),G=dot(b,b),L=l*dot(N,normal),M=-dot(du,normal),Z=-dot(bq,normal),det=jac*jac,H=(G*L-2*F*M+E*Z)/(2*det),kg=(L*Z-M*M)/det;
 maxWorldC=Math.max(maxWorldC,Math.abs(H)+Math.sqrt(Math.max(0,H*H-kg)));gram=Math.max(gram,Math.abs(E-1),Math.abs(G-1),Math.abs(F));maxCompat=Math.max(maxCompat,Math.hypot(...b.map((e,d)=>e-T[d])));}}
 audit(0,state);for(let i=0;i<nr;i++){const s=i*ds,A=rates(s,state),B=rates(s+ds/2,add(state,A,ds/2)),C=rates(s+ds/2,add(state,B,ds/2)),D=rates(s+ds,add(state,C,ds));for(let j=0;j<state.length;j++)state[j]+=ds*(A[j]+2*B[j]+2*C[j]+D[j])/6;
 if(i===nr-1||i%Math.max(1,Math.floor(nr/20))===0)audit((i+1)*ds,state);}
 let order=[];for(let k=0;k<=3;k++){let n=0,m=0;for(let j=0;j<Q;j++){let t=2*k*j*hq;n+=(k?2:1)*state[j*stride]*Math.cos(t)/Q;m+=2*state[j*stride+1]*Math.sin(t)/Q;}order.push([n,m]);}
 return {a,y,K0,kNeg,Q,nr,eps,r:state[nField],p:state[nField+1],K:K(eps),minN,maxFormC,maxWorldC,gram,maxCompat,order};}
module.exports={extend};if(require.main===module){const [a=4,y=.215,eps=.002,Q=256,nr=96]=process.argv.slice(2).map(Number);console.log(JSON.stringify(extend(a,y,eps,Q,nr)));}