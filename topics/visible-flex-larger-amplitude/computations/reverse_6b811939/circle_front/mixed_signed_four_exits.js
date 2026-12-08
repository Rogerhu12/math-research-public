'use strict';
const base=require('./mixed_whole_cylinder_transition');
function derivative(a,i,dx,offset=0,jump=0) {
  const n=a.length;
  function get(j){const k=Math.floor(j/n);return a[j-k*n]+k*jump;}
  return (45*(get(i+offset+1)-get(i+offset-1))-9*(get(i+offset+2)-get(i+offset-2))+get(i+offset+3)-get(i+offset-3))/(60*dx);
}
function four(A,rhs,t,step){
 const a=rhs(A,t), B=A.map((v,j)=>v+step*a[j]/2), b=rhs(B,t+step/2), C=A.map((v,j)=>v+step*b[j]/2), c=rhs(C,t+step/2), D=A.map((v,j)=>v+step*c[j]),d=rhs(D,t+step);
 for(let j=0;j<A.length;j++)A[j]+=step*(a[j]+2*b[j]+2*c[j]+d[j])/6;
}
function baseRim(n,ne,kind){
 const dx=8*Math.PI/n,L=220,T=4.08,nSteps=Math.ceil(T/(.42*dx)),xj=i=>(i-n/2)*dx;
 const Y=new Float64Array(2*n);
 for(let i=0;i<n;i++){const [u,v,h,hp,k,kp]=base.coeff(0,xj(i),true),r=L-hp*kp;Y[i]=Y[n+i]=Math.log(r*(1+Math.sqrt(1-(h*k/r)**2))/(2*L));}
 function rhs(y,t){
  const dy=new Float64Array(2*n),a=y.subarray(0,n),b=y.subarray(n);
  for(let i=0;i<n;i++){const [u,v,h,hp,k,kp]=base.coeff(t,xj(i),true),R=2*L*Math.exp(a[i]),S=2*L*Math.exp(b[i]),rr=Math.sqrt(S/R),m=h*k*rr/R,d=h*k/(rr*S);
   dy[i]=((1-m)*derivative(a,i,dx)+2*hp*k*rr/R)/(1+m);
   dy[n+i]=(-(1-d)*derivative(b,i,dx)+2*h*kp/(rr*S))/(1+d);}
  return dy;
 }
 for(let j=0;j<nSteps;j++)four(Y,rhs,j*T/nSteps,T/nSteps);
 function interp(x,off){
  const t=x/dx+n/2,j=Math.floor(t)-3;
  let a=0;for(let k=0;k<8;k++){let w=1;for(let l=0;l<8;l++)if(l!==k)w*=(t-j-l)/(k-l);a+=w*Y[off+((j+k)%n+n)%n];}return a;
 }
 const top=kind==='top',width=top?7:1.1,dq=width/ne;
 const R=new Float64Array(ne),gamma=new Float64Array(ne);
 for(let i=0;i<ne;i++){const q=-width/2+i*dq, xi=top?2*q-T:T-2*q, c=base.coeff(T,xi,true);
  R[i]=L*Math.exp(interp(xi,top?0:n));
  gamma[i]=(top?c[2]:-c[4])/Math.sqrt(2*R[i]);}
 const kappa=gamma.map((v,i)=>-2*derivative(gamma,i,dq)/R[i]);
 return {R,gamma,kappa,dq,top};
}
function solve(rim,z,cs,W,steps){
 const {R:R0,gamma,kappa:k,dq,top}=rim,n=k.length,eta=top?1/z:z;
 const kp=k.map((x,i)=>derivative(k,i,dq)),A=new Float64Array(16*n);
 // R, R_s, N, M; X[3], U[3], T[3], ambient normal[3].
 function set(j,i,val){A[j*n+i]=val;}
 const velocity=[new Float64Array(n),new Float64Array(n),new Float64Array(n)],jump=[];
 for(let i=0;i<n;i++){const a=gamma[i]/Math.sqrt(eta),w=Math.sqrt(1-a*a),t=1-2*a*a,s=2*a*w;
  const U=top?[0,1,0]:[1,0,0],V=top?[t,0,s]:[0,t,s],N=top?[-s,0,t]:[0,-s,t];
  set(0,i,R0[i]);set(2,i,1/Math.sqrt(eta-gamma[i]**2));
  for(let c=0;c<3;c++){set(7+c,i,U[c]);set(10+c,i,V[c]);set(13+c,i,N[c]);velocity[c][i]=R0[i]*V[c];}
 }
 for(let c=0;c<3;c++){let x=0;const weights=[11,-93,802,802,-93,11];for(let i=0;i<n;i++){set(4+c,i,x);for(let j=0;j<6;j++)x+=dq*weights[j]*velocity[c][(i+j-2+n)%n]/1440;}jump.push(x);}
 let minN=Infinity,maxAbsM=0,Cmax=0,minFactor=Infinity,gram=0,frame=0;
 function rhs(y,s,measure=false){
  const dy=new Float64Array(y.length),N=y.subarray(2*n,3*n),M=y.subarray(3*n,4*n),L=N.map((v,i)=>(M[i]*M[i]-1)/v);
  for(let i=0;i<n;i++){const R=y[i],Rs=y[n+i],kk=k[i],p=cs*s,m=p*kk*kk*M[i],l=p*p*kk**3*L[i],nn=kk*N[i];
   dy[i]=Rs;dy[n+i]=p*p*kk**4*R;
   dy[2*n+i]=p*(2*kp[i]*M[i]+kk*derivative(M,i,dq))/R+Rs/R*(p*p*kk*kk*L[i]-N[i]);
   dy[3*n+i]=p*(3*kp[i]*L[i]+kk*derivative(L,i,dq))/R-2*Rs*M[i]/R-(s?M[i]/s:0);
   if(measure){minN=Math.min(minN,N[i]);maxAbsM=Math.max(maxAbsM,Math.abs(M[i]));minFactor=Math.min(minFactor,1-M[i]*M[i]);Cmax=Math.max(Cmax,Math.abs((l+nn)/2)+Math.hypot((l-nn)/2,m));}
   let uu=0,uq=0,qq=0,ff=0;
   for(let c=0;c<3;c++){const u=y[(7+c)*n+i],t=y[(10+c)*n+i],b=y[(13+c)*n+i];
    dy[(4+c)*n+i]=u;dy[(7+c)*n+i]=-l*b;dy[(10+c)*n+i]=-m*b;dy[(13+c)*n+i]=l*u+m*t;
    if(measure){const xq=derivative(y.subarray((4+c)*n,(5+c)*n),i,dq,0,jump[c])/R;uu+=u*u;uq+=u*xq;qq+=xq*xq;ff+=(xq-t)**2;}
   }
   if(measure){gram=Math.max(gram,Math.abs(uu-1),Math.abs(uq),Math.abs(qq-1));frame=Math.max(frame,Math.sqrt(ff));}
  }
  return dy;
 }
 for(let j=0;j<steps;j++){if(j%Math.max(1,Math.floor(steps/16))===0)rhs(A,W*j/steps,true);four(A,rhs,W*j/steps,W/steps);}
 rhs(A,W,true);
 const y=A.slice((top?5:4)*n,(top?6:5)*n);
 return {z,cs,W,steps,minN,maxAbsM,minFactor,Cfield:Cmax,gram,frame,axisDisplacement:y};
}
function run(n=512,ne=192,steps=80,W=25,cs=120,kind='top'){
 if(!(n>=128&&ne>=48&&W>0&&steps>=10&&cs>0&&(kind==='top'||kind==='right')))throw Error('invalid budget');
 const rim=baseRim(n,ne,kind),z=[6,20,100],values=z.map(v=>solve(rim,v,cs,W,steps)),a=kind==='top'?z.map(v=>1/v):z,
 mu=(a[1]-a[0])/(a[2]-a[0]);let nonAffine=0;
 for(let i=0;i<ne;i++){const r=values.map(v=>v.axisDisplacement[i]);nonAffine=Math.max(nonAffine,Math.abs(r[1]-(r[0]+mu*(r[2]-r[0]))));}
 return {n,ne,steps,W,cs,kind,rimR:[Math.min(...rim.R),Math.max(...rim.R)],maxKappa:Math.max(...rim.kappa.map(Math.abs)),nonAffine,states:values.map(({axisDisplacement,...v})=>v)};
}
module.exports={baseRim,solve,run};
if(require.main===module)console.log(JSON.stringify(run(...process.argv.slice(2).map((v,i)=>i===5?v:Number(v)))));
