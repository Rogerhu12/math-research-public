'use strict';
const P=require('./mixed_polynomial_meridian');
function profiles(a,k,N=900,T=10){const h=-T/N,f=k*k-1,rows=[];let b=1,w=0;function rate(t,b,w){return[w,2*k*w-f*P.coeff(a,t)*b];}
 for(let i=0;i<=N;i++){const t=T*(1-i/N);rows.push([Math.exp(-k*t)*b,Math.exp(-k*t)*(w-k*b)]);if(i===N)break;const d1=rate(t,b,w),d2=rate(t+h/2,b+h*d1[0]/2,w+h*d1[1]/2),d3=rate(t+h/2,b+h*d2[0]/2,w+h*d2[1]/2),d4=rate(t+h,b+h*d3[0],w+h*d3[1]);b+=h*(d1[0]+2*d2[0]+2*d3[0]+d4[0])/6;w+=h*(d1[1]+2*d2[1]+2*d3[1]+d4[1])/6;}return rows.reverse();}
function forced(a,H,k=2,N=900,T=10){const f=k*k-1,j=2*k,L=j*j-1,s=profiles(a,k,N,T),w=profiles(a,j,N,T),h=T/N,sc=-(P.R**2)/(k*f*s[0][0]);let z=0,mark=0,mt=0;
 for(let i=0;i<=N;i++){const t=T*i/N,q=Math.tanh(t),c=1/Math.cosh(t),p=P.at(a,H,Math.asin(q)),V=P.coeff(a,t),B=sc*c*s[i][0],D=sc*(s[i][1]-q*s[i][0])/(c*H),Z=(p.r*D+f*p.rp*B/p.v)/k,A=2*Math.hypot(k*B,Z);if(A>mark){mark=A;mt=t;}const F=k*k*(V-1)*Z*D/c;z+=w[i][0]*F*h*(i===0||i===N?.5:1);}
 const b0=sc*s[0][0],A=f*f*b0*b0/(4*P.R),Q=z/w[0][1],n4=j*(j*A-L*Q)/P.R**2;return {mode:k,mark,mt,slope2:s[0][1]/s[0][0],slope4:w[0][1]/w[0][0],moment:z,q0:Q,n4PerN2Squared:n4};}
module.exports={profiles,forced};