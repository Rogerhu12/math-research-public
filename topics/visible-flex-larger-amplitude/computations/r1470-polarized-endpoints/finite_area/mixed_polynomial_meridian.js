'use strict';
const R=.47,half=Math.PI/2;
function poly(a,x){let u=1,du=0,ddu=0;const n=a.length;
// Bernstein basis in x^2, with U(0)=1, and no frozen polar value.
 let coef=[1,...a.map(v=>1+v)],der=coef.slice(1).map((v,i)=>n*(v-coef[i])),der2=der.slice(1).map((v,i)=>(n-1)*(v-der[i]));
 function val(c){const y=x*x;for(let k=c.length-1;k>0;k--)for(let j=0;j<k;j++)c[j]+=y*(c[j+1]-c[j]);return c[0]??0;}
 const d=val(der);return [val(coef),2*x*d,2*d+4*x*x*val(der2)];}
function at(a,H,th){const x=Math.sin(th),c=Math.cos(th),[u,d,e]=poly(a,x),r=R*c*u,z=H*x,rd=R*(-x*u+c*c*d),zd=H*c,rdd=R*c*(-u-3*x*d+c*c*e),zdd=-H*x,A=Math.hypot(rd,zd),km=(rd*zdd-zd*rdd)/(A*A*A),kn=H/(R*u*A);return {r,z,rp:rd/A,v:zd/A,K:km*kn,km,kn,A,u};}
function coeff(a,t){const x=Math.tanh(t),y=1-x*x,[u,d,e]=poly(a,x);return y*(y*e-2*x*d)/u;}
function solve(a,k,N=180,T=7){const h=-T/N,fac=k*k-1;let t=T,b=1,w=0;
 function rhs(t,b,w){return [w,2*k*w-fac*coeff(a,t)*b];}
 for(let i=0;i<N;i++){const r1=rhs(t,b,w),r2=rhs(t+h/2,b+h*r1[0]/2,w+h*r1[1]/2),r3=rhs(t+h/2,b+h*r2[0]/2,w+h*r2[1]/2),r4=rhs(t+h,b+h*r3[0],w+h*r3[1]);b+=h*(r1[0]+2*r2[0]+2*r3[0]+r4[0])/6;w+=h*(r1[1]+2*r2[1]+2*r3[1]+r4[1])/6;t+=h;}
 return {d:w-k*b,b,w};}
function geometry(a,H,n=128){let C=0,D=0,min=Infinity,neg=0,sign=0,changes=[],L=0,M=0;for(let i=0;i<=n;i++){const th=half*i/n,q=at(a,H,th);min=Math.min(min,q.u);C=Math.max(C,Math.abs(q.km),Math.abs(q.kn));D=Math.max(D,2*Math.hypot(q.r,q.z));const s=Math.sign(q.K);if(sign&&s!==sign)changes.push(th);if(s<0)neg++;sign=s;L+=q.A*(i===0||i===n?.5:1)*half/n;if(q.K<0)M+=Math.sqrt(-q.K)*q.A*half/n;}return{C,D,CD:C*D,min,changes,L,M,K0:at(a,H,0).K};}
module.exports={R,poly,at,coeff,solve,geometry};