'use strict';
// Actual C2 scalar interpolant and its consistently differentiated Cartesian
// development. maxD denotes twice the maximum radius of this cap; it is not
// the diameter of an already closed surface. fdU/fdXxx are independent checks.
const {response}=require('./positive_polar_seed'),{FFT}=require('../r389_receiver_core');
const T=2*Math.PI;
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),norm=x=>Math.sqrt(dot(x,x)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function spline(y,k){
 const M=y.length-1,h=1/M,v=[],uv=[];
 for(let i=0;i<=M;i++){const a=j=>y[Math.abs(j)]*(j<0&&k%2?-1:1);
   if(i===0){v[i]=0;uv[i]=k>2?0:(-2*a(2)+32*a(1)-30*a(0))/(12*h*h);}
   else if(i<=M-2){v[i]=(-a(i+2)+8*a(i+1)-8*a(i-1)+a(i-2))/(12*h);
     uv[i]=(-a(i+2)+16*a(i+1)-30*a(i)+16*a(i-1)-a(i-2))/(12*h*h);}
   else {const g=i===M?[25,-48,36,-16,3]:[3,10,-18,6,-1],l=i===M?[35,-104,114,-56,11]:[11,-20,6,4,-1];v[i]=g.reduce((s,c,j)=>s+c*y[M-j],0)/(12*h);uv[i]=l.reduce((s,c,j)=>s+c*y[M-j],0)/(12*h*h);}
 }
 const p=new Array(M);for(let i=0;i<M;i++){
   const a=y[i],b=h*v[i],c=.5*h*h*uv[i],A=y[i+1]-a-b-c,B=h*v[i+1]-b-2*c,C=h*h*uv[i+1]-2*c;
   p[i]=[a,b,c,10*A-4*B+.5*C,-15*A+7*B-C,6*A-3*B+.5*C];
 }return (i,t)=>{const a=p[i];let u=0,v=0,w=0;for(let j=5;j>=0;j--){w=w*t+2*v;v=v*t+u;u=u*t+a[j];}return [u,v/h,w/(h*h)];};
}
function world(metric,cut,tip,wb,v,{Q=256,symmetry=2,sub=1,trueRim=null,collect=null}={}){
 if(Q<16||(Q&(Q-1))||!(sub>=1&&Number.isInteger(sub)))throw Error("world needs a power-of-two angular grid and positive integer subdivisions");
 const M=v[0].length-1,J=v.length-1,ref=response(metric,cut,tip,wb,M,J,2*symmetry*(3*J+1),symmetry),L=tip-cut,h=1/M;
 const zjet=ref.G.map((g,i)=>{const A=g.A,p=g.p,c=g.v;return [g.z,-L*A*c,i?L*L*(A*g.logAp*c+A*A*g.K*g.r*p/c):-L*L*A*A*Math.sqrt(g.K)];});
 const zpoly=zjet.slice(1).map((z1,i)=>{const z0=zjet[i],a=z0[0],b=h*z0[1],c=.5*h*h*z0[2],d=z1[0]-a-b-c,e=h*z1[1]-b-2*c,f=h*h*z1[2]-2*c;return [a,b,c,10*d-4*e+f/2,-15*d+7*e-f,6*d-3*e+f/2];});
 const fit=v.map((col,j)=>spline(col,symmetry*j)),F=new FFT(Q),qc=Array.from({length:Q},(_,j)=>v.map((_,k)=>Math.cos(T*j*k*symmetry/Q))),qs=Array.from({length:Q},(_,j)=>v.map((_,k)=>Math.sin(T*j*k*symmetry/Q)));
 const frame=Array.from({length:Q},(_,j)=>{const q=T*j/Q,c=Math.cos(q),s=Math.sin(q);return [0,c,-s,0,s,c,1,0,0];});
 function rates(i,f,measure){
   const x=(i+f)/M,g=metric(tip-L*x),d=fit.map(p=>p(i,f));
   if(!(g.A>0&&g.r>0&&Math.abs(g.rp/g.A)<1&&g.K>0))throw Error('off-pole rotation ceased to be regular');
   let z=0,zx=0,zxx=0;for(let j=5;j>=0;j--){zxx=f*zxx+2*zx;zx=f*zx+z;z=f*z+zpoly[i][j];}zx/=h;zxx/=h*h;
   const Rx=-L*g.rp,Rxx=L*L*(g.logAp*g.rp-g.A*g.A*g.K*g.r),ax=-L*g.logAp,la=L*g.A;
   const wr=(g.r*g.r+z*z)/2,wrx=g.r*Rx+z*zx,wrxx=Rx*Rx+g.r*Rxx+zx*zx+z*zxx;
   const out=new Array(Q);for(let q=0;q<Q;q++){
     let w=wr,wx=wrx,wxx=wrxx,wq=0;
     for(let j=0;j<=J;j++){const c=qc[q][j];w+=c*d[j][0];wx+=c*d[j][1];wxx+=c*d[j][2];wq-=symmetry*j*qs[q][j]*d[j][0];}
     const rho=Math.sqrt(2*w),u=wx/rho,uq=wq/rho,ux=(wxx-u*u)/rho,d0=1-(u/la)**2-(uq/g.r)**2,d1=la*la-u*u;
     if(!(d0>0))throw Error('squared radius has nonpositive support on audit grid');
     const root=Math.sqrt(d1),a=root/rho,omega=la*uq/(g.r*Math.sqrt(d0))*(1/rho-(ux-ax*u)/d1);
     out[q]=measure?{rho,u,ux,uq,a,omega,d:d0,ap:(la*la*ax-u*ux)/(rho*root)-a*u/rho,la,r:g.r,x}: [a,omega];
   }return out;
 }
 function turn(t,a,w){
   const l=Math.hypot(a,w),f=l?Math.sin(l)/l:1,g=l<1e-4?.5-l*l/24:(1-Math.cos(l))/(l*l);
   for(let j=0;j<9;j+=3){const x=t[j],y=t[j+1],z=t[j+2],u=a*y,v=w*z-a*x,b=-w*y;
     t[j]=x+f*u+g*a*v;t[j+1]=y+f*v-g*l*l*y;t[j+2]=z+f*b-g*w*v;}
 }
 const a=.25+Math.sqrt(3)/6,b=.5-a,x1=.5-Math.sqrt(3)/6,x2=1-x1;
 const poleRho=Math.sqrt(2*(ref.G[0].w+v[0][0])),la0=L*ref.G[0].A;
 const cp=(Math.abs(zjet[0][0]*zjet[0][2]+fit[0](0,0)[2])+(symmetry===2&&J?Math.abs(fit[1](0,0)[2]):0))/(la0*la0*poleRho);
 let maxG=0,maxC=cp,minSupport=poleRho,maxD=2*poleRho,atG=null,atC=[0,0],edge=null,fdU=0,fdXxx=0;
 const recent=[];
 for(let i=0;i<M;i++){
   for(let step=0;step<sub;step++){const u=rates(i,(step+x1)/sub,false),v=rates(i,(step+x2)/sub,false),d=h/sub;
     for(let j=0;j<Q;j++){turn(frame[j],d*(a*u[j][0]+b*v[j][0]),d*(a*u[j][1]+b*v[j][1]));turn(frame[j],d*(b*u[j][0]+a*v[j][0]),d*(b*u[j][1]+a*v[j][1]));}}
   const R=rates(i,1,true),X=[],U=[],Xxx=[];
   for(let j=0;j<Q;j++){const g=R[j],p=frame[j];X.push([0,3,6].map(k=>g.rho*p[k]));U.push([0,3,6].map(k=>-(g.u*p[k]+g.rho*g.a*p[k+1])/g.la));
     Xxx.push([0,3,6].map(k=>(g.ux-g.rho*g.a*g.a)*p[k]+(2*g.u*g.a+g.rho*g.ap)*p[k+1]+g.rho*g.a*g.omega*p[k+2]));}
   recent.push({X,U,Xxx,la:R[0].la});
   if(recent.length===5){
     const mid=recent[2];for(let j=0;j<Q;j++)for(let k=0;k<3;k++){
       const f=recent.map(z=>z.X[j][k]),dx=(f[0]-8*f[1]+8*f[3]-f[4])/(12*h),dd=(-f[0]+16*f[1]-30*f[2]+16*f[3]-f[4])/(12*h*h);
       fdU=Math.max(fdU,Math.abs(dx/mid.la+mid.U[j][k]));fdXxx=Math.max(fdXxx,Math.abs(dd-mid.Xxx[j][k])/(mid.la**2));
     }recent.shift();
   }
   const qder=(ar,n)=>[0,1,2].map(k=>F.op(ar.map(f=>f[k]),n)),Xq=qder(X,1),Xqq=Xq.map(f=>F.op(f,1)),Uq=qder(U,1);
   const r=R[0].r,la=R[0].la;const ef=[];for(let j=0;j<Q;j++){
     const u=U[j],t=Xq.map(f=>f[j]/r),normal=cross(u,t),len=norm(normal);
     const N=normal.map(f=>f*(dot(normal,X[j])<0?-1:1)/len),E=dot(u,u),F0=dot(u,t),G=dot(t,t),det=E*G-F0*F0;
     const err=Math.abs((E+G)/2-1)+Math.hypot((E-G)/2,F0),l=dot(Xxx[j],N)/(la*la),m=dot(Uq.map(f=>f[j]),N)/r,n=dot(Xqq.map(f=>f[j]),N)/(r*r),H=(l*G+n*E-2*m*F0)/(2*det);
     const C=Math.abs(H)+Math.sqrt(Math.max(0,H*H-(l*n-m*m)/det)),supp=dot(N,X[j]);
     if(C>maxC){maxC=C;atC=[(i+1)/M,T*j/Q];}if(err>maxG){maxG=err;atG=[(i+1)/M,T*j/Q];}
     maxD=Math.max(maxD,2*norm(X[j]));minSupport=Math.min(minSupport,supp);if(i===M-1)ef.push({X:X[j],U:u,T:t.map(v=>v/Math.sqrt(G)),N});
   }if(i===M-1)edge=ef;
   if(collect){const t=tip-L*(i+1)/M,m=metric(t),A=Xxx.map((u,j)=>u.map((b,k)=>b/(la*la)-m.logAp*U[j][k]/m.A));
     collect({t,r,metric:m,X,U,A,Vcols:Xq.map(c=>c.map(v=>v/r)),Bcols:Uq.map(c=>c.map(v=>v/r)),Ccols:Xqq.map(c=>c.map(v=>v/(r*r)))});}
 }
 let seam=null;if(trueRim){const dist=(a,b)=>Math.hypot(...a.map((x,j)=>x-b[j]));seam={};for(const key of ['X','U','T','N'])seam[key]=Math.max(...edge.map((z,i)=>dist(z[key],trueRim[i][key])));}
 return {maxG,maxC,minSupport,maxD,poleC:cp,atG,atC,fdU,fdXxx,seam,edge};
}
module.exports={world};
