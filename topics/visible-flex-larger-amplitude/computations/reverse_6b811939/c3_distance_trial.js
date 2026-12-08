'use strict';
const {FFT}=require('./r389_receiver_core'),geometry=require('./c3_finite_fermi');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
function compile(rows,Q,N=220,nr=16,m=7){
 const X=geometry.surface(rows,Q),L=rows.at(-1).s,h=L/N,ft=new FFT(Q),theta=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),values=[Array(Q).fill(0)];
 function geometryAt(s){return theta.map(t=>{const [u,v]=X(s,t),e=dot(u,u),f=dot(u,v),g=dot(v,v);return [Math.sqrt(e-f*f/g),f/g,1/g];});}
 const vec=(y,A)=>{const Z=ft.op(y,1);return y.map((_,q)=>{const [a,b,c]=A[q],p=1-c*Z[q]**2;if(p<=0)throw Error('non-real eikonal slope');return b*Z[q]+a*Math.sqrt(p);});};
 const add=(x,d,f)=>x.map((p,k)=>p+f*d[k]);let A=geometryAt(0),y=values[0];for(let l=0;l<N;l++){
 const M=geometryAt((l+.5)*h),B=geometryAt((l+1)*h),k=vec(y,A),b=vec(add(y,k,h/2),M),c=vec(add(y,b,h/2),M),d=vec(add(y,c,h),B);
 y=y.map((v,q)=>v+h*(k[q]+2*b[q]+2*c[q]+d[q])/6);values.push(y);A=B;}
 // Phi = s times a radial Chebyshev polynomial in x=1-2s/L for every cosine mode.
 const samples=[];for(let d=0;d<=nr;d++){const s=L*(1-Math.cos(Math.PI*d/nr))/2,loc=s/h,i=Math.max(0,Math.min(N-1,Math.floor(loc))),a=loc-i,phi=theta.map((_,q)=>s?((1-a)*values[i][q]+a*values[i+1][q])/s:1);
 samples.push(Array.from({length:m+1},(_,j)=>phi.reduce((v,u,k)=>v+u*Math.cos(3*j*theta[k])*(j?2:1)/Q,0)));}
 // Dyadic rounding fixes an explicit finite potential word.
 const coeff=Array.from({length:nr+1},(_,k)=>Array.from({length:m+1},(_,j)=>{let a=0;for(let d=0;d<=nr;d++)a+=samples[d][j]*Math.cos(Math.PI*k*d/nr)*((d===0||d===nr)?.5:1);return Math.round(a*(k===0||k===nr?1:2)/nr*2**42)/2**42;}));
 return {L,nr,m,coeff};
}
function pot(p,s,t){const z=1-2*s/p.L,P=[1,z],D=[0,1];for(let k=2;k<=p.nr;k++){P[k]=2*z*P[k-1]-P[k-2];D[k]=2*(P[k-1]+z*D[k-1])-D[k-2];}
 let h=0,ht=0,hq=0;for(let j=0;j<=p.m;j++){let a=0,b=0;for(let k=0;k<=p.nr;k++){a+=p.coeff[k][j]*P[k];b+=p.coeff[k][j]*D[k];}const co=Math.cos(3*j*t),si=Math.sin(3*j*t);h+=a*co;ht+=b*co;hq-=3*j*a*si;}
 return [s*h,h-2*s*ht/p.L,s*hq];}
function audit(p,rows,Q,opts={}){const X=geometry.surface(rows,Q),ns=opts.rad||180,nq=opts.angles||160,L=rows.at(-1).s,ds=L/ns,short=Array(nq).fill(0);
 let worst=0,where=[],shortIndex,guard=opts.guard||1.04,derivative=0,Amax=-Infinity,Amin=Infinity;for(let k=0;k<=ns;k++){const s=k*ds;for(let j=0;j<nq;j++){
 const theta=(j+.271)*2*Math.PI/(3*nq),[u,v]=X(s,theta),g=dot(v,v),f=dot(v,u),e=dot(u,u),[a,b,c]=pot(p,s,theta),norm=Math.sqrt((g*b*b-2*f*b*c+e*c*c)/(e*g-f*f));if(norm>worst){worst=norm;where=[k,j,s,theta];}
 short[j]+=(k===0||k===ns?.5:1)*Math.sqrt(e)*ds;if(k===ns){Amax=Math.max(Amax,a);Amin=Math.min(Amin,a);derivative=Math.max(derivative,Math.abs(c));}}}
 shortIndex=short.indexOf(Math.min(...short));return {gradientMaximum:worst,where,rimMin:Amin,rimMax:Amax,rimDerivativeMax:derivative,short:short[shortIndex],shortQ:(shortIndex+.271)*2*Math.PI/(3*nq),threshold:Amax/short[shortIndex],guard};}
module.exports={compile,pot,audit};
