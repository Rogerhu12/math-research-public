'use strict';
const Cap=require('./c3_cap_height_band'),P=require('./threefold_receiver_north'),G=require('./nonradial_c3_annulus'),Fact=require('./c3_frozen_arc_refine'),C=require('./c3_harmonic_437_case');
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],mix=(a,b,f=1)=>a.map((x,k)=>x+f*b[k]),mul=(a,v)=>a.map(x=>x*v),norm=a=>Math.hypot(...a),unit=a=>mul(a,1/norm(a)),rep=r=>[...r,...r,...r],zeros=()=>[0,0,0];
function cap(w,i,ord){
 const south=i===0,flip=south?-1:1,lambda=south?Cap.input.lambda:1,sg=south?1:-1,p=south?Cap.input.S:Cap.input.N,r=P.scalar({C:p[0],b0:p[1],S:south?.52:1.65,radial:1400}).rows.at(-1),Pp=[],H=[],mat=w.material;
 for(let j=0;j<w.Q;j++){const q=mat.p[i][j],co=Math.cos(3*q),si=Math.sin(3*q),v=ord===0?co:ord===1?-3*si:-4.5*co,b=ord===0?si:ord===1?3*co:-4.5*si,l=(ord?0:r.g**3)+r.a*r.g*r.g*v,n=(ord?0:r.g)-r.a*v,m=-r.g*r.a*b,L=-l/lambda,M=-sg*r.r*m,N=-lambda*r.r*r.r*n,a=mat.St[i][j],c=mat.Sq[i][j],d=mat.Pt[i][j],f=mat.Pq[i][j],lt=L*a*a+2*M*a*d+N*d*d,nt=L*c*c+2*M*c*f+N*f*f,mt=L*a*c+M*(a*f+c*d)+N*d*f;Pp.push([(lt-nt)/4,-mt/2]);H.push(-(l+n)/(2*lambda));}
 const j=0,a=mat.St[i][j],c=mat.Sq[i][j],d=mat.Pt[i][j],f=mat.Pq[i][j],J=a*f-c*d,world=w.meridian[i],us=mix(mul(world.Ft,f/J),world.Fq,-d/J),uq=mix(mul(world.Fq,a/J),world.Ft,-c/J),u=mul(unit(us),sg),v=unit(uq),nu=mul(cross(u,v),flip),n=r.g-r.a;
 const omega=mul(mix(mul(u,r.r*n),nu,r.p),flip),omega2=mul(v,flip*1.5*r.r*r.g*r.a),x1=mul(v,lambda*r.r),x2=mul(mix(mul(u,-r.p),nu,r.r*n),.5*lambda*r.r);
 return {P:Pp,H,omega,omega2,x1,x2};
}
function moduleOf(w,J,order,first,boundary=cap){
 const N=w.N,Q=w.Q,S=N+1,FQ=3*Q,modes=Array.from({length:2*J+1},(_,k)=>3*(k-J)),A=w.A.map(rep),At=w.At.map(rep),Aq=w.Aq.map(rep),left=boundary(w,0,order),right=boundary(w,N,order),dt=w.T/N;
 function recover(H){return G.recover({t:w.t,A,At,Aq,H:H.map(rep),pNorth:rep(left.P),pSouth:rep(right.P)},modes);}
 const smooth=u=>u*u*(3-2*u),base=w.t.map((s,i)=>left.H.map((v,j)=>(1-smooth(s/w.T))*v+smooth(s/w.T)*right.H[j]));
 function residual(H){
  const B=recover(H),D=Array.from({length:S},(_,i)=>Array.from({length:Q},(_,j)=>B.reduce((s,b)=>{const a=2*Math.PI*b.k*j/FQ,c=Math.cos(a),sn=Math.sin(a),[x,y]=b.P[i];return [s[0]+c*x-sn*y,s[1]+sn*x+c*y];},[0,0]))),vec=[],gerr=[],rim=[];
  let bulk=0,mass=0,area=0;for(let i=0;i<S;i++)for(let j=0;j<Q;j++){const h=H[i][j],p=D[i][j],a=w.A[i][j],f=w.P[i][j],m=first?.H[i][j],y=first?.P[i][j],v=2*w.H[i][j]*h-8*(f[0]*p[0]+f[1]*p[1])/(a*a)+(order===2?m*m-4*(y[0]**2+y[1]**2)/(a*a):0);if(!Number.isFinite(v))throw Error('nonfinite Gauss');gerr.push(v);bulk=Math.max(bulk,Math.abs(v));mass+=(i===0||i===N?.5:1)*h*a;area+=(i===0||i===N?.5:1)*a;vec.push(v/Math.sqrt(S*Q));}
  for(const b of B){rim.push(...b.mismatch);vec.push(...b.mismatch.map(x=>x*1.5));}
  const omg=[order===1?left.omega:left.omega2],X=[order===1?left.x1:left.x2],acc=[],vel=[];
  for(let i=0;i<S;i++){const [pr,pi]=D[i][0],w1=w.meridian[i],a=w.A[i][0],L=a*H[i][0]+2*pr,M=-2*pi,raw=mix(mul(w1.Ft,M/a),w1.Fq,-L/a),dw=order===1?raw:mix(raw,cross(first.omega[i],first.acc[i]),.5);acc.push(dw);
   if(i)omg.push(mix(omg[i-1],mix(acc[i-1],acc[i]),dt/2));const v=cross(omg[i],w1.Ft);vel.push(order===1?v:mix(v,cross(first.omega[i],cross(first.omega[i],w1.Ft)),.5));
   if(i)X.push(mix(X[i-1],mix(vel[i-1],vel[i]),dt/2));
  }
  const pose=[...mix(omg[N],order===1?right.omega:right.omega2,-1),...mix(X[N],order===1?right.x1:right.x2,-1)],avg=mass/area;
  vec.push(...pose.map(x=>x*.60),avg*2);
  return {vec,H,P:D,omega:omg,acc,summary:{bulk,bulkRMS:Math.sqrt(gerr.reduce((v,x)=>v+x*x,0)/(S*Q)),largestRimMode:Math.max(...rim.map(Math.abs)),pose,mean:avg}};
 }
 return {residual,base,modes};
}
function fit(w,J=7,K=8,JH=5,order=1,first=null,x0=null){
 const mod=moduleOf(w,J,order,first),fields=[];for(let k=1;k<=K;k++)for(let j=order===1?1:0;j<=JH;j++){fields.push(w.t.map(t=>Array.from({length:w.Q},(_,i)=>Math.sin(k*Math.PI*t/w.T)*(order===1?Math.sin(2*Math.PI*j*i/w.Q):Math.cos(2*Math.PI*j*i/w.Q)))));}
 const evaluate=x=>mod.residual(mod.base.map((r,i)=>r.map((h,j)=>fields.reduce((v,f,k)=>v+x[k]*f[i][j],h)))),n=fields.length,z=Array(n).fill(0),start=evaluate(z);let x=x0;
 if(!x){const col=fields.map((_,i)=>{const v=z.slice();v[i]=1;return evaluate(v).vec.map((x,k)=>x-start.vec[k]);}),dot=(u,v)=>u.reduce((s,x,k)=>s+x*v[k],0),H=col.map((u,i)=>col.map((v,j)=>j<=i?dot(u,v):0)),rhs=col.map(u=>-dot(u,start.vec));x=Array.from(Fact.factor(H,n-1,1e-8)(rhs));}
 const last=evaluate(x);return {x,initial:start.summary,final:last.summary,field:last};
}
function baseline(w,J){const P0=cap(w,0,0),P1=cap(w,w.N,0),d=G.recover({t:w.t,A:w.A.map(rep),At:w.At.map(rep),Aq:w.Aq.map(rep),H:w.H.map(rep),pNorth:rep(P0.P),pSouth:rep(P1.P)},Array.from({length:2*J+1},(_,i)=>3*(i-J)));let peak=0,capMismatch=0;for(const b of d){capMismatch=Math.max(capMismatch,Math.hypot(...b.mismatch));for(let i=0;i<=w.N;i++){let x=0,y=0;for(let j=0;j<w.Q;j++){const t=-2*Math.PI*b.k*j/(3*w.Q),[u,v]=w.P[i][j];x+=(Math.cos(t)*u-Math.sin(t)*v)/w.Q;y+=(Math.sin(t)*u+Math.cos(t)*v)/w.Q;}peak=Math.max(peak,Math.hypot(x-b.P[i][0],y-b.P[i][1]));}}return {hopfModeError:peak,capMismatch};}
function both(get,read){
 const run=(opt,x,y)=>{const w=C.fit(get,read,opt),v=fit(w,8,8,5,1,null,x),z=fit(w,8,8,5,2,v.field,y);return {chart:C.brief(w),baseline:baseline(w,8),first:{initial:v.initial,final:v.final},second:{initial:z.initial,final:z.final},x:v.x,y:z.x};};
 const coarse=run({N:40,Q:32}),fine=run({N:72,Q:64},coarse.x,coarse.y);delete coarse.x;delete coarse.y;delete fine.x;delete fine.y;return {coarse,fine};
}
module.exports={cap,moduleOf,fit,baseline,both};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(both(get,read)));}
