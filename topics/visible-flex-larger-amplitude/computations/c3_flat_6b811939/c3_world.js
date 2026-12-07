'use strict';
const fs=require('fs');
const lib=process.env.SOURCES||__dirname+'/../reverse_6b811939';
const {FFT}=require(lib+'/r389_receiver_core');
const {rayWorld}=require(lib+'/r389_cap_tangent');
// The earlier donor uses the same fixed-step meridional Gauss-Weingarten development.
function polarNorth(st,Q,par){const [C,b0,S]=par,ss=[0,1,b0],vals=[];
 function rhs(y){const [r,p,b]=y,g=1/Math.sqrt(1-C*r*r),a=b*r,K=g*g*(g*g-a*a);return [p,-r*K,r?b*(3*g-p*(g*g+2))/r:0];}
 let y=ss,h=S/(2*st);
 for(let j=0;j<=2*st;j++){const [r,p,b]=y,g=1/Math.sqrt(1-C*r*r),a=b*r;vals.push({r,p,K:g*g*(g*g-a*a),f:[[g**3,0,g],[g*g*a,-g*a,-a]]});const A=rhs(y),B=rhs(y.map((v,k)=>v+h*A[k]/2)),D=rhs(y.map((v,k)=>v+h*B[k]/2)),E=rhs(y.map((v,k)=>v+h*D[k]));y=y.map((v,k)=>v+h*(A[k]+2*B[k]+2*D[k]+E[k])/6);}
 const ix=t=>Math.round(t*2*st),model={fundamental:3,metric:t=>S,radius:t=>vals[ix(t)].r,KAt:t=>vals[ix(t)].K,coeff:t=>vals[ix(t)].f,initial:q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,1]};
 const w=rayWorld(model,Q,st,FFT);return w;}
function diameterC3(pts){
 let mx=0;const ca=Math.cos(2*Math.PI/3),si=Math.sin(2*Math.PI/3);for(let i=0;i<pts.length;i++){const [x,y,z]=pts[i],P=x*x+y*y;for(let j=0;j<=i;j++){const [a,b,h]=pts[j],a0=x*a+y*b,b0=y*a-x*b,a1=x*a-y*b,b1=y*a+x*b;const d=Math.min(a0,a1,ca*a0-Math.abs(si*b0),ca*a1-Math.abs(si*b1));mx=Math.max(mx,P+a*a+b*b-2*d+(z-h)**2);}}return Math.sqrt(mx);}
function run(doc,Q=256){const ix=t=>Math.round(t*2*doc.steps),core=doc.core,model={fundamental:3,metric:t=>doc.S,radius:t=>doc.r[ix(t)],KAt:t=>doc.K[ix(t)],coeff:t=>doc.coeff[ix(t)],initial:q=>{const c=Math.cos(q),s=Math.sin(q);return [core.R*c,core.R*s,0,c,s,0,-s,c,0,0,0,1];}},v=rayWorld(model,Q,doc.steps,FFT),u=polarNorth(Math.max(doc.steps,480),Q,doc.params);const shift=u.rim.reduce((a,x,i)=>a+x[2]+v.rim[i][2],0)/Q,weld=[0,0,0,0];for(let i=0;i<Q;i++)for(let k=0;k<4;k++){const a=u.rim[i],b=v.rim[i],c=k===1?-1:1;weld[k]=Math.max(weld[k],Math.hypot(a[3*k]-c*b[3*k],a[3*k+1]-c*b[3*k+1],a[3*k+2]+c*b[3*k+2]-(k===0?shift:0)));}
 const points=[[0,0,0],[0,0,shift]],nn=Math.ceil(Q/6);for(let i=0;i<=nn;i++){for(let j=1;j<=20;j++){const rr=core.R*j/20,qq=2*Math.PI*i/Q,p=[rr*Math.cos(qq),rr*Math.sin(qq),0];points.push([p[0],p[1],shift-p[2]]);}for(const r of u.rings)points.push(Array.from(r[i].slice(0,3)));for(const r of v.rings)points.push([r[i][0],r[i][1],shift-r[i][2]]);}
 const D=diameterC3(points),C=Math.max(u.max.C,v.max.C,4/Math.E*Math.max(...core.roll.map(Math.abs))),trueEnd=[0,0],out=doc.exactNorth;for(let i=0;i<2063;i++){const q=2*Math.PI*i/2063,c={l:0,m:0,n:0};for(let k=0;k<3;k++){const interp=xs=>xs.reduce((a,v,j)=>a+v[k]*(k===1?Math.sin(3*j*q):Math.cos(3*j*q)),0),n=out.n[0]+out.n[1]*Math.cos(3*q),m=out.m[0]*Math.sin(3*q),l=out.ell[0]+out.ell[1]*Math.cos(3*q);trueEnd[0]=Math.max(trueEnd[0],Math.abs(interp(doc.coeff[0])-[c.l,c.m,c.n][k]));trueEnd[1]=Math.max(trueEnd[1],Math.abs(interp(doc.coeff.at(-1))-[l,m,n][k]));}}
 const {radius:rr,height:zz}=doc.exactNorth.axis,seven=Math.hypot(rr[0]-rr[1],zz[0]-zz[1]);return {D,C,CD:C*D,northRimSeparation:Math.abs(rr[0]-rr[1]),seven,ratio:seven/D,shift,weld,trueEnd,Gnorth:u.max.gram,Cnorth:u.max.C,south:v.max,metricKvsMean:doc.metricKvsMean};}
if(require.main===module)console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(process.argv[2])),Number(process.argv[3]||256))));
