'use strict';
const P=require('./threefold_receiver_north'),Cp=require('./c3_cap_height_band');
const add=(a,b,t)=>a.map((v,i)=>v+t*b[i]),mul=(a,t)=>a.map(v=>t*v),rotate=(q,v)=>[Math.cos(q)*v[0]+Math.sin(q)*v[1],-Math.sin(q)*v[0]+Math.cos(q)*v[1],v[2]];
function capRows(old,L,cut,Q,steps,rad,K){
 const [C,b0,S]=Cp.input.N,A=P.setup(C,b0),angles=Array.from({length:Q},(_,j)=>2*Math.PI*j/Q),Y=angles.map(q=>[0,0,0,Math.cos(q),Math.sin(q),0,-Math.sin(q),Math.cos(q),0,0,0,1]),records=[];
 let y=A.start.slice();
 function scalar(y,h){const a=A.derivative(y),b=A.derivative(add(y,a,h/2)),c=A.derivative(add(y,b,h/2)),d=A.derivative(add(y,c,h));return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
 function ode(v,l,m){const out=new Array(12);for(let j=0;j<3;j++){out[j]=v[j+3];out[j+3]=l*v[j+9];out[j+6]=m*v[j+9];out[j+9]=-l*v[j+3]-m*v[j+6];}return out;}
 function step(h){const a=A.geom(y),mid=scalar(y,h/2),b=A.geom(mid);y=scalar(mid,h/2);const c=A.geom(y);
 for(let j=0;j<Q;j++){const l=A.coeff(a,angles[j]),m=A.coeff(b,angles[j]),n=A.coeff(c,angles[j]),t=Y[j],u=ode(t,l[0],l[1]),v=ode(add(t,u,h/2),m[0],m[1]),w=ode(add(t,v,h/2),m[0],m[1]),z=ode(add(t,w,h),n[0],n[1]);
 for(let k=0;k<12;k++)t[k]+=h*(u[k]+2*v[k]+2*w[k]+z[k])/6;}}
 const n0=Math.ceil(steps*cut/S);for(let i=0;i<n0;i++)step(cut/n0);
 const ns=Math.max(22,Math.round(rad*(S-cut)/old)),requested=Array.from({length:ns+1},(_,j)=>cut+(S-cut)*j/ns);
 for(let j=1;j<K+3;j++){const t=S+old-L*j/(K+3);if(t>cut&&t<S)requested.push(t);}requested.sort((a,b)=>a-b);
 for(let j=0;j<requested.length;j++){const t=requested[j];if(j>0){const h=t-requested[j-1];if(h<=1e-10)continue;const n=Math.max(1,Math.ceil(h*steps/S));for(let k=0;k<n;k++)step(h/n);}const e=A.geom(y),w=[],v=[];
 for(let j=0;j<Q;j++){const q=angles[j],f=Y[j],X=f.slice(0,3),U=f.slice(3,6),T=f.slice(6,9),N=f.slice(9,12),[l,m,n]=A.coeff(e,q);
  const us=mul(U,-1),uq=mul(T,e.r),ss=mul(N,l),sq=T.map((x,i)=>-e.p*x-e.r*m*N[i]),qq=U.map((x,i)=>e.r*(-e.p*x+e.r*n*N[i]));w.push([X,us,ss]);v.push({base:[us,uq,ss,sq,qq].map(x=>rotate(q,x)),speed:e.r,vs:-e.p,ds:0,dq:1,w:1/Q});}
  records.push({s:old+S-t,y:w,e:v,g0:{A:1,B:e.r*e.r,K:e.K,a1:0,b1:-2*e.p/e.r,b2:-2*(e.K+(e.p/e.r)**2)}});
 }return records.reverse();
}
function curvePrice(rows,L){
 let m=0;for(const row of rows){const n=row.y.length,a=row.y[0][0],b=row.y[n/2][0],dx=a[0]+b[0],dz=a[2]-b[2],d=Math.hypot(dx,dz),z=.5*(a[2]+b[2]);
 m=Math.max(m,-a[0]*b[0]>=dz*dz/2&&Math.SQRT2*Math.max(Math.abs(z),Math.abs(Cp.input.H-z))>2*d?d:Math.abs(dx));}return m;
}
module.exports={capRows,curvePrice};