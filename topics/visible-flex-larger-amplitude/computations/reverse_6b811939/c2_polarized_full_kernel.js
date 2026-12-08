'use strict';
const L=require('./c2_polarized_linear');
const pi=Math.PI;
function basis(N,J,parity,mirror){
  const a=[],mmax=2*J+1;
  for(let m=-mmax;m<=mmax;m++)if(Math.abs(m)%2===(parity>0?1:0))for(let l=Math.abs(m);l<=N;l++)a.push([0,m,l]);
  for(let m=0;m<=mmax;m++)if(m%2===(parity>0?0:1)&&(m||mirror>0))for(let l=m;l<=N;l++)a.push([1,m,l]);
  return a;
}
function rows(g,b,N,J,parity,mirror,Q,visit){
 const src=basis(N,J,parity,mirror),M=src.length,ang=[];
 for(let j=0;j<Q;j++){const q=2*pi*(j+.5)/Q;ang.push(src.map(([k,m])=>{let y=(k?m:m-1)*q,c=Math.cos(y),s=Math.sin(y);return k?(mirror>0?[c,-s]:[s,c]):mirror>0?[c,s]:[-s,c];}));}
 let area=0,mark=null;const e=(n)=>new Float64Array(n),vec=Array.from({length:12},()=>e(M));
 for(let i=1;i<g.s.length-1;i++){
   let z=g.s[i],{r,p,w,dir}=z,B=b*z.B,f=b*z.f,T=b*z.T,ds=(g.s[i+1].s-g.s[i-1].s)/2;
   let {Y,Yp}=L.harmonic(N,pi*z.s/g.L), y=src.map(([k,m,l])=>Y[Math.abs(m)][l]),dy=src.map(([k,m,l])=>Yp[Math.abs(m)][l]*pi/g.L);
   for(let j=0;j<Q;j++){
     const q=2*pi*(j+.5)/Q,c=Math.cos(2*q),s=Math.sin(2*q),ur=dir*(p-2*w*T*c),ut=dir*w*T*s,uz=w+2*p*T*c,vr=3*B*s/r,vz=-2*dir*f*s/r,E=ur*ur+ut*ut+uz*uz,G=vr*vr+1+vz*vz,F=ur*vr+ut+uz*vz,D=E*G-F*F,wt=r*Math.sqrt(D)*ds/Q;
     const xr=r-2*B*c,xt=B*s,xz=dir*(z.z+f*c)+(dir>0?0:g.w.H)-g.w.H/2,cq=Math.cos(q),sq=Math.sin(q);
     const [ss,st,tt,dr,dt,dz,tx,ty,tz,rx,ry,rz]=vec;
     for(let t=0;t<M;t++){
       let [k,m]=src[t],[v,vp]=ang[j][t],a,b,h;
       if(k){dr[t]=dt[t]=0;dz[t]=y[t]*v;a=2*uz*dy[t]*v;b=vz*dy[t]*v+uz*m*y[t]*vp/r;h=2*vz*m*y[t]*vp/r;}
       else{dr[t]=y[t]*v;dt[t]=y[t]*vp;dz[t]=0;
       a=2*dy[t]*(ur*v+ut*vp);b=dy[t]*(vr*v+vp)+m*y[t]/r*(-ur*vp+ut*v);h=2*m*y[t]/r*(-vr*vp+v);}
       ss[t]=a/E;st[t]=(E*b-F*a)/(E*Math.sqrt(D));tt[t]=(E*h-2*F*b+F*F/E*a)/D;
       tx[t]=dr[t]*cq-dt[t]*sq;ty[t]=dr[t]*sq+dt[t]*cq;tz[t]=dz[t];
       let cr=xt*dz[t]-xz*dt[t],ct=xz*dr[t]-xr*dz[t];rx[t]=cr*cq-ct*sq;ry[t]=cr*sq+ct*cq;rz[t]=xr*dt[t]-xt*dr[t];
     }
     visit(vec,wt,z.s,q);area+=wt;
   }
 }return area;
}
function chol(a) {
 let n=a.length;for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
  let v=a[i][j];for(let k=0;k<j;k++)v-=a[i][k]*a[j][k];
  if(i===j){if(!(v>1e-17))throw Error('nonpositive pivot '+i+' '+v);a[i][i]=Math.sqrt(v);}else a[i][j]=v/a[j][j];
 }
 return x=>{let y=Array.from(x);for(let i=0;i<n;i++){for(let j=0;j<i;j++)y[i]-=a[i][j]*y[j];y[i]/=a[i][i];}for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)y[i]-=a[j][i]*y[j];y[i]/=a[i][i];}return y;};
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function spectral(P,br,b,N,J,parity,mirror,nr,nq) {
 const g=L.mesh(P,br,nr,b),n=basis(N,J,parity,mirror).length,buf=()=>new Float64Array(n),mat=()=>Array.from({length:n},buf),H=mat(),M=mat(),R=Array.from({length:6},buf);
 const area=rows(g,b,N,J,parity,mirror,nq,([a,c,d,x,y,z,...rs],wt)=>{
  for(let i=0;i<n;i++){
   let ai=wt*a[i],ci=2*wt*c[i],di=wt*d[i],xi=wt*x[i],yi=wt*y[i],zi=wt*z[i],hi=H[i],mi=M[i];
   for(let j=0;j<=i;j++){hi[j]+=a[j]*ai+c[j]*ci+d[j]*di;mi[j]+=x[j]*xi+y[j]*yi+z[j]*zi;}
   for(let j=0;j<6;j++)R[j][i]+=wt*rs[j][i];
  }
 });
 const active=parity>0?(mirror>0?[2]:[5]):(mirror>0?[0,4]:[1,3]);
 const constraints=active.map(i=>{const r=R[i],norm=Math.hypot(...r);if(!(norm>0))throw Error('missing rigid projection');return r.map(x=>x/norm);});
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){if(j<i)M[j][i]=M[i][j];for(let r of constraints)H[i][j]+=area*r[i]*r[j];H[i][j]+=1e-10*M[i][j];}
 const solve=chol(H),C=constraints.map(solve),B=constraints.map(r=>C.map(c=>dot(r,c))),bSolve=chol(B),mv=x=>M.map(y=>dot(y,x));
 function proj(v){const y=solve(v),t=bSolve(constraints.map(c=>dot(c,y)));return y.map((v,i)=>v-C.reduce((s,c,j)=>s+c[i]*t[j],0));}
 let x=Array.from({length:n},(_,i)=>Math.sin((i+1)*Math.sqrt(2)));
 for(let j=0;j<47;j++){const y=proj(mv(x)),t=Math.sqrt(dot(y,mv(y))/area);x=y.map(u=>u/t);}
 let sum=0,mass=0,peak=0,where=[],rigid=new Float64Array(6);
 const gf=L.mesh(P,br,2*nr,b),At=rows(gf,b,N,J,parity,mirror,2*nq+2,([a,c,d,u,v,w,...rs],wt,s,q)=>{const A=dot(a,x),B=dot(c,x),D=dot(d,x),eu=dot(u,x),ev=dot(v,x),ew=dot(w,x),p=Math.abs((A+D)/2)+Math.hypot((A-D)/2,B);
  if(p>peak){peak=p;where=[s,q];}mass+=wt*(eu*eu+ev*ev+ew*ew);sum+=wt*(A*A+2*B*B+D*D);for(let i=0;i<6;i++)rigid[i]+=wt*dot(rs[i],x);
 });
 return {N,J,parity,mirror,nr,nq,variables:n,removedRigid:constraints.length,rmsStrainPerUnitRmsVelocity:Math.sqrt(sum/mass),maxStrain:peak,where,velocityRms:Math.sqrt(mass/At),independentRigidProjectionOverArea:Math.hypot(...rigid)/At};
}
module.exports={basis,rows,chol,spectral};
if(require.main===module)for(let [n,j,nr,nq]of [[7,2,26,18],[11,3,40,24],[15,4,56,30]])for(let p of [1,-1])for(let m of [1,-1]){let w=L.word;console.log(JSON.stringify(spectral(w.P,w.br,w.b,n,j,p,m,nr,nq)));}
