'use strict';
// A genuine threefold disk with a regular umbilic pole and a negative-curvature
// boundary. Only three independent real inputs b(0), C, S are used.
const {FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
function setup(C=-.38,b0=.05){
 function geom(y){const [r,p,b]=y,g=1/Math.sqrt(1-C*r*r),a=r*b,K=g*g*(g*g-a*a);return {r,p,b,g,a,K};}
 function derivative(y){const {r,p,b,g,K}=geom(y),d=(1-p)*(g*g+2)-(C*r*r*g*g/(g+1))*(g-2);return [p,-r*K,r?b*d/r:0];}
 function coeff(t,q){const c=Math.cos(3*q);return [t.g**3+t.g*t.g*t.a*c,-t.g*t.a*Math.sin(3*q),t.g-t.a*c];}
 return {start:[0,1,b0],geom,derivative,coeff};}
function scalar(o={}){
 const S=o.S||2.96,n=o.radial||800,ds=S/n,A=setup(o.C??-.38,o.b0??.05);let y=A.start.slice();const rows=[],peak={C:0,pmin:1,rminAway:Infinity,minK:1},add=(a,b,t)=>a.map((v,k)=>v+t*b[k]);
 for(let i=0;i<=n;i++){const yy=A.geom(y),left=A.derivative(y);rows.push(yy);let c=0;for(let z of [-1,1]){const n=yy.g-yy.a*z,l=yy.g**3+yy.g**2*yy.a*z;c=Math.max(c,Math.abs(n),Math.abs(l));}
 if(c>peak.C){peak.C=c;peak.at=i*ds;}peak.minK=Math.min(peak.minK,yy.K);peak.pmin=Math.min(peak.pmin,yy.p);if(i)peak.rminAway=Math.min(peak.rminAway,yy.r);
 if(i<n){const b=A.derivative(add(y,left,ds/2)),c=A.derivative(add(y,b,ds/2)),d=A.derivative(add(y,c,ds));y=y.map((v,j)=>v+ds*(left[j]+2*b[j]+2*c[j]+d[j])/6);}}
 return {rows,S,ds,A,peak};}
function run(o={}){
 const N=o.steps||250,Q=o.Q||128,data=scalar({...o,radial:2*N}),h=data.S/N,ft=new FFT(Q),angles=Array.from({length:Q+2},(_,i)=>i<Q?(o.phase||0)+2*Math.PI*i/Q:(i-Q)*Math.PI/3),T=[.30,.32,.34,.36,.38,.395],centers=T.map(tau=>({tau,ball:[-1e6,1e6],inner:[-1e6,1e6],outer:[-1e6,1e6]}));
 let y=angles.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,1]),G=0,C=1,frame=0,minWind=10,cloud=[];
 function rhs(Y,Q){let a=new Float64Array(12);for(let i=0;i<3;i++){a[i]=Y[i+3];a[i+3]=Q[0]*Y[i+9];a[i+6]=Q[1]*Y[i+9];a[i+9]=-Q[0]*Y[i+3]-Q[1]*Y[i+6];}return a;}
 function include(F,nu){
   const [x,y,z]=F,R=Math.hypot(x,y),v=dot(F,nu),nz=nu[2];
   for(let C of centers){const rad=5*C.tau;if(R>rad)C.ball=[1e6,-1e6];else {const d=Math.sqrt(rad*rad-R*R);C.ball[0]=Math.max(C.ball[0],z-d);C.ball[1]=Math.min(C.ball[1],z+d);}for(const [nm,delta] of [['inner',-C.tau],['outer',C.tau]]){const I=C[nm];if(nz>1e-13)I[1]=Math.min(I[1],(v+delta)/nz);else if(nz< -1e-13)I[0]=Math.max(I[0],(v+delta)/nz);else if(v+delta<0)C[nm]=[1e6,-1e6];}}
 }
 include([0,0,0],[0,0,-1]);
 for(let i=0;i<=N;i++){const yy=data.rows[2*i];if(i){const jets=[0,1,2].map(k=>ft.op(y.slice(0,Q).map(v=>v[k]),1)),dd=jets.map(v=>ft.op(v,1)),uq=[3,4,5].map(k=>ft.op(y.slice(0,Q).map(v=>v[k]),1));
  for(let q=0;q<Q;q++){const f=y[q],F=f.slice(0,3),u=f.slice(3,6),v=jets.map(s=>s[q]/yy.r),a=dot(u,u),b=dot(u,v),c=dot(v,v),det=a*c-b*b,n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]].map(x=>x/Math.sqrt(det)),L=data.A.coeff(yy,angles[q])[0]*dot(n,f.slice(9)),M=dot(n,uq.map(z=>z[q]/yy.r)),P=dot(n,dd.map(z=>z[q]/(yy.r**2))),H=(c*L-2*b*M+a*P)/(2*det);
  C=Math.max(C,Math.abs(H)+Math.sqrt(Math.max(0,H*H-(L*P-M*M)/det)));G=Math.max(G,Math.abs((a+c-2)/2)+Math.hypot((a-c)/2,b));frame=Math.max(frame,Math.hypot(...v.map((w,j)=>w-f[j+6])));minWind=Math.min(minWind,(F[0]*v[1]-F[1]*v[0])/Math.hypot(F[0],F[1]));include(F,n.map(v=>-v));}
 }
 if(o.cloud&&(i%Math.max(1,Math.ceil(N/(o.meshRings||50)))===0||i===N))cloud.push(y.slice(0,Q).map(x=>x.slice(0,3)));
 if(i===N)break;const a=data.rows[2*i],b=data.rows[2*i+1],c=data.rows[2*i+2];for(let q=0;q<Q+2;q++){const f=y[q],p=data.A.coeff(a,angles[q]),m=data.A.coeff(b,angles[q]),r=data.A.coeff(c,angles[q]),u=rhs(f,p),v=rhs(f.map((t,k)=>t+h*u[k]/2),m),w=rhs(f.map((t,k)=>t+h*v[k]/2),m),k=rhs(f.map((t,j)=>t+h*w[j]),r);y[q]=f.map((t,j)=>t+h*(u[j]+2*v[j]+2*w[j]+k[j])/6);}
 }
 const edge=data.rows.at(-1),large=Math.hypot(y[Q+1][0],y[Q+1][1]),small=Math.hypot(y[Q][0],y[Q][1]),material=Math.abs(large-small);return {params:{C:o.C??-.38,b0:o.b0??.05,S:data.S,Q,N},edge,edgeII:{n:[edge.g,-edge.a],mNorth:-edge.g*edge.a,ell:[edge.g**3,edge.g**2*edge.a]},meridianFrames:[y[Q],y[Q+1]],triangleRadii:[small,large],material,formC:data.peak.C,actualC:C,actualGram:G,frame,minAzimuthTangent:minWind,centers,...(o.cloud?{cloud,rim:y.slice(0,Q)}:{})};}
function obj(data,file){const fs=require('fs'),Q=data.params.Q,rows=data.cloud.slice(1),out=['# open threefold polar disk, one common material triangulation','v 0 0 0'];for(const r of rows)for(const x of r)out.push('v '+x.join(' '));out.push('vt 0.5 0.5');for(let i=1;i<=rows.length;i++)for(let q=0;q<Q;q++)out.push('vt '+(.5+.5*i/rows.length*Math.cos(2*Math.PI*q/Q))+' '+(.5+.5*i/rows.length*Math.sin(2*Math.PI*q/Q)));
 const id=(i,q)=>2+i*Q+(q%Q),face=(a,b,c)=>out.push('f '+[a,b,c].map(v=>v+'/'+v).join(' '));for(let q=0;q<Q;q++)face(1,id(0,q+1),id(0,q));for(let i=0;i+1<rows.length;i++)for(let q=0;q<Q;q++){face(id(i,q),id(i+1,q+1),id(i+1,q));face(id(i,q),id(i,q+1),id(i+1,q+1));}fs.writeFileSync(file,out.join('\n')+'\n');return {vertices:1+Q*rows.length,faces:Q*(2*rows.length-1)};}
module.exports={run,scalar,setup,obj};
if(require.main===module){const o=JSON.parse(process.argv[2]||'{}'),v=run({...o,cloud:!!(o.mesh||o.cloud)});if(o.mesh){v.mesh=obj(v,o.mesh);delete v.cloud;delete v.rim;}console.log(JSON.stringify(v));}
