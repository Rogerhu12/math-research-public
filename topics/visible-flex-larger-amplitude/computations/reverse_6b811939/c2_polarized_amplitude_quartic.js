'use strict';
const A=require('./c2_polarized_amplitude_price'),C=require('./c2_polarized_amplitude_cubic'),V=require('./c2_polarized_continuation'),R=require('./c2_polarized_radius');
const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],labels=['X','U','W','A','M','N'];
function deriv(x,y,i){const first=Math.min(x.length-5,Math.max(0,i-2));let d=0,dd=0;for(let k=first;k<first+5;k++){let a=1,b=0,c=0;for(let t=first;t<first+5;t++)if(k!==t){const v=x[k]-x[t],r=(x[i]-x[t])/v;c=c*r+2*b/v;b=b*r+a/v;a*=r;}d+=(y[k]-y[i])*b;dd+=(y[k]-y[i])*c;}return [d,dd];}

function harmonic(a,j,force){const {N,g,z}=a,s=g.map(t=>t.s),[A0,D0,L0]=force,lo=Array(N).fill(0),hi=Array(N).fill(0),dg=Array(N).fill(1),v=Array(N).fill(0),q=Array(N).fill(0),p=q.slice(),w=q.slice();
 if(j===0){const dz=q.slice();for(let i=1;i<N-1;i++){const u=g[i];p[i]=A0[i];dz[i]=D0[i]-u.dir*u.p/u.w*deriv(z,A0,i)[0];}dz[0]=dz[1];dz[N-1]=dz[N-2];for(let i=1;i<N;i++)w[i]=w[i-1]+(z[i]-z[i-1])*(dz[i]+dz[i-1])/2;}
 else{for(let i=1;i<N-1;i++){const u=g[i],left=z[i]-z[i-1],right=z[i+1]-z[i],v0=-u.K/(u.r*u.w**3);
 lo[i]=2/(left*(left+right));hi[i]=2/(right*(left+right));dg[i]=(j*j-1)*v0-lo[i]-hi[i];v[i]=j*v0*A0[i]+(j*D0[i]+deriv(z,L0,i)[0])/u.r;}
 for(let i=1;i<N;i++){const b=lo[i]/dg[i-1];dg[i]-=b*hi[i-1];v[i]-=b*v[i-1];}for(let i=N-1;i>=0;i--)q[i]=(v[i]-(i<N-1?hi[i]*q[i+1]:0))/dg[i];
 for(let i=1;i<N-1;i++){const u=g[i],rp=u.dir*u.p/u.w;p[i]=A0[i]-j*q[i];w[i]=(u.r*deriv(z,q,i)[0]-L0[i]+(j*j-1)*rp*q[i]-j*rp*A0[i])/j;}}
 return {j,prof:[p,q,w].map(x=>x.map((v,i)=>[v,...deriv(s,x,i)])),max:[p,q,w].map(x=>Math.max(...x.map(Math.abs)))};}
function solve(w,n,nq=24){const a=A.solve(w,n),D=[C.solve(w,n,2,a),C.solve(w,n,6,a)],sources=Array.from({length:2},()=>Array.from({length:3},()=>Array.from({length:3},()=>Array(a.N).fill(0))));
 for(let i=1;i<a.N-1;i++){const t=a.g[i],r=t.r,ww=t.w,model={...t,zbias:t.dir>0?0:a.m.w.H};for(let l=0;l<nq;l++){const q=pi*l/nq,c=A.field(a,i,q),d=C.field(D[0],i,q),h=C.field(D[1],i,q),a1=R.geom(model,1,q,1),a0=R.geom(model,0,q,1),as=a1.U.map((t,k)=>t-a0.U[k]),aq=a1.W.map((t,k)=>t-a0.W[k]),ds=d[1].map((t,k)=>t+h[1][k]),dq=d[2].map((t,k)=>t+h[2][k]),ts=[[-dot(c[2],c[2])/(2*r),-dot(c[1],c[1])/(2*ww*ww),-dot(c[2],c[1])/ww],[-dot(aq,dq)/r,-dot(as,ds)/(ww*ww),-(dot(aq,ds)+dot(as,dq))/ww]];
 for(let v=0;v<2;v++)for(let k=0;k<3;k++){const m=4*k,f=(k?2:1)/nq;for(let b=0;b<3;b++)sources[v][k][b][i]+=f*ts[v][b]*(b===2?Math.sin(m*q):Math.cos(m*q));}
 }}const quart=sources.map(k=>k.map((f,j)=>harmonic(a,4*j,f)));return {a,D,quart};}
function audit(w,n,sc,nq=24,nt=16,sol=null){let {a,D,quart}=sol||solve(w,n),b=w.b*sc,G=0,Cmax=0,min=Infinity,at,ct;
 for(let i=1;i<a.N-1;i++){const t=a.g[i],mm={...t,zbias:t.dir>0?0:a.m.w.H};for(let j=0;j<nq;j++){const q=pi*j/nq,ref=R.geom(mm,b,q,1),e=dot(ref.U,ref.U),f=dot(ref.U,ref.W),g=dot(ref.W,ref.W),det=e*g-f*f,c=A.field(a,i,q),d=D.map(h=>C.field(h,i,q)),qu=quart.map(ks=>ks.map(h=>C.field(h,i,q)));
 for(let k=1;k<nt;k++){const u=Math.cos(pi*k/nt),s=1-u*u,raw=R.geom(mm,b,q,u),J=labels.map((key,h)=>raw[key].map((y,v)=>{const qa=qu[0].reduce((x,z)=>x+z[h][v],0),qb=qu[1].reduce((x,z)=>x+z[h][v],0);return y+b*b*s*(c[h][v]+b*u*(d[0][h][v]+d[1][h][v])+b*b*(s*qa+u*u*qb));})),[,U,V,ss,sq,qq]=J,E=dot(U,U),F=dot(U,V),GG=dot(V,V),ea=E-e,fa=F-f,ga=GG-g,mid=(g*ea+e*ga-2*f*fa)/(2*det),ep=Math.abs(mid)+Math.sqrt(Math.max(0,mid*mid-(ea*ga-fa*fa)/det)),cn=cross(U,V),di=dot(cn,cn),no=cn.map(t=>t/Math.sqrt(di)),l=dot(no,ss),m=dot(no,sq),nn=dot(no,qq),H=(E*nn+GG*l-2*F*m)/(2*di),K=(l*nn-m*m)/di,cv=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));if(!(di>0&&Number.isFinite(ep+cv)))throw Error('invalid quartic phase');min=Math.min(min,di/det);if(ep>G){G=ep;at=[t.s,q,u];}if(cv>Cmax){Cmax=cv;ct=[t.s,q,u];}
 }}}
 return {n,sc,nq,nt,G,C:Cmax,min,at,ct,modeMax:quart.map(ks=>ks.map(h=>h.max))};}
module.exports={solve,audit};