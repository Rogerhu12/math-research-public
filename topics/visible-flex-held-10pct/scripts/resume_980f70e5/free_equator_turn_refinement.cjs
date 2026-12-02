'use strict';
const {equatorProduct}=require('./free_equator_first_turn.cjs');
// Same fixed equator for every truncation. Finite angular cubature here is a numerical readback.
function refine(eq,trace,meta,orders=[4,8,12,16,24,32],steps=64){
 const {J,b,den}=equatorProduct(eq,trace),j=J.map(x=>Number(x)/Number(J[0])),sb=b.map(x=>Number(x)/Number(den));sb[0]=0;
 const ell=.1*meta.frozen_peak/(meta.turn_caps[0]*(1-.1)),acc=meta.turn_caps[0]/ell;
 function geometry(t){let r=1,term=acc*t*t/2;for(let k=0;k<8;k++){r+=term*t/(4*k+3);term*=-((acc*t*t/2)**2)/((2*k+2)*(2*k+3))}
 const rp=Math.sin(acc*t*t/2),q=r*acc*t*Math.cos(acc*t*t/2);return {r,rp,q}}
 const output=[];
 for(const K of orders){const N=Math.max(256,8*(K+1)),T=[],cs=[],sn=[];
 for(let k=0;k<N;k++){const x=k*Math.PI/N;let a=0,h=0,p=1,pd=0;
 for(let m=1;m<sb.length;m++){const c=Math.cos(2*m*x),s=Math.sin(2*m*x);a+=sb[m]*c;h-=2*m*sb[m]*s;if(m<j.length){p+=j[m]*c;pd-=2*m*j[m]*s}}
 const A=1/(1-a),rho=p*A;T.push([A,rho,pd/p*A+h*A*A]);cs.push(Array.from({length:K+1},(_,i)=>Math.cos(2*i*x)));sn.push(Array.from({length:K+1},(_,i)=>Math.sin(2*i*x)))}
 const zero=()=>new Float64Array(2*K+1),plus=(a,b,w)=>a.map((v,i)=>v+w*b[i]);
 function rhs(t,y){const {r,rp,q}=geometry(t),out=zero();
 for(let k=0;k<N;k++){let M=0,v=y[K],Mxi=0,vxi=0;const c=cs[k],s=sn[k];
 for(let i=1;i<=K;i++){M+=y[i-1]*s[i];Mxi+=2*i*y[i-1]*c[i];v+=y[K+i]*c[i];vxi-=2*i*y[K+i]*s[i]}
 const [A,rho,H]=T[k],w=(q-M*M)/(1-v),f=A*(-2*M*Mxi+w*vxi)/(1-v)+H*w-rp/r*M,g=A*Mxi+rho*rho*r*rp*w+rp/r*(v-1);
 out[K]+=g/N;for(let i=1;i<=K;i++){out[i-1]+=2*f*s[i]/N;out[K+i]+=2*g*c[i]/N}}
 return out}
 let y=zero();const dt=ell/steps;for(let i=0;i<steps;i++){const t=i*dt,k1=rhs(t,y),k2=rhs(t+dt/2,plus(y,k1,dt/2)),k3=rhs(t+dt/2,plus(y,k2,dt/2)),k4=rhs(t+dt,plus(y,k3,dt));y=y.map((v,j)=>v+dt/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]))}output.push({K,N,y:[...y]})}
 function dist(a,b){const d=[0,0],high=Math.max(a.K,b.K);for(let k=0;k<=high;k++){const ma=k&&k<=a.K?a.y[k-1]:0,mb=k&&k<=b.K?b.y[k-1]:0,va=k<=a.K?a.y[a.K+k]:0,vb=k<=b.K?b.y[b.K+k]:0;d[0]+=Math.abs(ma-mb);d[1]+=Math.abs(va-vb)}return d}
 return {fixed_shape_order:trace.order,ell,radial_steps:steps,levels:output.map((a,i)=>({order:a.K,cubature:a.N,previous_coefficient_L1:i?dist(a,output[i-1]):null}))}}
if(require.main===module){const fs=require('node:fs'); const data=process.argv.slice(2,5).map(p=>JSON.parse(fs.readFileSync(p)));console.log(JSON.stringify(refine(...data),null,2))}
module.exports={refine};
