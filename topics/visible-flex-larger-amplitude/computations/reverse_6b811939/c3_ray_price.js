'use strict';
const {surface}=require('./c3_finite_fermi');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
const ranges=[[0,.065],[0,.15],[.025,.24],[.09,.35],[.18,.49],[.28,.59],[.38,.69],[.46,.77],[.55,.86],[.65,.95],[.75,1],[.86,1],[.945,1]];
function shoot(A,z,o={}){
 const Q=A.rows[0].base.length,n=o.rays||24,steps=o.steps||105,L=A.rows.at(-1).s,h=L/steps,J=A.J,move=A.local(z),angles=Array.from({length:Q},(_,j)=>2*Math.PI*j/Q);
 const rows=A.rows.map(r=>{const w=r.base.map(u=>u.map(v=>v.slice()));move(r.s,L,angles,w);return {s:r.s,w};}),F=surface(rows,Q);
 function run(s,a,grad){
  const [u,v,b,c,d]=F(s,a[0]),E=dot(u,u),G=dot(v,v),f=dot(u,v),det=E*G-f*f,qp=a[1],speed=Math.sqrt(E+qp*(2*f+qp*G)),acc=b.map((w,i)=>w+qp*(2*c[i]+qp*d[i])),x=dot(u,acc),y=dot(v,acc),dz=[qp,((G*x-f*y)*qp+f*x-E*y)/det,speed],N=cross(u,v).map(y=>y/Math.sqrt(det));
  if(!grad)return dz;
  const kn=dot(acc,N)/speed,er=N[0]*Math.cos(a[0])+N[1]*Math.sin(a[0]),normalZ=N[2],p=new Float64Array(A.nctrl);
  for(let i=0;i<ranges.length;i++){const [l,r]=ranges[i],t=(s/L-l)/(r-l);if(!(t>0&&t<1))continue;
   const g=-kn*(A.dirs[i][0]*er+A.dirs[i][1]*normalZ)*(L*(r-l))**2*(64/24)*(t*(1-t))**3;
   for(let j=0;j<J;j++)p[i*J+j]=g*Math.cos(3*j*a[0]);
  }return [dz,p];
 }
 const all=[],add=(v,w,d)=>v.map((a,i)=>a+d*w[i]);
 for(let i=0;i<=n;i++){let a=[i*Math.PI/(3*n),0,0],g=new Float64Array(A.nctrl);
  for(let k=0;k<steps;k++){let s=k*h,v=run(s,a,true),b=run(s+h/2,add(a,v[0],h/2),true),c=run(s+h/2,add(a,b[0],h/2),true),d=run(s+h,add(a,c[0],h),true);a=a.map((t,j)=>t+h*(v[0][j]+2*b[0][j]+2*c[0][j]+d[0][j])/6);for(let j=0;j<g.length;j++)g[j]+=h*(v[1][j]+2*b[1][j]+2*c[1][j]+d[1][j])/6;}
  const [u,v]=F(L,a[0]),p=(dot(u,v)+a[1]*dot(v,v))/Math.sqrt(dot(u,u)+2*a[1]*dot(u,v)+a[1]**2*dot(v,v));all.push({q:a[0],L:a[2],p,d:Array.from(g)});
 }
 const slope=Math.min(...all.slice(1).map((a,i)=>(a.q-all[i].q)*3*n/Math.PI));if(!(slope>.1))throw Error('ray endpoint map lost monotonicity');
 // Compare at the same terminal material labels. Frozen-endpoint first variation is integrated on every ray.
 const targets=all.map((_,i)=>Math.PI*i/(3*n)),values=targets.map((q,j)=>{let k=0;while(k+2<all.length&&all[k+1].q<q)k++;const a=all[k],b=all[k+1],f=(q-a.q)/(b.q-a.q);const dx=b.q-a.q,mu=f*f*(3-2*f),d0=f*(1-f)**2,d1=f*f*(f-1),i0=Math.max(0,k-1),i1=Math.min(n,k+2),before=all[i0],after=all[i1];
   return {q,L:a.L+mu*(b.L-a.L)+dx*(d0*a.p+d1*b.p),d:a.d.map((v,i)=>v+mu*(b.d[i]-v)+dx*(d0*(k>0?(b.d[i]-before.d[i])/(b.q-before.q):0)+d1*(k+1<n?(after.d[i]-a.d[i])/(after.q-a.q):0)))};});
 return {values,slope,range:Math.max(...values.map(v=>v.L))-Math.min(...values.map(v=>v.L)),raw:all.map(v=>[v.q,v.L])};
}
module.exports={shoot};