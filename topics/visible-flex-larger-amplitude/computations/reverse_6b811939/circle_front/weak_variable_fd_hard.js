'use strict';
const {FFT}=require('./weak_variable_periodic_d1');
function develop(shape,g,tau=.023,Q=512,steps=60,J=12,world=true){
 const h=tau/steps,fft=new FFT(Q),n=new Float64Array(Q),m=new Float64Array(Q),V=world?new Float64Array(12*Q):null;shape.init(n,m,V);
 let field={n,m,V};const samples=[];function rate(f,v){const L=f.n.map((a,i)=>(v.K+f.m[i]*f.m[i])/a),dm=fft.op(f.m,1),dl=fft.op(L,1),c=v.lapse||1,n=dm.map((z,i)=>c*(z+v.p*(L[i]-f.n[i]))),m=dl.map((z,i)=>c*(z-2*v.p*f.m[i])),W=f.V?new Float64Array(f.V.length):null;
 if(W)for(let i=0;i<Q;i++){const z=12*i,r=c*v.r;for(let j=z;j<z+3;j++){W[j]=r*f.V[j+3];W[j+3]=r*L[i]*f.V[j+9];W[j+6]=r*f.m[i]*f.V[j+9];W[j+9]=-r*(L[i]*f.V[j+3]+f.m[i]*f.V[j+6]);}}return {n,m,V:W};}
 function add(f,a,h,b=null,c=null,d=null){function v(k){return f[k]?f[k].map((z,i)=>z+h*(a[k][i]+(b?2*b[k][i]+2*c[k][i]+d[k][i]:0))):null;}return{n:v('n'),m:v('m'),V:v('V')};}
 for(let j=0;j<steps;j++){if(world&&world.samples&&j%world.samples===0)samples.push({g:g.at(h*j),field});const a=g.at(h*j),b=g.at(h*(j+.5)),d=g.at(h*(j+1)),v=rate(field,a),w=rate(add(field,v,h/2),b),u=rate(add(field,w,h/2),b),z=rate(add(field,u,h),d);field=add(field,v,h/6,w,u,z);}
 const tip=g.at(tau),nf=Array(J+1).fill(0),mf=Array(J+1).fill(0);let G=0;
 for(let i=0;i<Q;i++){const q=i*2*Math.PI/Q;for(let k=0;k<=J;k++){nf[k]+=(k?2:1)*Math.cos(2*k*q)*field.n[i]/Q;mf[k]+=2*Math.sin(2*k*q)*field.m[i]/Q;}}
 if(V){const fq=[0,1,2].map(j=>fft.op(Array.from({length:Q},(_,i)=>field.V[12*i+j]),1));for(let i=0;i<Q;i++){let E=0,F=0,H=0;for(let j=0;j<3;j++){const u=field.V[12*i+3+j],v=fq[j][i]/tip.r;E+=u*u;F+=u*v;H+=v*v;}G=Math.max(G,Math.abs((E+H)/2-1)+Math.hypot((E-H)/2,F));}}
 if(world&&world.samples)samples.push({g:tip,field});return{nf,mf,G,samples,minN:Math.min(...field.n),maxN:Math.max(...field.n),tip,field};}
module.exports={develop};
