'use strict';
const Cap=require('./circle_front/explicit_flexible_cap'),L=require('./c2_polarized_full_kernel'),A=require('./c2_exact_caps_r1436_axis_movie');
const pi=Math.PI,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=x=>Math.hypot(...x),add=(a,b,h=1)=>a.map((v,i)=>v+h*b[i]),mul=(a,h)=>a.map(v=>v*h),sw=t=>t**3*(10-15*t+6*t*t),dsw=t=>30*t*t*(1-t)**2,ddsw=t=>60*t*(1-t)*(1-2*t);
function target(y,t,q){const [A,u,r,,o0,o2,o4]=y,d=1-2*t,k=1-u*u,sc=2*u*k/r,a=A**d,si=Math.sin(q),co=Math.cos(q),p=Cap.point(a,u*si,u*co,sc**2),X=[o0+o2*d*d+o4*d**4+p.F[2],p.F[1],p.F[0]],V=p.X[0].map((v,j)=>-(si*v+co*p.X[1][j])*sc/(2*k)),ell=si*si*p.shape[0][0]+2*si*co*p.shape[0][1]+co*co*p.shape[1][1],N=[p.N[2],p.N[1],p.N[0]];return {X,U:[V[2],V[1],V[0]],D:mul(N,-ell),N,ell,K:p.K};}
function trig(x,n){const a=[1],d=[0];if(n>1){a.push(x);d.push(1);}for(let i=2;i<n;i++){a.push(2*x*a[i-1]-a[i-2]);d.push(2*a[i-1]+2*x*d[i-1]-d[i-2]);}return [a,d];}
function ray(v,row,phase,q,o,control=[]){
 const {J,H}=o,W=v[3],c=Math.cos(q),s=Math.sin(q),co=[0,c,s],sn=[0,-s,c],local=x=>[x[0],dot(x,co),dot(x,sn)],world=x=>[x[0],x[1]*c-x[2]*s,x[1]*s+x[2]*c],end=target(v,phase,q),initial={X:row.X,U:row.U,D:mul(row.N,(row.K+row.m*row.m)/row.n)},dx=local(add(end.X,initial.X,-1));
 function toAngle(r){let [x,y,z]=local(r.U),[a,b,c]=local(r.D),len=Math.hypot(x,y);if(len<.05)throw Error('unit tangent angle chart');return [Math.atan2(-y,x),Math.asin(Math.max(-1,Math.min(1,z))),(y*a-x*b)/(len*len),c/len];}
 const f=toAngle(initial),g=toAngle(end),xi=(1-2*phase)*Math.cos(2*q),nodes=Array.from({length:H},(_,i)=>-1+2*i/(H-1)),b=nodes.map((x,j)=>nodes.reduce((p,z,i)=>j===i?p:p*(xi-z)/(x-z),1)),coeff=Array.from({length:J},(_,j)=>dot(b,v.slice(7+j*H,7+(j+1)*H)));
 function at(x,z){const x2=x*x,h=x*(1-x),d=2*x-1,[A,V]=trig(d,J),shape=64*h**3,sp=192*h*h*(1-2*x);
  const val=[0,1].map(i=>{const a=f[i],da=g[i]-a,p=f[i+2]*W,b=g[i+2]*W,series=i?z[2]:dot(A,coeff)+z[0]+z[1]*d,sd=i?0:2*(dot(V,coeff)+z[1]);
   let yc=a+x2*(3-2*x)*da+x*(1-x)**2*p+x2*(x-1)*b+shape*series,dy=(6*x*(1-x)*da+(1-4*x+3*x2)*p+(3*x2-2*x)*b+sp*series+shape*sd)/W;
   for(let j=0;j<control.length;j+=4){const mode=control[j],freq=control[j+1],wa=control[j+2],wb=control[j+3],zz=A[mode]||0,dzz=V[mode]||0,amp=i?Math.sin(2*freq*q)*wb:Math.cos(2*freq*q)*wa;yc+=shape*zz*amp;dy+=(sp*zz+2*shape*dzz)*amp/W;}
   return [yc,dy];});
  const a=val[0][0],be=val[1][0],ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(be),sb=Math.sin(be),u=[ca*cb,-sa*cb,sb],ua=[-sa*cb,-ca*cb,0],ub=[-ca*sb,sa*sb,cb],us=ua.map((v,i)=>v*val[0][1]+ub[i]*val[1][1]);return {u,us,j:[mul(ua,shape),mul(ua,shape*d),mul(ub,shape)]};}
 function integrate(z,N,jac=false){const x=[0,0,0],j=Array.from({length:3},()=>[0,0,0]);for(let i=0;i<=2*N;i++){const a=at(i/(2*N),z),f=W*(i===0||i===2*N?1:i%2?4:2)/(6*N);for(let l=0;l<3;l++){x[l]+=f*a.u[l];if(jac)for(let k=0;k<3;k++)j[k][l]+=f*a.j[k][l];}}return {x,j,e:add(dx,x,-1)};}
 function shoot(N=36){let z=[0,0,0],v=integrate(z,N,true),i=0;
  for(;i<16&&norm(v.e)>2e-11;i++){let d=L.chol(v.j.map((a,k)=>v.j.map((b,l)=>dot(a,b)+(k===l?1e-10:0))))(v.j.map(a=>dot(a,v.e))),amp=1/Math.max(1,...d.map(v=>Math.abs(v)/1.2)),ok=false;for(let s of [1,.5,.25,.125,.0625]){const p=add(z,d,s*amp),u=integrate(p,N,true);if(norm(u.e)<norm(v.e)){z=p;v=u;ok=true;break;}}if(!ok)break;}
  return {z,i,gap:norm(v.e)};}
 // The quintic endpoint correction enforces the exact C2 cap join even
 // when the three shooting controls come from a finite angular basis.
 function grid(z,N){const raw=Array.from({length:2*N+1},(_,i)=>at(i/(2*N),z)),cum=[[0,0,0]];for(let i=0;i<N;i++)cum.push(cum[i].map((v,j)=>v+W*(raw[2*i].u[j]+4*raw[2*i+1].u[j]+raw[2*i+2].u[j])/(6*N)));
  const diff=add(dx,cum[N],-1);return {rawGap:norm(diff),jet:cum.map((x,i)=>{const t=i/N,p=raw[2*i];return [add(initial.X,world(add(x,diff,sw(t)))),world(add(p.u,diff,dsw(t)/W)),world(add(p.us,diff,ddsw(t)/(W*W)))];})};}
 return {initial,end,W,shoot,grid,integrate};}
function coefficients(y,hard,o={J:6,H:5},N=40,controls=null){const all=[],stats=[];for(const v of hard.result){const t=v.phase,Q=hard.Q,row=[],z=[];for(let i=0;i<Q;i++){const q=2*pi*i/Q,a=ray(y,v.rows[i],t,q,o,controls?controls(t):[]).shoot(N);row.push(a.z);z.push(a.gap);}
  const spec=Array.from({length:3},(_,l)=>Array.from({length:Math.floor(Q/4)},(_,j)=>row.reduce((u,a,i)=>u+a[l]*(l===2?Math.sin(4*pi*i*j/Q):Math.cos(4*pi*i*j/Q))*(j?2:1)/Q,0)));
  all.push({t,spec});stats.push({t,maxShootingGap:Math.max(...z),maxControl:Math.max(...row.flat().map(Math.abs))});}return {all,stats};}
function coeffAt(f,t,q){let k=0;while(k+2<f.length&&t>f[k+1].t)k++;const a=f[k],b=f[k+1],z=b?sw(Math.max(0,Math.min(1,(t-a.t)/(b.t-a.t)))):0;return a.spec.map((s,l)=>s.reduce((v,w,j)=>v+((1-z)*w+z*(b?.spec[l][j]||0))*(l===2?Math.sin(2*j*q):Math.cos(2*j*q)),0));}
module.exports={target,ray,coefficients,coeffAt};