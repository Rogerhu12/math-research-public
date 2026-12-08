'use strict';
const R=require('./c2_polarized_radius'),V=require('./c2_polarized_continuation'),B=require('./c2_polarized_cubic_radial'),L=require('./c2_polarized_full_kernel');
const pi=Math.PI,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function points(w,n,J,u,x,nr,nq,nc,jc,cb){
 const mesh=V.frozen(w,w.b,nr),src=R.group(nc,jc,false);let old=-1,rad,rate=pi/mesh.L;
 R.at(w,n,J,nr,nq,u,p=>{
  const z=mesh.s[p.i],f=R.field(p,x),anchor=u<0?-1:1,ref=R.geom({...z,zbias:z.dir>0?0:mesh.w.H},w.b,p.q,anchor),m=R.metric(ref),U=ref.U,W=ref.W,D=m.root,E=dot(U,U),G=dot(W,W),F=dot(U,W),r0=Math.hypot(...ref.X),r=Math.sqrt(2*f.w),v=f.V,ww=[p.m.w0[1]+v[1],p.m.w0[2]+v[2]],dz=ww[0]*Math.sqrt(E)/r,dq=(F/E*ww[0]*Math.sqrt(E)+D/Math.sqrt(E)*ww[1])/r,
  z0=dot(ref.X,U)/r0,q0=dot(ref.X,W)/r0,xy2=ref.X[0]**2+ref.X[1]**2,tau0=Math.asinh(ref.X[2]/Math.sqrt(xy2)),ts=(r0*U[2]-ref.X[2]*z0)/xy2,tq=(r0*W[2]-ref.X[2]*q0)/xy2;
  function form(z,q){let a=E-z*z,b=F-z*q,c=G-q*q,rt=Math.sqrt(a*c-b*b);if(!(rt>0))throw Error('nonpositive angular metric');return {v:[c/rt,-b/rt,a/rt],rt};}
  const init=form(z0,q0),now=form(dz,dq),a=now.v,b=init.v,theta0=p.q+Math.atan2(ref.X[1],ref.X[0]);
  if(p.i!==old){rad=B.radial(nc,rate*p.s,src);old=p.i;}
  const y=[],ys=[],yq=[];
  for(let t=0;t<rad.ids.length;t++){const mm=src[rad.ids[t]].m,c=Math.cos(mm*p.q),sn=Math.sin(mm*p.q);y.push(rad.y[t]*c);ys.push(rad.yp[t]*rate*c);yq.push(-mm*rad.y[t]*sn);}
  cb({i:p.i,j:p.j,q:p.q,s:p.s,wt:p.wt/D,ts,tq,theta0,tau0,ids:rad.ids,y,ys,yq,A:a,A0:b,ar:now.rt/(r*r),ar0:init.rt/(r0*r0),r,E,F,G,ref:ref.X});
 });return {mesh,src};
}
function solve(w,n,J,u,x,nr,nq,nc,jc,ops={}) {
 const src=R.group(nc,jc,false),M=src.length,H=Array.from({length:M},()=>new Float64Array(M)),g=new Float64Array(M);
 (ops.points||points)(w,n,J,u,x,nr,nq,nc,jc,p=>{const {A:a,A0:b,ids,ys,yq,wt,ts,tq}=p,srcS=(a[0]-b[0])*ts+(a[1]-b[1])*tq,srcQ=(a[1]-b[1])*ts+(a[2]-b[2])*tq;
  ids.forEach((id,i)=>{g[id]-=wt*(srcS*ys[i]+srcQ*yq[i]);const b0=wt*(a[0]*ys[i]+a[1]*yq[i]),b1=wt*(a[1]*ys[i]+a[2]*yq[i]);for(let j=0;j<=i;j++)H[id][ids[j]]+=b0*ys[j]+b1*yq[j];});
 });return L.chol(H)(g);
}
function lagrange(xs,z) {
 return xs.map((k,i)=>{let b=1,d=0,e=0;for(let j=0;j<xs.length;j++)if(j!==i){const de=k-xs[j],v=(z-xs[j])/de;e=e*v+2*d/de;d=d*v+b/de;b*=v;}return [d,e];});
}
function world(w,n,J,u,x,nc,jc,weights,nr,nq,D0,ops={}){
 const samples=[],smap=[];let maxPeriod=0,areaGamma=0,baselineArea=0;
 const {mesh,src}=(ops.points||points)(w,n,J,u,x,nr,nq,nc,jc,p=>{let t=p.tau0,s=p.ts,q=p.tq;
  p.ids.forEach((id,i)=>{t+=weights[id]*p.y[i];s+=weights[id]*p.ys[i];q+=weights[id]*p.yq[i];});
  let da=p.A[0]*s+p.A[1]*q-p.A0[0]*p.ts-p.A0[1]*p.tq;
  const row=samples[p.i]||(samples[p.i]=[]);row[p.j]={...p,t,da};smap[p.i]=p.s;areaGamma+=p.ar*p.wt*2*pi;baselineArea+=p.ar0*p.wt*2*pi;
 });
 const N=mesh.s.length;let zc=0;
 for(let i=0;i<12;i++){let f=0,df=0;for(let t=1;t<N-1;t++)for(let a of samples[t]){const th=Math.tanh(a.t-zc);f+=(th*a.ar-Math.tanh(a.tau0)*a.ar0)*a.wt;df+=a.ar*(1-th*th)*a.wt;}zc+=f/df;if(Math.abs(f/df)<3e-14)break;}
 let refMax=0,dd=Math.PI/nq,ker=new Float64Array(nq),b1=new Float64Array(nq),b2=new Float64Array(nq);
 for(let d=0;d<nq;d++)for(let k=-Math.floor((nq-1)/2);k<=Math.floor(nq/2);k++){
  const tq=2*pi*k*d/nq;if(2*k!==nq){b1[d]+=2*k*Math.sin(tq)/nq;if(k)ker[d]-=Math.sin(tq)/(2*k*nq);}b2[d]-=4*k*k*Math.cos(tq)/nq;
 }
 const cloud=Array.from({length:N},()=>Array(nq));
 for(let t=1;t<N-1;t++){let a=samples[t],mean=a.reduce((v,x)=>v+x.da,0)/nq;maxPeriod=Math.max(maxPeriod,Math.abs(mean));
  const corr=a.map((p,j)=>{let v=0;for(let k=0;k<nq;k++)v+=ker[(k-j+nq)%nq]*(a[k].da-mean);return v;});
  for(let j=0;j<nq;j++){const p=a[j],ang=p.theta0-p.q+corr[j]-corr[0],tt=p.t-zc,d=1/Math.cosh(tt);const f=[p.r*d*Math.cos(ang),p.r*d*Math.sin(ang),1.75+p.r*Math.tanh(tt)];cloud[t][j]=f;refMax=Math.max(refMax,Math.hypot(f[0]-p.ref[0],f[1]-p.ref[1],f[2]-p.ref[2]-1.75));}
 }
 for(let h of [0,1]){const i=h?N-1:0,z=h?mesh.w.H:0,rad=B.radial(n,h*pi,R.group(n,J,u===0)),ori=Math.sign(z-1.75),ss=R.group(n,J,u===0);let val=(z-1.75)**2/2;rad.ids.forEach((id,k)=>{if(ss[id].m===0)val+=rad.y[k]*x[id];});if(ops.pole)val=ops.pole(h);for(let j=0;j<nq;j++)cloud[i][j]=[0,0,1.75+ori*Math.sqrt(2*val)];smap[i]=mesh.s[i].s;}
 let Gmax=0,Cmax=0,sup=Infinity,minDet=Infinity,off=Infinity,peak={},gInterior=0,Crms=0,total=0,minAreaSphere=Infinity;
 const ss=mesh.s.map(v=>v.s),As=Array.from({length:N},()=>Array(nq)),Ass=Array.from({length:N},()=>Array(nq));
 for(let t=0;t<N;t++){let start=Math.min(N-5,Math.max(0,t-2)),L=lagrange(ss.slice(start,start+5),ss[t]);for(let j=0;j<nq;j++){const d=[0,0,0],e=[0,0,0];for(let k=0;k<5;k++)for(let h=0;h<3;h++){const dx=cloud[start+k][j][h]-cloud[t][j][h];d[h]+=L[k][0]*dx;e[h]+=L[k][1]*dx;}As[t][j]=d;Ass[t][j]=e;}}
 for(let t=1;t<N-1;t++)for(let j=0;j<nq;j++){const P=cloud[t][j],U=As[t][j],A=Ass[t][j],v=[0,0,0],m=[0,0,0],c=[0,0,0];
  for(let l=1;l<nq;l++){let k=(j+l)%nq;for(let h=0;h<3;h++){let dx=cloud[t][k][h]-P[h];v[h]+=b1[l]*dx;c[h]+=b2[l]*dx;m[h]+=b1[l]*(As[t][k][h]-U[h]);}}
  const T=[v[0]-P[1],v[1]+P[0],v[2]],M=[m[0]-U[1],m[1]+U[0],m[2]],B=[c[0]-2*v[1]-P[0],c[1]+2*v[0]-P[1],c[2]],
  p=samples[t][j],D=p.E*p.G-p.F*p.F,E=dot(U,U),f=dot(U,T),g=dot(T,T),e=E-p.E,ff=f-p.F,gg=g-p.G,rr=(p.G*e+p.E*gg-2*p.F*ff)/(2*D),err=Math.abs(rr)+Math.sqrt(Math.max(0,rr*rr-(e*gg-ff*ff)/D)),cc=cross(U,T),di=dot(cc,cc),nu=cc.map(y=>-y/Math.sqrt(di));
  if(!(di>0&&Number.isFinite(err)))throw Error('invalid closed radial sphere');
  const l=dot(nu,A),mm=dot(nu,M),nn=dot(nu,B),hh=(l*g+nn*E-2*mm*f)/(2*di),K=(l*nn-mm*mm)/di,curv=Math.abs(hh)+Math.sqrt(Math.max(0,hh*hh-K));let s0=dot(nu,[P[0],P[1],P[2]-1.75]),q=p.q,co=Math.cos(q),sn=Math.sin(q),z=[P[0]*co-P[1]*sn,P[0]*sn+P[1]*co,P[2]-1.75],no=[nu[0]*co-nu[1]*sn,nu[0]*sn+nu[1]*co,nu[2]],wdiag=[1.15+.8*u,1.15-.8*u,1];
  if(err>Gmax){Gmax=err;peak.G=[p.s,p.q];}if(curv>Cmax){Cmax=curv;peak.C=[p.s,p.q];}
  minDet=Math.min(minDet,di/D);sup=Math.min(sup,s0);off=Math.min(off,no.reduce((s,v,i)=>s+wdiag[i]*v*(z[i]-D0*v/10),0));if(mesh.s[t].r>.1)gInterior=Math.max(gInterior,err);Crms+=err*err*p.wt*Math.sqrt(D);total+=p.wt*Math.sqrt(D);
 }
 return {u,nr,nq,nc,jc,areaGamma,baselineArea,maxPeriod,center:zc,maxFromAnchor:refMax,Gram:Gmax,interiorGram:gInterior,rmsGram:Math.sqrt(Crms/total),C:Cmax,CD:Cmax*D0,minDet,support:sup,offset:off,peak};
}
module.exports={solve,world};